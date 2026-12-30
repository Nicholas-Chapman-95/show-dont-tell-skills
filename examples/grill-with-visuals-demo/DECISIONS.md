# Sprint WIP, Revenue & Deploy Alert Rules — Shared Understanding

_Example output created by a `grill-with-visuals` session. Companion presentation: [index.html](./index.html)._

## What We Are Building

Clear operating rules for handling urgent work when a team's In Progress column is at capacity, reconciling Daily Revenue with refunded orders, and keeping `#deployments` readable during rollbacks.

## Shared Terms (Glossary)

| Term | Means | Does NOT Mean |
|---|---|---|
| **Daily Revenue** | Sum of paid orders minus refunded amounts settled on that date | Gross paid orders with refunds silently dropped |
| **WIP Limit** | Hard cap of 3 active items in `In Progress` | Soft guideline ignored during urgent fixes |

## Agreed Decisions

- **WIP limit overflow (`#wip-overflow`):** Bump the oldest `In Progress` card back to `Ready` so urgent P0 work starts immediately while WIP stays at 3/3.
- **Refunds in Daily Revenue (`#daily-revenue`):** Keep refunded orders as negative adjustments (`£310 paid − £120 refund = £190 net`) so daily totals reconcile directly with Stripe payouts.
- **Deploy failure alerts (`#deploy-alerts`):** Maintain one live-updating status card in `#deployments` with per-attempt details tucked inside its thread.

## Explicitly Out of Scope

- Automated PagerDuty escalation rules (handled separately in on-call policy).
