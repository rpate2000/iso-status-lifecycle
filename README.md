# After the Final Signal

**Decision:** hold synthetic status histories that move again after a terminal message. SQLite flagged **162,539 of 1,500,000 histories (10.84%)** as reopened after a terminal state. This is an intentionally seeded quality scenario, not an industry benchmark.

[Open the interactive demo](https://rydham-ops-dec18.vercel.app/iso-status-lifecycle/)

![Baseline output: 1.5 million histories and 162,539 reopened](preview.svg)

## Reproduce

```sh
python audit.py
node test-demo.cjs
python -m http.server --directory docs 8000
```

Open http://localhost:8000. Python uses the standard-library SQLite driver. The build regenerates 6,000,000 events in memory, checks payment-to-event join completeness and sequence cardinality, independently checks reopened counts via overlap arithmetic, and exports 5,876 aggregated groups. The browser loads groups, not raw events.

## Data and method

- **Payment grain**: 1,500,000 distinct synthetic IDs with corridor, week and amount in generic currency units.
- **Event grain**: 6,000,000 distinct payment/sequence checkpoints (four per payment). Seed is deterministic integer arithmetic: terminal anomalies keyed on divisibility by 19 and 17, overlapping at 323; final rejection by 23. Modular timing and amount variation supply independent drill-down dimensions.
- **Rule**: any subsequent message after RJCT or ACSC opens a review exception. Production rules vary by scheme and message level, and can permit duplicates/revisions; this simplified illustrative control is not an ISO compliance validator. No real payment or employer data.
- **Elapsed time**: max elapsed checkpoint minus first checkpoint, bucketed in 15-minute intervals. The generated minutes are strictly increasing within each history.

| Skill | Evidence |
|---|---|
| SQLite window functions, joins and aggregation | [audit.sql](audit.sql): LAG over sequence, decision reduction, primary-key join |
| Query-plan reading | [plan.txt](plan.txt): event scan and temporary sort, indexed payment lookup; no unsupported speed claim |
| Controls and reconciliation | [audit.py](audit.py): full-corpus count, join and exception audit |
| Dashboard and export | [docs/index.html](docs/index.html), [test-demo.cjs](test-demo.cjs): six independent scope filters, empty and reset states, count reconciliation |

Look: acid-paper surface, black-olive type, terracotta feedback, chronological interval strip rather than charts with repeated KPI cards. Demo tests use Node with minimal DOM doubles; production browser QA is separate.

## Dashboard redesign

A sequence dossier leads with scope and audited counts. The event replay lets you compare an illustrative clean sequence with a post-terminal status, with an opt-out via reduced motion. GSAP 3.14.2 powers the user-triggered stagger.

[Open the redesigned dashboard](https://rydham-ops-dec18.vercel.app/iso-status-lifecycle/) · [Design notes](docs/design-notes.md)
