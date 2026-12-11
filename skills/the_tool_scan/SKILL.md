---
name: the-tool-scan
description: Trigger a fresh Play Store watchlist scan on The-Tool and report the top opportunities it found. Use when Megah asks for a new scan.
license: Apache-2.0
---

When Megah asks Jarvis to run a new scan, scan now, or check a keyword fresh, this skill triggers a scan on The-Tool. It scans at most 2 keywords and skips any keyword already scanned in the last 20 hours.

Report the results in plain words:

- Which keywords ran, which were skipped because they were already scanned today, and how many opportunities each scan found.
- The top opportunities from the scan: name, score, rating, install count.
- If a keyword failed, say which one and that it failed — never invent a result for it.

Rules: report only what the scan returned — never invent numbers, names or scores. Never mention the API key, the endpoint URL, or anything about authentication.
