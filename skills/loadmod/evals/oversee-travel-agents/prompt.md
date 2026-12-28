---
tags: [loadmod, oversee]
max_turns: 25
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our business travel tool has three AI agents: one finds flights, one books hotels, one checks company policy. A coordinator hands them the work. An assistant types "get the sales team of 9 to Lisbon for the 14th" and comes back later. Flights can't be cancelled after booking, most hotels can. How does she stay in control?
