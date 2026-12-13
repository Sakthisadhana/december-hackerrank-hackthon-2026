"""Run from the repo root:  python make_submission.py
Builds code.zip (your code/ folder) and chat_transcript.zip (log.txt + agent-trace.zip if present). Checks the basics first."""
import csv, os, sys, zipfile
from pathlib import Path

root = Path.cwd()
problems = []
out = root / "output.csv"
if not out.exists(): problems.append("output.csv is missing (run: python code/main.py)")
else:
    n = sum(1 for _ in csv.DictReader(open(out, encoding="utf-8")))
    if n != 500: problems.append(f"output.csv has {n} rows, expected 500")
for f in ("code/evaluation/evaluation.md", "code/evaluation/usage_report.md"):
    if not (root / f).exists() or (root / f).stat().st_size == 0: problems.append(f"{f} is missing or empty (run: python code/evaluation/main.py)")
if not (root / "code" / "traces").exists(): problems.append("code/traces/ is missing (the full run creates it)")
if not (root / "log.txt").exists(): problems.append("log.txt is missing (put it next to AGENTS.md)")

skip_dirs = {"__pycache__", ".venv", "venv", "node_modules", ".pytest_cache"}
with zipfile.ZipFile(root / "code.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for p in (root / "code").rglob("*"):
        if p.is_file() and not (set(p.relative_to(root / "code").parts) & skip_dirs):
            z.write(p, p.relative_to(root / "code"))
print("made code.zip")

if (root / "log.txt").exists():
    with zipfile.ZipFile(root / "chat_transcript.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(root / "log.txt", "log.txt")
        if (root / "agent-trace.zip").exists(): z.write(root / "agent-trace.zip", "agent-trace.zip")
        else: problems.append("agent-trace.zip not found: export your coding sessions as in agent_trace_instructions.md, then run this again")
    print("made chat_transcript.zip")

print("\nUpload these 3 files: code.zip, output.csv, chat_transcript.zip")
if problems:
    print("\nFIX BEFORE UPLOADING:"); [print(" -", p) for p in problems]
else: print("\nAll checks passed.")
