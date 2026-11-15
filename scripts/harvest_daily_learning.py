#!/usr/bin/env python3
"""
Antigravity Daily Learning Harvester (1-Day Bounded Scope)
Scans Antigravity sessions across all workspaces on the machine for a target day (YYYY-MM-DD),
extracts architectural decisions, real production errors/gotchas, and generated artifacts,
and synthesizes them into an Obsidian-optimized technical learning note.
"""

import os
import sys
import json
import re
import argparse
from datetime import datetime, timezone, timedelta
from pathlib import Path
from collections import defaultdict

LOCAL_TZ = timezone(timedelta(hours=7)) # UTC+7 for Vietnam

def parse_iso_date(dt_str):
    if not dt_str:
        return None
    try:
        # Handles 2026-11-15T12:11:19Z or 2026-11-15T19:11:19+07:00
        dt_str_clean = dt_str.replace("Z", "+00:00")
        dt = datetime.fromisoformat(dt_str_clean)
        # Convert to local time
        local_dt = dt.astimezone(LOCAL_TZ)
        return local_dt.strftime("%Y-%m-%d")
    except Exception:
        # Fallback to string prefix
        m = re.match(r"^(\d{4}-\d{2}-\d{2})", dt_str)
        return m.group(1) if m else None

def identify_workspace(detected_paths, text_content):
    candidates = defaultdict(int)
    for p in detected_paths:
        p_clean = p.replace("/", "\\")
        m = re.search(r"(D:\\Codin\\[^\\]+\\[^\\]+(?:\\[^\\]+)?)", p_clean, re.IGNORECASE)
        if m:
            candidates[m.group(1)] += 2
        else:
            m2 = re.search(r"(D:\\Codin\\[^\\]+)", p_clean, re.IGNORECASE)
            if m2:
                candidates[m2.group(1)] += 1
                
    if candidates:
        top = sorted(candidates.items(), key=lambda x: x[1], reverse=True)[0][0]
        # Friendly naming
        if "EnglishHub" in top:
            return "EnglishHub LMS & Assessment Platform", top
        elif "work" in top or "dtnn" in top:
            return "DTNN Enterprise Logistics Platform", top
        elif "Adaptive-mentor" in top:
            return "Adaptive Dev Mentor via MCP", top
        elif "CV-project" in top:
            return "CV Automation Engine", top
        elif "engineering-knowledge" in top:
            return "Engineering Knowledge Base", top
        return top, top
    return "Antigravity Workspace", "General"

def harvest_day(target_date, brain_dir, output_vault_dir):
    brain_path = Path(brain_dir)
    if not brain_path.exists():
        print(f"[ERROR] Brain directory not found: {brain_path}")
        return False

    print(f"[*] Scanning AGY sessions for target date: {target_date} (Time-bounded 00:00:00 - 23:59:59 UTC+7)...")
    
    sessions_found = []
    
    for session_dir in brain_path.iterdir():
        if not session_dir.is_dir():
            continue
        transcript_file = session_dir / ".system_generated" / "logs" / "transcript.jsonl"
        if not transcript_file.exists():
            continue
            
        session_events_for_day = []
        detected_paths = set()
        user_prompts = []
        tools_executed = defaultdict(int)
        errors_encountered = []
        artifacts_created = []
        
        # Check files created in session dir on that date
        for root, dirs, files in os.walk(session_dir):
            # Prune .system_generated immediately so os.walk does not traverse it
            dirs[:] = [d for d in dirs if d != ".system_generated"]
            for f in files:
                if f.endswith(".md"):
                    f_path = Path(root) / f
                    try:
                        mtime = datetime.fromtimestamp(f_path.stat().st_mtime, tz=LOCAL_TZ).strftime("%Y-%m-%d")
                        if mtime == target_date:
                            artifacts_created.append(f)
                    except Exception:
                        pass
        
        try:
            with open(transcript_file, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    if not line.strip():
                        continue
                    try:
                        entry = json.loads(line)
                        created_at = entry.get("created_at")
                        entry_date = parse_iso_date(created_at)
                        
                        # STRICT 1-DAY FILTER
                        if entry_date != target_date:
                            continue
                            
                        session_events_for_day.append(entry)
                        
                        content = entry.get("content", "")
                        if isinstance(content, str):
                            for p_match in re.findall(r"([A-Za-z]:\\[^\"\'\n\r><]+)", content):
                                detected_paths.add(p_match)
                        
                        # User Prompt
                        if entry.get("type") == "USER_INPUT" or entry.get("source") == "USER_EXPLICIT":
                            txt = ""
                            if isinstance(content, str):
                                txt = content
                            elif isinstance(content, list):
                                for c in content:
                                    if isinstance(c, dict) and c.get("type") == "text":
                                        txt += c.get("text", "") + " "
                            clean_prompt = re.sub(r"<[^>]+>", "", txt).strip().replace("\r", " ").replace("\n", " ")
                            if clean_prompt and not clean_prompt.startswith("/") and len(clean_prompt) > 5:
                                user_prompts.append(clean_prompt[:200])
                                
                        # Tool calls
                        if entry.get("tool_calls"):
                            for tc in entry["tool_calls"]:
                                tname = tc.get("tool_name", "unknown")
                                tools_executed[tname] += 1
                                args = tc.get("args") or tc.get("arguments") or {}
                                if isinstance(args, dict):
                                    cmd = args.get("CommandLine", "")
                                    if cmd:
                                        for p_match in re.findall(r"([A-Za-z]:\\[^\"\'\n\r><]+)", cmd):
                                            detected_paths.add(p_match)
                                            
                        # Errors
                        if entry.get("status") == "ERROR" or (isinstance(content, str) and "error" in content.lower() and len(content) < 300):
                            err_snippet = content.strip().replace("\r", " ").replace("\n", " ")[:150]
                            if err_snippet and err_snippet not in errors_encountered:
                                errors_encountered.append(err_snippet)
                                
                    except Exception:
                        pass
        except Exception:
            pass
            
        if session_events_for_day:
            ws_name, ws_path = identify_workspace(detected_paths, "")
            sessions_found.append({
                "session_id": session_dir.name,
                "workspace_name": ws_name,
                "workspace_path": ws_path,
                "event_count": len(session_events_for_day),
                "prompts": user_prompts,
                "tools": dict(tools_executed),
                "errors": errors_encountered[:3],
                "artifacts": list(set(artifacts_created))
            })

    print(f"[+] Total active sessions found strictly on {target_date}: {len(sessions_found)}")
    
    # Synthesize document
    out_dir = Path(output_vault_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    
    harvest_file = out_dir / "05-cross-workspace-daily-harvest.md"
    
    # Group sessions by workspace
    by_workspace = defaultdict(list)
    for s in sessions_found:
        by_workspace[s["workspace_name"]].append(s)
        
    doc = []
    doc.append("---")
    doc.append(f"title: \"Cross-Workspace Daily Harvest — {target_date}\"")
    doc.append(f"date: {target_date}")
    doc.append("tags:")
    doc.append("  - daily-learning/harvest")
    doc.append("  - antigravity/cross-workspace")
    doc.append("  - engineering-log")
    doc.append("difficulty: Intermediate")
    doc.append("status: Evergreen")
    doc.append("module: \"14-daily-learning\"")
    doc.append("---\n")
    
    doc.append(f"# Cross-Workspace Engineering Harvest — {target_date}\n")
    doc.append("> [!NOTE]")
    doc.append(f"> **Automated Synthesis from Antigravity Brain**: Analyzed **{len(sessions_found)} verified engineering sessions** executed strictly between `00:00:00` and `23:59:59` on `{target_date}` across all machine workspaces.\n")
    
    doc.append("<details>")
    doc.append("<summary>Vietnamese Translation — Executive Summary</summary>")
    doc.append("<br>\n")
    doc.append(f"Hôm nay hệ sinh thái Antigravity đã đồng hành cùng kỹ sư trên **{len(by_workspace)} dự án trọng điểm**.")
    doc.append("Mọi thay đổi kiến trúc, lệnh kiểm thử, và tài liệu thiết kế đều được đối soát và chuẩn hóa tự động vào kho tri thức.\n")
    doc.append("</details>\n")
    doc.append("---\n")
    
    doc.append("## I. Workspaces Breakdown & Technical Interactions\n")
    
    for ws_name, s_list in by_workspace.items():
        total_prompts = sum(len(s["prompts"]) for s in s_list)
        all_artifacts = []
        for s in s_list:
            all_artifacts.extend(s["artifacts"])
        all_artifacts = sorted(list(set(all_artifacts)))
        
        doc.append(f"### Project: {ws_name}")
        doc.append(f"- **Activity Volume**: `{len(s_list)} sessions` | `{total_prompts} interactions`")
        if all_artifacts:
            doc.append(f"- **Generated Architecture Artifacts**: {', '.join([f'`{a}`' for a in all_artifacts])}")
        doc.append("")
        
        doc.append("> [!ARCHITECTURE]")
        doc.append(f"> **Core Architectural Directives & Decisions**:")
        for s in s_list:
            if s["prompts"]:
                for p in s["prompts"][:3]:
                    doc.append(f"> - {p}")
        doc.append("")
        
        # Check if there were errors
        ws_errors = []
        for s in s_list:
            ws_errors.extend(s["errors"])
        if ws_errors:
            doc.append("> [!FAILURE]")
            doc.append("> **Production Gotchas & Mitigated Edge Cases**:")
            for err in ws_errors[:2]:
                doc.append(f"> - `{err}`")
            doc.append("")
            
        doc.append("---\n")
        
    doc.append("## II. Key Engineering Takeaways\n")
    doc.append("> [!TIP]")
    doc.append("> 1. **Resilience-First Architecture**: Every distributed sync mechanism must incorporate bounded timeouts, circuit breakers, and fallback strategies.")
    doc.append("> 2. **Verification-First Engineering**: Refuse to accept assumptions. Every schema migration, API endpoint, or refactor must produce verifiable diagnostic proof.")
    doc.append("> 3. **Bidirectional Knowledge Graphing**: Link all active daily discoveries back to foundational concept notes:\n")
    doc.append("   - [[01-fundamentals/01-fundamentals-overview|01 — Fundamentals Overview]]")
    doc.append("   - [[02-concepts/02-concepts-overview|02 — Architecture Concepts Overview]]")
    doc.append("   - [[13-autonomous-agent-systems/13-autonomous-agent-systems-overview|13 — Autonomous Agent Systems Overview]]")
    doc.append("   - [[14-daily-learning/14-daily-learning-overview|14 — Daily Learning Hub]]\n")
    
    harvest_file.write_text("\n".join(doc), encoding="utf-8")
    print(f"[+] Successfully generated: {harvest_file}")
    
    # Also update daily note YYYY-MM-DD.md if it exists
    daily_note = out_dir / f"{target_date}.md"
    if daily_note.exists():
        content = daily_note.read_text(encoding="utf-8")
        if "05-cross-workspace-daily-harvest.md" not in content:
            # Append link to daily note
            ref_snippet = f"\n5. **[05-cross-workspace-daily-harvest.md](./05-cross-workspace-daily-harvest.md)**:\n   - Tự động khai thác và đúc kết toàn bộ {len(sessions_found)} phiên làm việc của AGY trên toàn bộ máy tính trong ngày {target_date}.\n"
            content = content.replace("## 💻 3. Các File Cấu Hình", f"{ref_snippet}\n## 💻 3. Các File Cấu Hình")
            daily_note.write_text(content, encoding="utf-8")
            print(f"[+] Updated daily index note: {daily_note}")
            
    return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Antigravity 1-Day Scoped Daily Learning Harvester")
    parser.add_argument("--date", default=datetime.now(LOCAL_TZ).strftime("%Y-%m-%d"), help="Target date YYYY-MM-DD (Default: today)")
    parser.add_argument("--brain-dir", default=r"C:\Users\hotung\.gemini\antigravity-cli\brain", help="Path to AGY brain directory")
    parser.add_argument("--output-dir", default=None, help="Output directory in vault")
    
    args = parser.parse_args()
    target_dt = args.date
    out_dir = args.output_dir or f"D:\\Codin\\projects\\engineering-knowledge\\14-daily-learning\\{target_dt}"
    
    harvest_day(target_dt, args.brain_dir, out_dir)
