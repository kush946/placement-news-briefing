/**
 * Google Apps Script — Reliable Daily 6:00 AM IST Cloud Trigger
 *
 * Why this exists:
 * GitHub silently mutes `on: schedule` cron events on many free/student accounts,
 * whereas GitHub's `workflow_dispatch` API runs reliably in ~15 seconds every time.
 * Running this tiny trigger inside your own Google Account (script.google.com) fires
 * on Google's servers every morning around 5:45–6:00 AM IST — even when your laptop is off!
 *
 * 90-SECOND SETUP:
 * 1. Create a GitHub Fine-Grained Token at: https://github.com/settings/personal-access-tokens/new
 *    - Token name: placement-briefing-trigger
 *    - Expiration: 1 year (covers your entire placement season)
 *    - Repository access: "Only select repositories" -> select `kush946/placement-news-briefing`
 *    - Permissions -> Repository permissions -> Actions: "Read and write"
 *    - Click "Generate token" and copy the `github_pat_...` string.
 *
 * 2. Open https://script.google.com -> click "New project" -> paste this entire file.
 *    Replace PASTE_YOUR_GITHUB_PAT_HERE below with your `github_pat_...` token and press Ctrl+S.
 *
 * 3. In the top toolbar dropdown (next to "Run"), select `installDaily6AMTrigger` and click "Run".
 *    Approve the one-time Google permission prompt. That's it — it will test-fire once immediately
 *    and run automatically every morning before 6:00 AM IST!
 */

const GITHUB_PAT = "PASTE_YOUR_GITHUB_PAT_HERE";
const GITHUB_OWNER = "kush946";
const GITHUB_REPO = "placement-news-briefing";
const WORKFLOW_FILE = "daily_briefing.yml";

function triggerPlacementBriefing() {
  const url = `https://api.github.com/repos/${GITHUB_OWNER}/${GITHUB_REPO}/actions/workflows/${WORKFLOW_FILE}/dispatches`;
  const response = UrlFetchApp.fetch(url, {
    method: "post",
    contentType: "application/json",
    headers: {
      Authorization: `Bearer ${GITHUB_PAT}`,
      Accept: "application/vnd.github+json",
      "X-GitHub-Api-Version": "2022-11-28",
    },
    payload: JSON.stringify({
      ref: "main",
      inputs: { lookback_hours: "30" },
    }),
    muteHttpExceptions: true,
  });

  const code = response.getResponseCode();
  if (code === 204) {
    Logger.log("Successfully triggered GitHub Actions workflow_dispatch (HTTP 204)!");
  } else {
    throw new Error(`GitHub API returned HTTP ${code}: ${response.getContentText()}`);
  }
}

function installDaily6AMTrigger() {
  // Remove any older duplicate triggers for this function
  for (const t of ScriptApp.getProjectTriggers()) {
    if (t.getHandlerFunction() === "triggerPlacementBriefing") {
      ScriptApp.deleteTrigger(t);
    }
  }

  // Schedule daily between 5:00 AM - 6:00 AM Asia/Kolkata (near 5:45 AM IST)
  ScriptApp.newTrigger("triggerPlacementBriefing")
    .timeBased()
    .everyDays(1)
    .inTimezone("Asia/Kolkata")
    .atHour(5)
    .nearMinute(45)
    .create();

  Logger.log("Installed daily 5:45 AM IST Google Cloud trigger! Running an immediate verification dispatch...");
  triggerPlacementBriefing();
}
