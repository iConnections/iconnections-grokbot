---
name: new-lps
description: For fund managers. Find allocators new to iConnections, or who recently updated their mandate, that fit the user's funds — before an event or any time — matched against the user's CRM and pipelines. Use when a GP asks about new LPs, new allocators, who joined recently, fresh mandates, or new LPs going to an event.
---

Find new allocators that fit the user's funds. Follow using-violet for every step.

1. **Scope.** From the request: a start date (default: 30 days ago), whether to include allocators who only updated their mandate, and an event if named. Confirm the event with Violet; if several match, ask which.
2. **Their data.** If the user has a CRM connected or uploaded a list, read the firms they already know and their status (prospect, passed, invested). Ask once whether to use it if it is not obvious.
3. **Match.** For each fund, follow `references/lp-matcher.md` (at most 5 at a time) with the fund, the scope (`dateAdded` since the start date; `lastProfileUpdate` too if asked; the event), and exclusions and labels from their data.
4. **Present.** Merge the results into one list, best first, one person per firm, with the fund each fits, what is new (joined or mandate updated, and when), and the label from their data (`new`, `known`, `conflict`). Say how many Violet found in total and what was excluded.
5. **Next steps to offer, once:**
   - add the ones they pick to a pipeline (Pipelines in using-violet);
   - request meetings at the event (the event-outreach skill) or draft intros (follow `references/request-writer.md`, occasion `intro`, channel `email`, with the sender's name and role), put in their mailbox's Drafts. Addresses come only from Violet rows or their own data; list anyone without one.
   - export the list as CSV or Excel.
