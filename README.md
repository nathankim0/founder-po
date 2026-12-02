<p align="center">
  <img src="assets/banner.png" alt="founder-po banner" width="100%">
</p>

<p align="center">
  <b>English</b> · <a href="README.ko.md">한국어</a> · <a href="README.zh.md">中文</a> · <a href="README.es.md">Español</a>
</p>

# founder-po

**An agent that decides what your app should build next, and why, the way a seasoned startup founder would.**

## What it is

founder-po is an agent skill for product work. Ask it "what should we do next?" or run it every morning. It figures out which growth stage the product is in and finds the single biggest bottleneck. It then picks one to three bets and writes task specs that other agents or people can execute without extra context. When results come back, it judges them on evidence.

It does not write code or manage agents. It only makes product decisions, writes the specs, and judges the results, so you can pair it with any orchestrator or coding agent.

## Why it exists

Ideation, metric reviews, viral experiments, and deciding what to build usually fall on one person, from scratch, every day. Generic PM prompts give generic advice, and long-running agents tend to bloat their memory until stale guesses look like facts.

founder-po solves this in three ways:

- **Specific knowledge.** Its rules come from 99 public talks by product teams at Toss and Daangn, two large Korean consumer apps, and every rule cites the exact moment in the source video.
- **Conflicts settled by condition.** Where the talks disagree, it does not pick one side. It turns each disagreement into a rule that says which side applies when: 31 rules in `references/conflicts.md`.
- **Memory that stays small.** It rewrites its state each run instead of appending to it, so what it reads stays roughly constant no matter how many days it runs.

## What it does

| Mode | When | What happens |
|---|---|---|
| What next | "what should we do next", "why aren't we growing", a scheduled morning run | stage check, bottleneck, 10+ ideas, scored bets, read-only checks run on the spot, one recommendation, specs only for product changes |
| Review | results come back from a handed-off task | accept, request changes, or drop, based only on returned evidence |
| Ideation | "give me ideas for X" | ideas mined from behavior traces, drop-off points, and proven mechanics |
| Metrics | "look at our numbers" | retention plateau, Carrying Capacity (daily new users ÷ daily churn rate), aha moment, activation, inflow breakdown |
| From zero | a new product before product-market fit | the cheapest test of one core hypothesis (fake landing page, manual MVP) |

The morning run is review first, then what next. The skill keeps these files in a `.po/` folder in your project:

- `product.md`: what the product is and where its data comes from
- `now.md`: the current bottleneck and active bets, rewritten each run
- `learnings.md`: at most 30 items, each tagged fact, hypothesis, or decision
- one short daily log and one spec file per task

`scripts/po_lint.py` checks size limits and stale items.

## Example

This is a real first morning run on the open-source [Bluesky app](https://github.com/bluesky-social/social-app), with no access to its analytics. The skill writes in Korean; this excerpt from the `.po/now.md` it created is translated:

```text
## Stage and bottleneck
- Stage: unknown. Cohort retention is not visible
- Bottleneck: measurement. Retention, inflow, and funnel numbers are all unavailable;
  app events go only to a private server (checked 2026-12-02)

## Active bets
- B1: Build a lower-bound weekly cohort retention from public protocol data. Judge on 2026-12-05
- B2: Check whether follows in the first 24 hours (the app's own "follow 10" hint)
      predict week-4 activity. After B1. Judge on 2026-12-09
- B3: Audit missing events on the signup → first-happy-experience funnel. Judge on 2026-12-04

## Needs a human decision
- Read access to internal analytics. Recommendation: ask for one read-only
  retention and funnel dashboard
```

The skill refused to invent feature ideas without numbers. It found the app's own aha-moment guess in the code (`follow-10`) and turned it into a testable spec, and it flagged the decision only a human could make. The trial also exposed gaps, such as having no path when the only data source is a permission request, and those were fixed before release.

## Requirements

- An agent that loads skills (Claude Code, Codex, or anything that reads `SKILL.md`)
- Python 3 for `scripts/po_lint.py` (standard library only)

## Install

Claude Code plugin:

```bash
claude plugin marketplace add nathankim0/founder-po
claude plugin install founder-po@founder-po
```

Any agent, by copying the skill folder:

```bash
git clone https://github.com/nathankim0/founder-po.git
cp -R founder-po/skills/founder-po ~/.claude/skills/   # or your agent's skills folder
```

## Usage

In your app's repository, ask in plain words, such as "what should we do next?" or "오늘 할 일 정해". The first run creates `.po/` and fills `product.md` from the repository. Write where your metrics live into its "data sources" section, so each run queries fresh numbers instead of trusting memory.

For a daily run, schedule your agent to send the same request every morning. With Claude Code, for example (illustrative):

```bash
cd /path/to/your-app && claude -p "오늘 할 일 정해"
```

Task specs land in `.po/handoff/`. Give them to your coding agent or orchestrator. The executor fills in the "result" section and sets the status to "result arrived", and the next run judges it.

## Repository layout

```text
skills/founder-po/SKILL.md            always-loaded body: stance, 12 principles, modes, stage table
skills/founder-po/references/         playbooks loaded on demand, one section at a time
  conflicts.md                        31 condition-based rulings where sources disagree
  operating-loop.md                   the morning run step by step
  roles.md                            generator, judge, critic, and market researcher roles run in separate contexts
  memory.md                           caps, cleanup, and contamination rules for .po/
  sources.md                          the 99 source talks
skills/founder-po/templates/          .po/ files and the task spec format
skills/founder-po/scripts/po_lint.py  size and freshness check
tests/                                lint tests and labeled idea pairs for checking the judge
```

## Credits

Knowledge comes from 99 public talks by Toss and Daangn. Memory and handoff design borrows ideas from pm-brain, Symphony, metaswarm, codeden, paperclip, and pm-skills. See [ATTRIBUTIONS.md](ATTRIBUTIONS.md). This project is not affiliated with Toss or Daangn.

## License

MIT
