#!/usr/bin/env python3
"""
Placement Street Briefing — Daily 6:00 AM IST Financial & Banking Tech Digest.

Fetches, filters, deduplicates, and formats the previous day's most relevant news
for campus placements at JPMorgan Chase, Morgan Stanley, Nomura, and peer institutions.
Uses 100% Python standard library (zero external dependencies, no AI/news API keys).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import difflib
import email.utils
import html
import json
import os
import re
import smtplib
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from typing import Iterable

from pdf_renderer import render_pdf_bytes

IST = timezone(timedelta(hours=5, minutes=30), name="IST")
ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = ROOT_DIR / "config.json"

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/125.0.0.0 Safari/537.36"
)

# Reputable financial & tech sources prioritized for Google News queries
TRUSTED_GNEWS_PUBLISHERS = {
    "reuters",
    "bloomberg",
    "financial times",
    "cnbc",
    "wall street journal",
    "wsj",
    "marketwatch",
    "barron's",
    "the economic times",
    "economic times",
    "mint",
    "livemint",
    "business standard",
    "moneycontrol",
    "ndtv profit",
    "nikkei asia",
    "the japan times",
    "japan times",
    "yahoo finance",
    "fortune",
    "forbes",
    "business insider",
    "associated press",
    "ap news",
    "bbc",
    "bbc news",
    "the banker",
    "efinancialcareers",
    "techcrunch",
    "the information",
    "american banker",
    "institutional investor",
    "dealstreetasia",
    "vccircle",
    "inc42",
    "entrackr",
    "the hindu businessline",
    "businessline",
    "financial express",
    "banking dive",
    "payments dive",
    "cio",
    "pymnts.com",
    "fintech futures",
    "venturebeat",
    "ars technica",
    "wired",
    "zdnet",
    "the register",
    "coindesk",
    "the ken",
    "rest of world",
}

# Clickbait, retail stock-tip noise, advice columns, and automated valuation spam to exclude
NOISE_PATTERNS = [
    r"\bstocks? to (buy|watch|sell|trade) today\b",
    r"\bmultibagger\b",
    r"\bpenny stocks?\b",
    r"\bshare price (target|today|live)\b",
    r"\bcheck target price\b",
    r"\bstop loss\b",
    r"\bintraday (picks?|tips?|calls?)\b",
    r"\bdividend stocks? to buy\b",
    r"\bhoroscope\b",
    r"\blottery\b",
    r"\bwordle\b",
    r"\bcricket\b",
    r"\bipl\b",
    r"\bbollywood\b",
    r"\bweather forecast\b",
    r"\btop \d+ (stocks|mutual funds) to invest\b",
    r"\bbest credit cards?\b",
    r"\bpersonal loan\b",
    r"\b(my husband|my wife|ex-wife|ex-husband|my boyfriend|my girlfriend|mother-in-law|dear moneyist|lied by omission)\b",
    r"\bi['’]?m \d+ (years old )?and have \$\b",
    r"\bcould trade at a \d+% discount\b",
    r"\bfully priced for its capital returns\b",
    r"\bsimply wall st\b",
    r"\bred alert over us bank accounts\b",
    r"\binteractive stock chart\b",
    r"\b(outpaces|laps) (the )?stock market\b",
    r"\bprice, specs and features\b",
    r"\bputting my kids through the same ordeal\b",
]
NOISE_REGEX = re.compile("|".join(NOISE_PATTERNS), re.IGNORECASE)

# High-value institutional finance & banking tech signals for relevance scoring
HIGH_SIGNAL_KEYWORDS = {
    # Macro & Markets
    "federal reserve": 4,
    "fed ": 3,
    "interest rate": 4,
    "rate cut": 4,
    "rate hike": 4,
    "treasury": 4,
    "bond yield": 4,
    "inflation": 3,
    "cpi": 3,
    "gdp": 3,
    "central bank": 3,
    "bank of japan": 4,
    "boj": 4,
    "ecb": 3,
    "rbi": 4,
    "sebi": 4,
    "monetary policy": 4,
    "tariff": 3,
    "wall street": 3,
    "s&p 500": 3,
    "nikkei": 3,
    "nifty": 3,
    "sensex": 3,
    "fii": 3,
    "foreign institutional": 3,
    "rupee": 3,
    "yen": 3,
    # IB & Deals
    "merger": 4,
    "acquisition": 4,
    "m&a": 5,
    "acquire": 3,
    "buyout": 4,
    "takeover": 4,
    "ipo": 4,
    "initial public offering": 4,
    "private equity": 4,
    "venture capital": 2,
    "capital markets": 4,
    "underwrit": 4,
    "debt issue": 3,
    "bond sale": 4,
    "qip": 4,
    "valuation": 3,
    "billion": 3,
    "crore": 2,
    "investment bank": 5,
    "advisory": 3,
    "deal": 2,
    "stake": 2,
    "restructur": 3,
    # Target Banks
    "jpmorgan": 6,
    "jp morgan": 6,
    "morgan stanley": 6,
    "nomura": 6,
    "goldman sachs": 4,
    "citigroup": 4,
    "barclays": 3,
    "ubs": 3,
    "blackrock": 3,
    # FinTech, Quant & Tech
    "fintech": 4,
    "artificial intelligence": 3,
    "generative ai": 3,
    "ai ": 2,
    "quant": 4,
    "algorithmic": 4,
    "trading platform": 4,
    "cybersecurity": 3,
    "cloud": 2,
    "blockchain": 2,
    "tokeniz": 4,
    "digital rupee": 3,
    "cbdc": 3,
    "upi": 3,
    "payments": 3,
    "core banking": 4,
    "low-latency": 4,
}

IB_DEAL_KEYWORDS = re.compile(
    r"\b(m&a|mergers?|acquisitions?|acquires?|acquired|buyout|takeover|ipo|ipos|"
    r"initial public offering|public issue|qip|private equity|fundrais\w+|"
    r"stake sale|divest\w+|spin-?off|bond sale|debt (issue|raising)|underwrit\w+|"
    r"investment bank\w*|dealmaking|mega-?deal)\b",
    re.IGNORECASE,
)

FINTECH_TECH_KEYWORDS = re.compile(
    r"\b(fintech|paytech|regtech|wealthtech|insurtech|neobank\w*|npci|upi|payments?|"
    r"razorpay|paytm|phonepe|stripe|visa|mastercard|blockchain|tokeniz\w*|stablecoins?|"
    r"cbdc|digital (rupee|banking|lending|payments?)|cybersecurity|cyber\w*|ransomware|"
    r"data breach|cloud|aws|azure|data centers?|ai|artificial intelligence|generative ai|"
    r"openai|anthropic|nvidia|semiconductors?|chips?|machine learning|llm|quant\w*|"
    r"algorithmic|electronic trading|core banking|enterprise software)\b",
    re.IGNORECASE,
)

FEEDS = [
    # --- Targeted Company Watch Feeds (Google News RSS) ---
    {
        "name": "Google News - JPMorgan",
        "section": "company_watch",
        "bank_hint": "jpmc",
        "is_gnews": True,
        "url": "https://news.google.com/rss/search?q=%22JPMorgan%22+OR+%22JP+Morgan%22+OR+%22Jamie+Dimon%22+when:3d&hl=en-US&gl=US&ceid=US:en",
    },
    {
        "name": "Google News - Morgan Stanley",
        "section": "company_watch",
        "bank_hint": "ms",
        "is_gnews": True,
        "url": "https://news.google.com/rss/search?q=%22Morgan+Stanley%22+when:3d&hl=en-US&gl=US&ceid=US:en",
    },
    {
        "name": "Google News - Nomura",
        "section": "company_watch",
        "bank_hint": "nomura",
        "is_gnews": True,
        "url": "https://news.google.com/rss/search?q=%22Nomura%22+(bank+OR+markets+OR+holdings+OR+securities+OR+India+OR+Japan+OR+investment)+when:3d&hl=en-US&gl=US&ceid=US:en",
    },
    {
        "name": "Google News - Bulge Bracket Peers",
        "section": "company_watch",
        "bank_hint": "peers",
        "is_gnews": True,
        "url": "https://news.google.com/rss/search?q=(%22Goldman+Sachs%22+OR+%22Citigroup%22+OR+%22Bank+of+America%22+OR+%22Barclays%22+OR+%22UBS%22)+(%22investment+banking%22+OR+markets+OR+trading+OR+deal+OR+earnings)+when:2d&hl=en-US&gl=US&ceid=US:en",
    },
    # --- Global Markets & Macro ---
    {
        "name": "CNBC Markets",
        "section": "global_macro",
        "is_gnews": False,
        "url": "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=10000664",
    },
    {
        "name": "CNBC Economy",
        "section": "global_macro",
        "is_gnews": False,
        "url": "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=20910258",
    },
    {
        "name": "MarketWatch",
        "section": "global_macro",
        "is_gnews": False,
        "url": "https://feeds.content.dowjones.io/public/rss/mw_topstories",
    },
    {
        "name": "BBC Business",
        "section": "global_macro",
        "is_gnews": False,
        "url": "https://feeds.bbci.co.uk/news/business/rss.xml",
    },
    # --- Investment Banking & Deals ---
    {
        "name": "Google News - Global M&A & IPOs",
        "section": "ib_deals",
        "is_gnews": True,
        "url": "https://news.google.com/rss/search?q=(%22M%26A%22+OR+%22acquisition%22+OR+%22buyout%22+OR+%22IPO%22+OR+%22private+equity%22)+(billion+OR+%22Wall+Street%22+OR+%22investment+bank%22)+when:2d&hl=en-US&gl=US&ceid=US:en",
    },
    {
        "name": "LiveMint Companies",
        "section": "ib_deals",
        "is_gnews": False,
        "url": "https://www.livemint.com/rss/companies",
    },
    # --- Indian Markets, RBI & Banking ---
    {
        "name": "Economic Times Markets",
        "section": "india_markets",
        "is_gnews": False,
        "url": "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
    },
    {
        "name": "Economic Times Economy",
        "section": "india_markets",
        "is_gnews": False,
        "url": "https://economictimes.indiatimes.com/news/economy/rssfeeds/1373380680.cms",
    },
    {
        "name": "Economic Times Banking",
        "section": "india_markets",
        "is_gnews": False,
        "url": "https://economictimes.indiatimes.com/industry/banking/finance/rssfeeds/13358259.cms",
    },
    {
        "name": "LiveMint Markets",
        "section": "india_markets",
        "is_gnews": False,
        "url": "https://www.livemint.com/rss/markets",
    },
    # --- FinTech, Quant & Banking Tech ---
    {
        "name": "TechCrunch FinTech",
        "section": "fintech_tech",
        "is_gnews": False,
        "url": "https://techcrunch.com/category/fintech/feed/",
    },
    {
        "name": "CNBC Tech",
        "section": "fintech_tech",
        "is_gnews": False,
        "url": "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=19854910",
    },
    {
        "name": "Economic Times Tech",
        "section": "fintech_tech",
        "is_gnews": False,
        "url": "https://economictimes.indiatimes.com/tech/rssfeeds/13357270.cms",
    },
    {
        "name": "LiveMint Tech",
        "section": "fintech_tech",
        "is_gnews": False,
        "url": "https://www.livemint.com/rss/technology",
    },
    {
        "name": "Google News - Banking AI & FinTech",
        "section": "fintech_tech",
        "is_gnews": True,
        "url": "https://news.google.com/rss/search?q=(%22fintech%22+OR+%22AI+in+banking%22+OR+%22algorithmic+trading%22+OR+%22digital+payments%22+OR+%22tokenization%22)+(bank+OR+payments+OR+RBI+OR+trading+OR+Wall+Street)+when:2d&hl=en-US&gl=US&ceid=US:en",
    },
]


@dataclass
class Article:
    title: str
    link: str
    summary: str
    source: str
    published: datetime
    section: str
    score: float = 0.0
    bank_id: str | None = None
    bank_label: str | None = None
    badge_bg: str = "#f1f5f9"
    badge_fg: str = "#334155"
    is_extended_window: bool = False
    tokens: set[str] = field(default_factory=set)


@dataclass
class MarketQuote:
    label: str
    value_str: str
    change_str: str
    is_positive: bool


def fetch_url(url: str, timeout: int = 7, retries: int = 1) -> bytes | None:
    ctx = ssl.create_default_context()
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept": "application/rss+xml, application/xml, text/xml, application/json, */*",
                },
            )
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                return resp.read()
        except Exception:
            if attempt < retries:
                time.sleep(0.6 * (attempt + 1))
    return None


def strip_html(raw_html: str) -> str:
    if not raw_html:
        return ""
    cleaned = re.sub(r"<script\b[^>]*>.*?</script>", " ", raw_html, flags=re.I | re.S)
    cleaned = re.sub(r"<style\b[^>]*>.*?</style>", " ", cleaned, flags=re.I | re.S)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = html.unescape(cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


def parse_pub_date(raw_date: str | None) -> datetime | None:
    if not raw_date:
        return None
    text = raw_date.strip()
    # Handle trailing "IST" timezone abbreviation common in Indian RSS feeds
    if text.endswith(" IST"):
        base = text[:-4].strip()
        for fmt in ("%a, %d %b %Y %H:%M:%S", "%d %b %Y %H:%M:%S", "%Y-%m-%d %H:%M:%S"):
            try:
                return datetime.strptime(base, fmt).replace(tzinfo=IST)
            except ValueError:
                pass
    try:
        dt = email.utils.parsedate_to_datetime(text)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(IST)
    except Exception:
        pass
    # ISO-8601 fallback (Atom feeds)
    try:
        iso = text.replace("Z", "+00:00")
        dt = datetime.fromisoformat(iso)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(IST)
    except Exception:
        return None


def extract_gnews_details(raw_title: str, raw_desc: str, source_tag: str | None) -> tuple[str, str, str]:
    """Clean Google News RSS title, source, and multi-outlet coverage summary."""
    publisher = (source_tag or "").strip()
    title = html.unescape(raw_title).strip()
    if not publisher and " - " in title:
        parts = title.rsplit(" - ", 1)
        if len(parts[1]) <= 40:
            title, publisher = parts[0].strip(), parts[1].strip()
    elif publisher and title.endswith(f" - {publisher}"):
        title = title[: -(len(publisher) + 3)].strip()

    # Google News description contains <li> items of related articles in a story cluster
    li_matches = re.findall(r"<li[^>]*>(.*?)</li>", raw_desc or "", flags=re.I | re.S)
    related_outlets: list[str] = []
    secondary_angle = ""
    for li in li_matches[1:4]:
        font_match = re.search(r"<font[^>]*>(.*?)</font>", li, flags=re.I | re.S)
        outlet = strip_html(font_match.group(1)) if font_match else ""
        headline_part = strip_html(re.sub(r"<font[^>]*>.*?</font>", "", li, flags=re.I | re.S))
        if outlet and outlet not in related_outlets and outlet.lower() != publisher.lower():
            related_outlets.append(outlet)
        if not secondary_angle and headline_part and headline_part.lower() != title.lower():
            secondary_angle = headline_part

    summary_parts: list[str] = []
    if secondary_angle:
        summary_parts.append(secondary_angle)
    if related_outlets:
        summary_parts.append(f"Also covered by {', '.join(related_outlets[:3])}.")
    return title, publisher or "Google News", " ".join(summary_parts)


def truncate_summary(summary: str, title: str, max_chars: int = 230) -> str:
    if not summary:
        return ""
    # Remove leading boilerplate like "Read more at..." or exact title echo
    s = summary.strip()
    if s.lower().startswith(title.lower()[:50]):
        s = s[len(title) :].lstrip(" .:-—–|")
    s = re.sub(r"\s*(Read more|Click here|Also Read).*$", "", s, flags=re.I).strip()
    if len(s) < 25:
        return ""
    if len(s) <= max_chars:
        return s
    cut = s[:max_chars].rsplit(" ", 1)[0].rstrip(",;:-")
    return cut + "..."


def tokenize(text: str) -> set[str]:
    words = re.findall(r"[a-z0-9]{3,}", text.lower())
    stop = {
        "the", "and", "for", "with", "that", "this", "from", "into", "over",
        "after", "amid", "says", "said", "will", "its", "are", "was", "were",
        "has", "have", "had", "new", "more", "than", "why", "how", "what",
        "india", "indian", "global", "market", "markets", "bank", "banks",
    }
    return {w for w in words if w not in stop}


def score_article(title: str, summary: str, source: str) -> float:
    blob = f"{title} {summary}".lower()
    score = 1.0
    for kw, weight in HIGH_SIGNAL_KEYWORDS.items():
        if kw in blob:
            score += weight
    # Boost quantitative financial figures ($ billion/million, Rs crore, bps, %)
    if re.search(r"(\$\d+|\b\d+(\.\d+)?\s*(billion|million|trillion|crore|bps|%))", blob):
        score += 2.5
    # Slight boost if a rich summary is available
    if len(summary) >= 60:
        score += 1.5
    if source.lower() in {"reuters", "bloomberg", "financial times", "wall street journal", "cnbc", "nikkei asia"}:
        score += 2.0
    return score


def detect_target_bank(text: str, target_banks: list[dict]) -> dict | None:
    low = text.lower()
    for bank in target_banks:
        for kw in bank["keywords"]:
            if re.search(rf"\b{re.escape(kw.lower())}\b", low):
                return bank
    return None


def parse_feed(feed_cfg: dict, config: dict, now_ist: datetime) -> list[Article]:
    raw = fetch_url(feed_cfg["url"])
    if not raw:
        return []
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        return []

    lookback_cutoff = now_ist - timedelta(hours=config["lookback_hours"])
    company_Extended_cutoff = now_ist - timedelta(hours=config.get("company_fallback_hours", 72))
    target_banks = config["target_banks"]
    is_gnews = feed_cfg.get("is_gnews", False)
    default_section = feed_cfg["section"]

    # Support both RSS 2.0 (<item>) and Atom (<entry>)
    items = root.findall(".//item")
    is_atom = False
    if not items:
        items = root.findall(".//{http://www.w3.org/2005/Atom}entry")
        is_atom = True

    parsed_articles: list[Article] = []
    for item in items:
        if is_atom:
            ns = "{http://www.w3.org/2005/Atom}"
            raw_title = item.findtext(f"{ns}title") or ""
            link_el = item.find(f"{ns}link")
            link = (link_el.attrib.get("href") if link_el is not None else "") or ""
            raw_desc = item.findtext(f"{ns}summary") or item.findtext(f"{ns}content") or ""
            raw_date = item.findtext(f"{ns}published") or item.findtext(f"{ns}updated")
            source_tag = feed_cfg["name"]
        else:
            raw_title = item.findtext("title") or ""
            link = (item.findtext("link") or "").strip()
            raw_desc = item.findtext("description") or ""
            raw_date = (
                item.findtext("pubDate")
                or item.findtext("{http://purl.org/dc/elements/1.1/}date")
                or item.findtext("published")
            )
            source_tag = item.findtext("source")

        pub_dt = parse_pub_date(raw_date)
        if pub_dt is None:
            continue

        if is_gnews:
            title, publisher, summary = extract_gnews_details(raw_title, raw_desc, source_tag)
            if publisher.lower() not in TRUSTED_GNEWS_PUBLISHERS:
                continue
        else:
            title = strip_html(raw_title)
            publisher = strip_html(source_tag) if source_tag else feed_cfg["name"]
            summary = truncate_summary(strip_html(raw_desc), title)

        if not title or not link:
            continue
        if NOISE_REGEX.search(title) or NOISE_REGEX.search(summary):
            continue

        combined_text = f"{title} {summary}"
        matched_bank = detect_target_bank(combined_text, target_banks)

        # Time-window check: strict lookback_hours for regular sections;
        # allow extended window ONLY for target bank articles as fallback
        is_extended = False
        if pub_dt < lookback_cutoff:
            if matched_bank and pub_dt >= company_Extended_cutoff:
                is_extended = True
            else:
                continue

        # Dynamic routing: promote target-bank mentions anywhere into Company Watch,
        # and route strong M&A/IPO deals into IB & Deals
        section = default_section
        if matched_bank:
            section = "company_watch"
        elif section in {"global_macro", "india_markets"} and IB_DEAL_KEYWORDS.search(title):
            section = "ib_deals"
        elif section == "fintech_tech" and not FINTECH_TECH_KEYWORDS.search(combined_text):
            # Keep general consumer tech (smartphones/gaming) out of Banking Tech & FinTech
            continue

        art = Article(
            title=title,
            link=link,
            summary=summary,
            source=publisher,
            published=pub_dt,
            section=section,
            score=score_article(title, summary, publisher),
            bank_id=matched_bank["id"] if matched_bank else None,
            bank_label=matched_bank["label"] if matched_bank else None,
            badge_bg=matched_bank["badge_bg"] if matched_bank else "#f1f5f9",
            badge_fg=matched_bank["badge_fg"] if matched_bank else "#334155",
            is_extended_window=is_extended,
            tokens=tokenize(title),
        )
        parsed_articles.append(art)

    return parsed_articles


def is_duplicate(candidate: Article, accepted: Iterable[Article]) -> bool:
    for existing in accepted:
        if candidate.link == existing.link:
            return True
        if candidate.tokens and existing.tokens:
            shared = len(candidate.tokens & existing.tokens)
            overlap = shared / min(len(candidate.tokens), len(existing.tokens))
            if overlap >= 0.62 or (shared >= 5 and overlap >= 0.52):
                return True
        ratio = difflib.SequenceMatcher(None, candidate.title.lower(), existing.title.lower()).ratio()
        if ratio >= 0.74:
            return True
    return False


def curate_sections(all_articles: list[Article], config: dict) -> dict[str, list[Article]]:
    # Prefer articles with summaries & higher institutional relevance, and recent first for Company Watch
    sorted_all = sorted(
        all_articles,
        key=lambda a: (not a.is_extended_window, a.score, a.published.timestamp()),
        reverse=True,
    )

    deduped: list[Article] = []
    for art in sorted_all:
        if not is_duplicate(art, deduped):
            deduped.append(art)

    limits = config["max_items_per_section"]
    sections: dict[str, list[Article]] = {
        "company_watch": [],
        "global_macro": [],
        "ib_deals": [],
        "india_markets": [],
        "fintech_tech": [],
    }

    # Balanced selection for Company Watch across JPMC, Morgan Stanley, Nomura, and Peers
    company_pool = [a for a in deduped if a.section == "company_watch"]
    for bank in config["target_banks"]:
        bid = bank["id"]
        max_slots = bank.get("max_slots", 3)
        fresh = [a for a in company_pool if a.bank_id == bid and not a.is_extended_window]
        chosen = fresh[:max_slots]
        # Only use 48-72h fallback if a target bank had zero fresh 30h news
        if not chosen:
            extended = [a for a in company_pool if a.bank_id == bid and a.is_extended_window]
            chosen = extended[:2]
        sections["company_watch"].extend(chosen)

    sections["company_watch"] = sections["company_watch"][: limits["company_watch"]]

    for sec_key in ("global_macro", "ib_deals", "india_markets", "fintech_tech"):
        pool = [a for a in deduped if a.section == sec_key and not a.is_extended_window]
        sections[sec_key] = pool[: limits[sec_key]]

    return sections


def fetch_single_quote(ticker_cfg: dict) -> MarketQuote | None:
    sym = urllib.parse.quote(ticker_cfg["symbol"])
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=1d&range=7d"
    raw = fetch_url(url, timeout=10, retries=2)
    if not raw:
        return None
    try:
        payload = json.loads(raw.decode("utf-8"))
        closes = [
            c
            for c in payload["chart"]["result"][0]["indicators"]["quote"][0]["close"]
            if c is not None
        ]
        if len(closes) < 2:
            return None
        last, prev = float(closes[-1]), float(closes[-2])
        diff = last - prev
        pct = (diff / prev) * 100.0 if prev else 0.0
        kind = ticker_cfg["kind"]

        if kind == "yield":
            val_str = f"{last:.2f}%"
            bps = diff * 100.0
            chg_str = f"{bps:+.0f} bps"
        elif kind == "fx_inr":
            val_str = f"₹{last:.2f}"
            chg_str = f"{pct:+.2f}%"
        elif kind == "usd":
            val_str = f"${last:,.2f}"
            chg_str = f"{pct:+.2f}%"
        else:
            val_str = f"{last:,.2f}"
            chg_str = f"{pct:+.2f}%"

        return MarketQuote(
            label=ticker_cfg["label"],
            value_str=val_str,
            change_str=chg_str,
            is_positive=(diff >= 0),
        )
    except Exception:
        return None


def fetch_all_data(config: dict, now_ist: datetime) -> tuple[list[MarketQuote], dict[str, list[Article]]]:
    quotes: list[MarketQuote] = []
    all_articles: list[Article] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        quote_futures = [pool.submit(fetch_single_quote, t) for t in config["market_tickers"]]
        feed_futures = [pool.submit(parse_feed, f, config, now_ist) for f in FEEDS]

        for qf in quote_futures:
            q = qf.result()
            if q is not None:
                quotes.append(q)

        for ff in feed_futures:
            all_articles.extend(ff.result())

    sections = curate_sections(all_articles, config)
    return quotes, sections


SECTION_META = [
    (
        "company_watch",
        "Target Bank Watch",
        "JPMorgan Chase · Morgan Stanley · Nomura · Bulge-Bracket Peers",
        "#1e3a8a",
    ),
    (
        "global_macro",
        "Global Markets & Macro",
        "Wall Street · Fed & BOJ · Sovereign Yields · FX & Commodities",
        "#0f766e",
    ),
    (
        "ib_deals",
        "Investment Banking, M&A & Capital Markets",
        "Mergers & Acquisitions · IPOs · Private Equity · Deal Flow",
        "#6d28d9",
    ),
    (
        "india_markets",
        "Indian Markets, RBI & Banking Sector",
        "Nifty & Sensex · SEBI & RBI Policy · Domestic Institutional Flows",
        "#b45309",
    ),
    (
        "fintech_tech",
        "FinTech, Quant & Banking Tech",
        "AI in Finance · Payments & UPI · Trading Systems · Cloud & Cyber",
        "#0369a1",
    ),
]


def format_pub_time(dt: datetime) -> str:
    return dt.astimezone(IST).strftime("%d %b · %I:%M %p IST")


def render_html_email(
    config: dict,
    quotes: list[MarketQuote],
    sections: dict[str, list[Article]],
    now_ist: datetime,
    pdf_filename: str | None = None,
    pdf_download_url: str | None = None,
) -> str:
    date_banner = now_ist.strftime("%A, %d %B %Y")
    total_stories = sum(len(v) for v in sections.values())

    pdf_cta_html = ""
    if pdf_download_url:
        att_note = (
            f" &middot; Also attached below (<code>{html.escape(pdf_filename)}</code>) for offline reading"
            if pdf_filename
            else ""
        )
        pdf_cta_html = f"""
              <div style="margin-top:14px;">
                <a href="{html.escape(pdf_download_url)}" target="_blank" rel="noopener noreferrer"
                   style="display:inline-block;background-color:#ffffff;color:#0f172a;font-size:12px;font-weight:800;padding:8px 14px;border-radius:6px;text-decoration:none;letter-spacing:0.2px;">
                  &#11015; Download Mobile PDF
                </a>
                <div style="font-size:11px;color:#93c5fd;margin-top:6px;">
                  Formatted for 100% phone screen width (zero pinch-zoom){att_note}
                </div>
              </div>
        """
    elif pdf_filename:
        pdf_cta_html = f"""
              <div style="margin-top:12px;background-color:#1e293b;border:1px solid #334155;border-radius:6px;padding:8px 12px;display:inline-block;">
                <span style="font-size:12px;font-weight:700;color:#f8fafc;">
                  &#128196; Mobile PDF Attached: <code>{html.escape(pdf_filename)}</code>
                </span>
                <div style="font-size:11px;color:#93c5fd;margin-top:2px;">
                  Tap the PDF card in Gmail on your phone to open/save in full mobile portrait view
                </div>
              </div>
        """

    # 1. Market Snapshot Grid (3 columns per row for clean Gmail desktop & mobile rendering)
    quote_rows_html = ""
    if quotes:
        cells: list[str] = []
        for q in quotes:
            pill_bg = "#dcfce7" if q.is_positive else "#fee2e2"
            pill_fg = "#166534" if q.is_positive else "#991b1b"
            arrow = "▲" if q.is_positive else "▼"
            cells.append(
                f"""
                <td width="33.3%" valign="top" style="padding:5px;">
                  <div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:10px 12px;">
                    <div style="font-size:11px;font-weight:700;color:#64748b;text-transform:uppercase;letter-spacing:0.4px;">{html.escape(q.label)}</div>
                    <div style="font-size:16px;font-weight:800;color:#0f172a;margin-top:3px;">{html.escape(q.value_str)}</div>
                    <div style="margin-top:4px;">
                      <span style="display:inline-block;background:{pill_bg};color:{pill_fg};font-size:11px;font-weight:700;padding:2px 6px;border-radius:4px;">{arrow} {html.escape(q.change_str)}</span>
                    </div>
                  </div>
                </td>
                """
            )
        while len(cells) % 3 != 0:
            cells.append('<td width="33.3%" style="padding:5px;"></td>')

        rows = []
        for idx in range(0, len(cells), 3):
            rows.append("<tr>" + "".join(cells[idx : idx + 3]) + "</tr>")

        quote_rows_html = f"""
        <tr>
          <td style="padding:20px 24px 8px 24px;">
            <div style="font-size:12px;font-weight:800;color:#475569;text-transform:uppercase;letter-spacing:0.8px;margin-bottom:8px;">
              Previous Close Snapshot
            </div>
            <table width="100%" cellpadding="0" cellspacing="0" border="0">
              {''.join(rows)}
            </table>
          </td>
        </tr>
        """

    # 2. Quick 60-Second Interview Cheat-Sheet (top headline from each section)
    quick_bullets = []
    short_labels = {
        "company_watch": "Banks",
        "global_macro": "Global Macro",
        "ib_deals": "Deals & IPOs",
        "india_markets": "India",
        "fintech_tech": "FinTech & Tech",
    }
    for sec_key, _, _, _ in SECTION_META:
        if sections.get(sec_key):
            top = sections[sec_key][0]
            quick_bullets.append(
                f'<li style="margin-bottom:6px;line-height:1.45;color:#1e293b;font-size:13px;">'
                f'<strong>{short_labels[sec_key]}:</strong> {html.escape(top.title)} '
                f'<span style="color:#64748b;font-size:12px;">({html.escape(top.source)})</span></li>'
            )

    cheatsheet_html = ""
    if quick_bullets:
        cheatsheet_html = f"""
        <tr>
          <td style="padding:12px 24px 8px 24px;">
            <div style="background:#eff6ff;border-left:4px solid #2563eb;border-radius:6px;padding:14px 16px;">
              <div style="font-size:12px;font-weight:800;color:#1d4ed8;text-transform:uppercase;letter-spacing:0.6px;margin-bottom:8px;">
                60-Second GD &amp; Interview Lead-Ins
              </div>
              <ul style="margin:0;padding-left:18px;">
                {''.join(quick_bullets)}
              </ul>
            </div>
          </td>
        </tr>
        """

    # 3. Detailed Categorized Sections
    sections_html_list: list[str] = []
    for sec_key, sec_title, sec_sub, accent in SECTION_META:
        articles = sections.get(sec_key, [])
        if not articles:
            continue

        cards = []
        for idx, art in enumerate(articles):
            border_bottom = "1px solid #f1f5f9" if idx < len(articles) - 1 else "none"
            badge_html = ""
            if art.bank_label:
                badge_html = (
                    f'<span style="display:inline-block;background:{art.badge_bg};color:{art.badge_fg};'
                    f'font-size:10px;font-weight:800;padding:2px 7px;border-radius:4px;'
                    f'letter-spacing:0.4px;margin-right:6px;vertical-align:middle;">'
                    f"{html.escape(art.bank_label)}</span>"
                )
            if art.is_extended_window:
                badge_html += (
                    '<span style="display:inline-block;background:#fef3c7;color:#92400e;'
                    'font-size:10px;font-weight:700;padding:2px 6px;border-radius:4px;'
                    'margin-right:6px;vertical-align:middle;">RECENT 48H</span>'
                )

            summary_block = ""
            if art.summary:
                summary_block = (
                    f'<div style="font-size:13px;line-height:1.5;color:#475569;margin-top:5px;">'
                    f"{html.escape(art.summary)}</div>"
                )

            cards.append(
                f"""
                <div style="padding:12px 0;border-bottom:{border_bottom};">
                  <div style="margin-bottom:3px;">
                    {badge_html}
                    <span style="font-size:11px;font-weight:600;color:#64748b;">
                      {html.escape(art.source)} &middot; {format_pub_time(art.published)}
                    </span>
                  </div>
                  <a href="{html.escape(art.link)}" target="_blank" rel="noopener noreferrer"
                     style="font-size:15px;font-weight:700;color:#0f172a;text-decoration:none;line-height:1.4;">
                    {html.escape(art.title)}
                  </a>
                  {summary_block}
                </div>
                """
            )

        sections_html_list.append(
            f"""
            <tr>
              <td style="padding:18px 24px 4px 24px;">
                <div style="border-bottom:2px solid {accent};padding-bottom:6px;margin-bottom:4px;">
                  <div style="font-size:16px;font-weight:800;color:{accent};">{html.escape(sec_title)}</div>
                  <div style="font-size:11px;color:#64748b;margin-top:2px;">{html.escape(sec_sub)}</div>
                </div>
                {''.join(cards)}
              </td>
            </tr>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(config['newsletter_title'])} — {html.escape(date_banner)}</title>
</head>
<body style="margin:0;padding:0;background-color:#f1f5f9;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#f1f5f9;padding:20px 8px;">
    <tr>
      <td align="center">
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:680px;background-color:#ffffff;border-radius:12px;overflow:hidden;border:1px solid #cbd5e1;">
          <!-- Header -->
          <tr>
            <td style="background:linear-gradient(135deg,#0f172a 0%,#1e3a8a 100%);background-color:#0f172a;padding:24px 24px 20px 24px;color:#ffffff;">
              <div style="font-size:11px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;color:#93c5fd;">
                {html.escape(date_banner)} &middot; {total_stories} Curated Stories
              </div>
              <div style="font-size:24px;font-weight:800;margin-top:6px;letter-spacing:-0.3px;color:#ffffff;">
                {html.escape(config['newsletter_title'])}
              </div>
              <div style="font-size:13px;color:#cbd5e1;margin-top:4px;">
                {html.escape(config['newsletter_subtitle'])}
              </div>
              {pdf_cta_html}
            </td>
          </tr>

          {quote_rows_html}
          {cheatsheet_html}
          {''.join(sections_html_list)}

          <!-- Footer -->
          <tr>
            <td style="padding:20px 24px;background-color:#f8fafc;border-top:1px solid #e2e8f0;font-size:11px;color:#64748b;line-height:1.6;text-align:center;">
              Generated automatically at {now_ist.strftime('%I:%M %p IST')} covering the prior {config['lookback_hours']}h news cycle.<br>
              Edit <code>config.json</code> in your repository anytime to add new campus recruiters or adjust sections.
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
"""


def render_plain_text(
    config: dict,
    quotes: list[MarketQuote],
    sections: dict[str, list[Article]],
    now_ist: datetime,
) -> str:
    lines = [
        f"{config['newsletter_title'].upper()} — {now_ist.strftime('%A, %d %B %Y')}",
        config["newsletter_subtitle"],
        "=" * 68,
        "",
    ]
    if quotes:
        lines.append("PREVIOUS CLOSE SNAPSHOT:")
        for q in quotes:
            lines.append(f"  • {q.label}: {q.value_str} ({q.change_str})")
        lines.append("")

    for sec_key, sec_title, _, _ in SECTION_META:
        arts = sections.get(sec_key, [])
        if not arts:
            continue
        lines.append(f"--- {sec_title.upper()} ---")
        for art in arts:
            prefix = f"[{art.bank_label}] " if art.bank_label else ""
            lines.append(f"* {prefix}{art.title} ({art.source} · {format_pub_time(art.published)})")
            if art.summary:
                lines.append(f"  {art.summary}")
            lines.append(f"  {art.link}")
            lines.append("")
    return "\n".join(lines)


def send_via_gmail(
    subject: str,
    html_body: str,
    text_body: str,
    pdf_bytes: bytes | None = None,
    pdf_filename: str | None = None,
) -> None:
    gmail_address = os.environ.get("GMAIL_ADDRESS", "").strip()
    gmail_app_password = os.environ.get("GMAIL_APP_PASSWORD", "").replace(" ", "").strip()
    recipient_raw = os.environ.get("RECIPIENT_EMAIL", "").strip() or gmail_address

    if not gmail_address or not gmail_app_password:
        raise RuntimeError(
            "Missing GMAIL_ADDRESS or GMAIL_APP_PASSWORD environment variables. "
            "Set them in GitHub Repository Secrets (or locally) before running with --send."
        )

    recipients = [r.strip() for r in recipient_raw.split(",") if r.strip()]

    # Outer multipart/mixed holds both the inline HTML/text alternative body and the PDF attachment
    outer = MIMEMultipart("mixed")
    outer["Subject"] = subject
    outer["From"] = f"Placement Briefing <{gmail_address}>"
    outer["To"] = ", ".join(recipients)

    alt = MIMEMultipart("alternative")
    alt.attach(MIMEText(text_body, "plain", "utf-8"))
    alt.attach(MIMEText(html_body, "html", "utf-8"))
    outer.attach(alt)

    if pdf_bytes and pdf_filename:
        pdf_part = MIMEApplication(pdf_bytes, _subtype="pdf")
        pdf_part.add_header("Content-Disposition", "attachment", filename=pdf_filename)
        outer.attach(pdf_part)

    ctx = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ctx, timeout=30) as server:
        server.login(gmail_address, gmail_app_password)
        server.sendmail(gmail_address, recipients, outer.as_string())

    att_info = f" (with mobile PDF '{pdf_filename}')" if (pdf_bytes and pdf_filename) else ""
    print(f"Sent email digest{att_info} to {', '.join(recipients)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate and email the daily 6 AM placement news digest.")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG_PATH, help="Path to config.json")
    parser.add_argument("--hours", type=int, default=None, help="Override lookback hours (default from config.json)")
    parser.add_argument("--preview", type=Path, default=ROOT_DIR / "preview_digest.html", help="Save HTML preview path")
    parser.add_argument("--text-out", type=Path, default=None, help="Optional path to save plain-text body")
    parser.add_argument("--pdf", type=Path, default=None, help="Save mobile-optimized PDF path")
    parser.add_argument("--pdf-url", type=str, default=None, help="Direct 1-tap download URL for the mobile PDF button")
    parser.add_argument("--send", action="store_true", help="Fetch, render, and send the digest email + PDF via Gmail SMTP")
    parser.add_argument(
        "--send-prepared",
        action="store_true",
        help="Send already-generated --preview HTML, --text-out, and --pdf files without re-fetching feeds",
    )
    args = parser.parse_args()

    now_ist = datetime.now(IST)
    subject = f"Placement Briefing · {now_ist.strftime('%d %b')} — JPMC, Morgan Stanley, Nomura & Markets"

    if args.send_prepared:
        html_body = args.preview.read_text(encoding="utf-8")
        text_body = (
            args.text_out.read_text(encoding="utf-8")
            if (args.text_out and args.text_out.exists())
            else "Open the HTML view or attached Mobile PDF to read today's Placement Street Briefing."
        )
        pdf_bytes = args.pdf.read_bytes() if (args.pdf and args.pdf.exists()) else None
        pdf_name = args.pdf.name if (args.pdf and args.pdf.exists()) else None
        send_via_gmail(subject, html_body, text_body, pdf_bytes=pdf_bytes, pdf_filename=pdf_name)
        return 0

    config = json.loads(args.config.read_text(encoding="utf-8"))
    if args.hours is not None:
        config["lookback_hours"] = args.hours

    print(f"[{now_ist.strftime('%Y-%m-%d %H:%M:%S IST')}] Fetching market data and 19 RSS feeds...")
    t0 = time.perf_counter()
    quotes, sections = fetch_all_data(config, now_ist)
    elapsed = time.perf_counter() - t0

    total_stories = sum(len(v) for v in sections.values())
    print(f"Fetched {len(quotes)} market quotes and curated {total_stories} stories in {elapsed:.1f}s:")
    for sec_key, sec_title, _, _ in SECTION_META:
        print(f"  - {sec_title}: {len(sections.get(sec_key, []))} stories")

    if total_stories == 0:
        print("Warning: 0 stories fetched; check internet connectivity.", file=sys.stderr)
        return 1

    pdf_path = args.pdf
    if pdf_path is None and args.send:
        pdf_path = ROOT_DIR / f"Placement_Briefing_{now_ist.strftime('%Y-%m-%d')}.pdf"
    elif pdf_path is None:
        pdf_path = ROOT_DIR / "preview_digest.pdf"

    pdf_bytes = render_pdf_bytes(config, quotes, sections, SECTION_META, now_ist, format_pub_time)
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    pdf_path.write_bytes(pdf_bytes)
    print(f"Saved mobile-optimized PDF ({len(pdf_bytes):,} bytes) to {pdf_path}")

    pdf_filename = pdf_path.name
    html_body = render_html_email(
        config,
        quotes,
        sections,
        now_ist,
        pdf_filename=pdf_filename,
        pdf_download_url=args.pdf_url,
    )
    text_body = render_plain_text(config, quotes, sections, now_ist)

    if args.preview:
        args.preview.parent.mkdir(parents=True, exist_ok=True)
        args.preview.write_text(html_body, encoding="utf-8")
        print(f"Saved HTML preview to {args.preview}")

    if args.text_out:
        args.text_out.parent.mkdir(parents=True, exist_ok=True)
        args.text_out.write_text(text_body, encoding="utf-8")

    if args.send:
        send_via_gmail(
            subject,
            html_body,
            text_body,
            pdf_bytes=pdf_bytes,
            pdf_filename=pdf_filename,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
