---
name: harvest-daily-learning
description: Use this skill to automatically harvest, extract, and synthesize engineering lessons, architectural decisions, and failure modes from all Antigravity sessions across workspaces on the user's machine for a specific target day into the daily learning vault.
---

# Harvest Daily Learning Skill

This skill provides an automated workflow to inspect Antigravity conversation transcripts (`~/.gemini/antigravity-cli/brain/`) strictly within a 1-day time window (`YYYY-MM-DD`), extract practical engineering knowledge, and compile it into `14-daily-learning/YYYY-MM-DD/`.

## When to Use

- When the user asks to "tổng hợp nhật ký học tập hôm nay", "đọc lịch sử các workspace trong ngày", "cập nhật daily learning", or "harvest daily logs".
- When closing a daily working session to ensure real-world lessons, bug fixes, and architecture choices are permanently captured in the Obsidian knowledge graph.

## Step-by-Step Procedure

### 1. Identify Target Date
- Default is today's local date (`YYYY-MM-DD`).
- If the user specifies another date (e.g., yesterday `2026-11-15`), pass `--date <YYYY-MM-DD>`.

### 2. Execute Harvester Script
Run the verified harvesting engine from repository root:

```powershell
python scripts/harvest_daily_learning.py --date <YYYY-MM-DD>
```

### 3. Verify Output
Verify that:
1. `14-daily-learning/<YYYY-MM-DD>/05-cross-workspace-daily-harvest.md` was generated.
2. `14-daily-learning/<YYYY-MM-DD>/<YYYY-MM-DD>.md` has been updated with the reference.
3. Review the generated notes to ensure proper Obsidian callouts (`[!ARCHITECTURE]`, `[!FAILURE]`, `[!TIP]`) and wikilinks to foundational modules.
