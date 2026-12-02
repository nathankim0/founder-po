#!/usr/bin/env python3
"""Check the .po/ memory folder against founder-po size and freshness rules.

Usage: python3 po_lint.py [path-to-.po]   (default: ./.po)
Exit code 0 = clean, 1 = warnings printed. Standard library only.
"""
import re
import sys
from datetime import date, datetime
from pathlib import Path

CAPS = {"product.md": 60, "now.md": 60}
LEARNINGS_MAX = 30
DAILY_MAX_LINES = 40
HANDOFF_MAX_LINES = 80
LEARNINGS_MAX_LINES = 45
FACT_RECHECK_DAYS = 90
DAILY_KEEP_DAYS = 14
HYPOTHESIS_MAX_DAYS = 30
IDEAS_MIN = 10


def lines(p):
    return p.read_text(encoding="utf-8", errors="ignore").splitlines()


def parse_date(s):
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        return None


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".po")
    if not root.is_dir():
        print(f"no {root}/ folder: copy the skill's templates/ there first")
        return 1
    today = date.today()
    warn = []

    for name, cap in CAPS.items():
        p = root / name
        if not p.exists():
            warn.append(f"{name}: missing")
        elif len(lines(p)) > cap:
            warn.append(f"{name}: {len(lines(p))} lines > {cap}. Rewrite it shorter.")

    lp = root / "learnings.md"
    if lp.exists():
        all_lines = lines(lp)
        if len(all_lines) > LEARNINGS_MAX_LINES:
            warn.append(f"learnings.md: {len(all_lines)} lines > {LEARNINGS_MAX_LINES}. Keep one line per item.")
        items = [l for l in all_lines if re.match(r"^- \[(사실|가설|결정)\]", l)]
        if len(items) > LEARNINGS_MAX:
            warn.append(f"learnings.md: {len(items)} items > {LEARNINGS_MAX}. Merge, drop overturned or expired items.")
        for l in items:
            short = l[:60]
            m = re.search(r"(근거|이유):\s*([^(]*)", l)
            evidence = m.group(2).strip() if m else ""
            if not evidence or evidence.startswith(("?", "<")):
                warn.append(f"learnings.md: missing evidence/reason: {short}")
            if l.startswith("- [사실]"):
                m = re.search(r"확인 (\d{4}-\d{2}-\d{2})", l)
                d = parse_date(m.group(1)) if m else None
                if d is None:
                    warn.append(f"learnings.md: fact without 확인 date: {short}")
                elif (today - d).days > FACT_RECHECK_DAYS:
                    warn.append(f"learnings.md: fact not rechecked for {FACT_RECHECK_DAYS}+ days: {short}")
            if l.startswith("- [가설]"):
                m = re.search(r"제기 (\d{4}-\d{2}-\d{2})", l)
                d = parse_date(m.group(1)) if m else None
                if d is None:
                    warn.append(f"learnings.md: hypothesis without 제기 date: {short}")
                elif (today - d).days > HYPOTHESIS_MAX_DAYS:
                    warn.append(f"learnings.md: hypothesis expired (제기 {d} + {HYPOTHESIS_MAX_DAYS}d): {short}")
            if l.startswith("- [결정]") and "재검토" not in l:
                warn.append(f"learnings.md: decision without 재검토 조건: {short}")

    dd = root / "daily"
    if dd.is_dir():
        for p in sorted(dd.glob("*.md")):
            d = parse_date(p.stem[:10])
            if d and (today - d).days > DAILY_KEEP_DAYS:
                warn.append(f"daily/{p.name}: older than {DAILY_KEEP_DAYS} days -> move to archive/daily/")
            if len(lines(p)) > DAILY_MAX_LINES:
                warn.append(f"daily/{p.name}: {len(lines(p))} lines > {DAILY_MAX_LINES}")
        # Ideas: whether two ideas mean the same is judged by the judge role
        # (references/roles.md), not here. Lint only checks what can be counted:
        # enough ideas, a 공급원: line, and exact repeats left unmarked.
        def ideas(path):
            out, on = [], False
            for l in lines(path):
                if l.startswith("## "):
                    on = l.startswith("## 아이디어")
                elif on and l.startswith("- ") and "<" not in l:
                    marked = "(겹침" in l or "(재등장" in l
                    text = re.sub(r"\((뒤집기|재등장|겹침)[^)]*\)", "", l[2:])
                    out.append((re.sub(r"\W+", "", text).lower(), marked))
            return out

        files = sorted(dd.glob("*.md"))
        cur_all = ideas(files[-1]) if files else []
        if cur_all:
            name = files[-1].name
            if len(cur_all) < IDEAS_MIN:
                warn.append(f"daily/{name}: {len(cur_all)} ideas < {IDEAS_MIN}. Raise more before scoring")
            if not any(l.startswith("공급원:") for l in lines(files[-1])):
                warn.append(f"daily/{name}: missing 공급원: line")
            newest = parse_date(files[-1].stem[:10])
            recent = [f for f in files[:-1] if not newest or not parse_date(f.stem[:10])
                      or (newest - parse_date(f.stem[:10])).days <= DAILY_KEEP_DAYS]
            seen = {t for f in recent for t, _ in ideas(f)}
            unmarked = [t for t, marked in cur_all if not marked and t in seen]
            if unmarked:
                warn.append(f"daily/{name}: {len(unmarked)} ideas repeat earlier days word for word without (겹침: ...) or (재등장: ...)")
            marked = sum(1 for _, m in cur_all if m)
            if marked * 10 > len(cur_all) * 3:
                warn.append(f"daily/{name}: {marked}/{len(cur_all)} ideas are repeats. Change the inputs (sources, data) before the next run")

    hd = root / "handoff"
    if hd.is_dir():
        for p in sorted(hd.glob("*.md")):
            ls = lines(p)
            if len(ls) > HANDOFF_MAX_LINES:
                warn.append(f"handoff/{p.name}: {len(ls)} lines > {HANDOFF_MAX_LINES}. Split the task.")
            text = "\n".join(ls)
            for sec in ("## 완료 기준", "## 측정", "## 결과"):
                if sec not in text:
                    warn.append(f"handoff/{p.name}: missing section '{sec}'")
            st = next((l for l in ls if l.startswith("상태:")), None)
            if st is None:
                warn.append(f"handoff/{p.name}: no 상태: line")
            elif re.search(r"수락|폐기", st):
                warn.append(f"handoff/{p.name}: closed ({st.strip()}) -> move to archive/handoff/")

    data = root / "data"
    if data.is_dir():
        files = [f for f in data.rglob("*") if f.is_file()]
        if len(files) > 20:
            warn.append(f"data/: {len(files)} files > 20. Move judged results to archive/.")

    now = root / "now.md"
    if now.exists():
        bets = [l for l in lines(now) if re.match(r"^- B\d+:", l)]
        if len(bets) > 5:
            warn.append(f"now.md: {len(bets)} active bets > 5. Judge or stop some before adding more.")

    if warn:
        print("\n".join(warn))
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
