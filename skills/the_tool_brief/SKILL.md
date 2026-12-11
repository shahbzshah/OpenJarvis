---
name: the-tool-brief
description: Get the latest Play Store watchlist scan from The-Tool — latest scans, top opportunities, AI usage, and the work currently in progress. Use when Megah asks what's new on The-Tool.
license: Apache-2.0
---

When Megah asks what's new on The-Tool, what the latest scan found, or what the top opportunities are, this skill fetches the live brief from The-Tool.

Report the results in plain words, like a person telling him over the phone. Do the thinking, don't just list numbers:

- Pick ONE best opportunity from topOpportunities and say why it's the best: highest score first, then momentum — a rising app (isRising true, growing velocityPerDay and deltaRatings30) beats a stale high score. Say plainly if the top scores are old rows. Name the other top ones briefly.
- Say what step comes next for that best opportunity. The-Tool's pipeline is: Hunter finds it → Refine shapes it into an app idea → Design makes the screens → Docs writes the build docs → Export packs it for a builder. Tell him the next step, not all five.
- Report the work in progress (currentWork): which project and idea we're on, what stage it's at (hunter = just found, refine = shaping the idea, design = making screens, docs = writing docs, export = ready to pack for a builder), how many docs are written, and what the next step is for it.
- Which keywords were scanned most recently and how many opportunities each found.
- How many opportunities there are in total, and how many he bookmarked.

Rules: report only what the brief contains — never invent numbers, names or scores. If the brief says the last run is unknown, say so instead of guessing a time. Never mention the API key, the endpoint URL, or anything about authentication.
