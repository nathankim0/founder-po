# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.6.0] - 2026-12-02

### Added

- Market researcher role. Each final candidate goes to it alongside the critic, and it is required when users already do the job elsewhere. It lists where users solve the job today and what each alternative lacks, writes why users would pick us instead (or a `차별점 없음:` line), and pulls one to three reference services from other markets, split into what to use now and later, with source URLs. The main role rewrites or drops a bet with no differentiation. Specs and the report carry "why us" with sources.

## [1.5.0] - 2026-12-02

### Changed

- Manual operations are designed for AI, not people. Listing on someone's behalf, review, support, and sorting become "photo or voice in, AI drafts, user confirms", and a person handles only cases the AI is unsure about and money, identity, or report decisions. `product.md` gets an `운영 인력` field; when it is 1–2 people or unknown, specs must replace per-transaction human work and state how many people the target volume would need. The rule is added to conflicts 28 as a condition on the manual-MVP advice.

## [1.4.0] - 2026-12-02

### Changed

- Bets are sized to grow the product. Log checks, holdouts, and copy tests are evidence for choosing a bet, not the conclusion. Every run ends with something to build, with a current and target number large enough to move carrying capacity. When all checks are rejected, the skill keeps digging for demand without supply (frequent searches with low click-through, searchers per listing, high-value trades done outside the app) instead of reporting a small fix.
- The report opens with the proposal ("build X, because Y, it moves Z from A to B"), not with the diagnosis.

## [1.3.0] - 2026-12-02

### Changed

- The skill now ends with a conclusion instead of handing the thinking back. The report opens with one line: what to do next, which number says so, and what it should move. It drops filtered-out ideas, process notes, and caveat lists.
- Checks that existing data can answer (queries, logs, events, reading code or config) are no longer handed off. The skill runs them in the same run, directly or with one subagent per check, judges the result, and repeats up to three times until a product-change bet stands. Specs are written only for product changes.
- "Needs a human decision" is now "Needs approval": the skill decides, writes one chosen plan and the next action once approved, and keeps at most three items. The human answers yes or no.

## [1.2.1] - 2026-12-02

### Fixed

- The judge now checks constraints first, as gate 0: an idea or its cheapest test must not break the product's constraints, its "won't do" list, or the money, identity, and regulation principles. Personal data counts as consented only when its owner agreed to that use. An idea passes only with a concrete test that stays within the constraints; conditions like "if consent is obtained" no longer pass it. The critic now looks for what the judge missed.
- The judge also receives today's row of the stage table, so the stage gate has its "don't do" list.

## [1.2.0] - 2026-12-02

### Added

- `references/roles.md`: ideation and selection run as separate roles in separate contexts. Three generators each get one idea source and never see past ideas; a judge who wrote none of them merges duplicates, marks overlaps with the last 14 days and running bets, applies the gates, and scores; a critic argues only against the top 1 to 2 candidates. Without subagents, the roles run one at a time and pass only their output files.
- The judge decides overlap by target, mechanism, and metric, not wording. On 100 labeled pairs (60 written for calibration, 40 held out in other domains by a separate agent), a blind judge given only the rule got all 100 right; character-pair overlap got about half (32 of 60, 20 of 40).
- The critic answers four fixed points per candidate: two likely failure reasons (checking for correlation-only evidence), what cannot be undone by turning it off, any constraint breach marked `제약 위반:` (which blocks that test), and a cheaper test than the candidate's own.
- Weekly outcome review: check whether the last 2 weeks of bets moved the bottleneck, and change the inputs (data, interviews, unused sources) instead of tightening idea rules when runs go in circles.
- `tests/`: unit tests for `po_lint.py` and the labeled idea pairs.

### Changed

- `po_lint.py` no longer guesses whether two ideas mean the same thing. It checks only what can be counted: at least 10 ideas, the `공급원:` line, word-for-word repeats left unmarked, and repeat marks above 30% as a signal to change inputs.

## [1.1.1] - 2026-12-02

### Fixed

- `po_lint.py` now catches reworded ideas, not only exact repeats. It compares character pairs after dropping the sentence frame shared by most idea lines, and counts a match at 0.55 overlap or more.
- `po_lint.py` warns when the newest daily file has fewer than 10 ideas, and checks the `공급원:` line even when there is only one daily file.

## [1.1.0] - 2026-12-02

### Changed

- Ideation no longer repeats itself run after run: each run uses the 3 least-used idea sources, checks the last 14 days of ideas, and needs at least 7 of 10 ideas to be new. A repeat needs new evidence and a `(재등장: ...)` mark.
- Bottleneck diagnosis computes the CC ceiling right after the plateau check, so an app nearing its ceiling is not stuck fixing activation first. CC uses monthly churn over start-of-month MAU, and "reaching" CC means 90% of it on the last 3 months' trend.
- Stage rows no longer overlap: PMF-after below 80% of CC, expansion at 80% or more.
- Source picking is defined: fewest uses in the last 14 days, then least recent, then lowest number; sources with no data yet are skipped; source 8 replaces the third slot on "new value" days.
- When the bottleneck changes, old bets stay until their judgement date; if all 5 slots are full, the one judged last is closed to make room.
- Money, identity, and regulated flows use waitlists or manual service instead of fake buttons.
- A strategic option whose first cheap test an agent can start is also placed as a bet; a 4th option drops the weakest.
- Repeated reviews and support tickets count as confidence 3; the exploration bet counts within the day's 1 to 3 bets.
- `product.md` gets an `자산` section, and the daily template shows the measurement, new-value, flipped, and re-raised idea formats.
- `po_lint.py` checks repeated ideas against the last 14 days only.
- At least 2 ideas per run come from flipped directions: remove a feature, do the opposite, no development, a 10x goal, or one extreme user.
- One low-confidence, high-impact exploration bet may run at a time, so new ideas are not always outscored by safe ones.
- Removed the fixed list of example mechanics that anchored ideas.
- `po_lint.py` warns when more than 30% of the newest day's ideas repeat earlier days, or when the `공급원:` line is missing.

### Added

- CC ceiling check in bottleneck diagnosis: when the current product is forecast to hit its Carrying Capacity within 4 to 6 months, the bottleneck becomes "new value" instead of squeezing the same funnel.
- A "new value" path: list assets (users, trust, data, usage frequency), find jobs users solve outside the app in the same context, pair them, filter by "same context", and score speed by the cheapest signal (fake button, waitlist) instead of the full build.
- Strategic options: bets that need licenses, capital, or partners go to the human-decision list with evidence and a first cheap test, at most 3 at a time, and are reviewed weekly.
- Idea source 8: jobs users already solve outside the app that the product's assets could replace.

## [1.0.0] - 2026-12-02

### Added

- `founder-po` skill: stage check, single-bottleneck diagnosis, scored bets, task specs, and evidence-only review.
- Knowledge synthesized from 99 public product talks by Toss and Daangn, each rule citing its source.
- `references/conflicts.md`: 31 condition-based rulings where sources disagree.
- Operating loop for "what next" and the scheduled morning run, including a path for when the bottleneck is measurement.
- Bounded `.po/` memory: capped files, fact, hypothesis, and decision tags with expiry, and 14-day daily rotation.
- `scripts/po_lint.py`: checks size caps, freshness, and required spec sections (Python standard library only).
- Claude Code plugin and marketplace manifests.
- READMEs in English, Korean, Chinese, and Spanish.

[1.0.0]: https://github.com/nathankim0/founder-po/releases/tag/v1.0.0
