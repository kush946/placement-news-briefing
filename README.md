# Placement Street Briefing (Daily 6:00 AM IST)

Zero-cost, zero-API-key automated morning newsletter built for campus placements at **JPMorgan Chase (JPMC)**, **Morgan Stanley**, **Nomura**, and peer institutions.

Every morning around **6:00 AM IST** (even when your laptop is off), GitHub Actions fetches 19 global & Indian financial/tech RSS feeds plus previous market closes, filters out retail stock-tip clickbait, deduplicates overlapping headlines, and emails you a mobile-friendly HTML briefing.

---

## What's Inside Each Morning Email

1. **Previous Close Snapshot** — Nifty 50, Sensex, S&P 500, Nasdaq, Nikkei 225 (key for Nomura), US 10Y Treasury Yield (in bps), USD/INR, Brent Crude, and Gold.
2. **60-Second GD & Interview Lead-Ins** — Single-glance top story from each domain for busy interview mornings.
3. **Target Bank Watch** — Dedicated, balanced slots for **JPMorgan**, **Morgan Stanley**, **Nomura**, and bulge-bracket peers (Goldman Sachs, Citi, BofA, Barclays, UBS, BlackRock).
4. **Global Markets & Macro** — Fed, BOJ, sovereign bond yields, FX, commodities, Wall Street.
5. **Investment Banking, M&A & Capital Markets** — Acquisitions, buyouts, IPOs, QIPs, private equity, debt issuances.
6. **Indian Markets, RBI & Banking Sector** — Nifty/Sensex drivers, RBI & SEBI policy, banking updates.
7. **FinTech, Quant & Banking Tech** — AI in banking, algorithmic/electronic trading, cloud, cybersecurity, UPI & payments (tailored for SDE, Quant, and Tech Analyst interviews).

---

## 5-Minute Cloud Setup (Free via GitHub Actions + Gmail)

### Step 1: Generate a Gmail App Password (1 minute)
1. Ensure **2-Step Verification** is turned on for your Google Account.
2. Open **[Google App Passwords](https://myaccount.google.com/apppasswords)**.
3. Enter an app name like `Placement Briefing` and click **Create**.
4. Copy the **16-character App Password** shown on screen (spaces don't matter).

### Step 2: Push This Folder to a GitHub Repository (2 minutes)
Create a new repository on [github.com/new](https://github.com/new) (Public or Private — both include plenty of free GitHub Actions minutes), then run inside this folder:

```powershell
git init
git add .
git commit -m "Initial commit: daily 6 AM placement news briefing"
git branch -M main
git remote add origin https://github.com/<YOUR_USERNAME>/placement-news-briefing.git
git push -u origin main
```

### Step 3: Add Repository Secrets (1 minute)
In your GitHub repository, go to **Settings → Secrets and variables → Actions → New repository secret** and add:

| Secret Name | Value | Required? |
| :--- | :--- | :--- |
| `GMAIL_ADDRESS` | Your Gmail address (e.g. `you@gmail.com`) | **Yes** |
| `GMAIL_APP_PASSWORD` | The 16-character Google App Password from Step 1 | **Yes** |
| `RECIPIENT_EMAIL` | Receiver email (or comma-separated list to share with placement prep friends!). Defaults to `GMAIL_ADDRESS` if left unset. | Optional |

### Step 4: Send Your First Test Email Immediately (30 seconds)
1. Click the **Actions** tab in your GitHub repository.
2. Select **Daily 6 AM Placement News Briefing** on the left sidebar.
3. Click **Run workflow → Run workflow**.
4. Within ~15 seconds, check your Gmail inbox!

---

## Local Preview & Customization

### Preview locally without Gmail credentials
```powershell
python src/digest.py --preview preview_digest.html
```
Open `preview_digest.html` in any browser to inspect the rendered newsletter.

### Customize companies or story counts
Edit [`config.json`](config.json):
- Add new campus recruiters (e.g. `"de shaw"`, `"tower research"`, `"american express"`, `"wells fargo"`) under `target_banks`.
- Adjust how many stories appear per category under `max_items_per_section`.
- Adjust `lookback_hours` (default `30`, which at 6:00 AM IST covers the entire previous day in India plus overnight US market close).

> **Note on GitHub Cron Inactivity:** GitHub automatically pauses scheduled workflows if a repository has zero commits/activity for 60 consecutive days. During your placement semester, you can simply click "Keep scheduled workflows enabled" if GitHub emails a reminder after 60 days, or tweak `config.json` as new companies visit campus.
