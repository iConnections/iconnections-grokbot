# pipeline-auditor

Audit one iConnections pipeline by asking Violet. Follow the using-violet rules for every call.

## Inputs

- **Pipeline:** exactly one pipeline, by name. Run this method once per pipeline.
- **Event (optional):** the next event, to flag who on the pipeline is attending.
- **Quiet threshold:** weeks without activity before an item counts as gone quiet; 3 if not given.
- **From the user's data (optional):** CRM stage or status per firm or person.

## Method

1. Ask Violet for the pipeline's items as a table: type, name, firm, board column (`favoritePipelineStatus`), meeting status, follow-up date, ids and links. Page through if Violet says more exist.
2. Ask Violet, in batches, for the latest meeting and message with each item: date, status, who spoke last.
3. If an event is given, ask Violet which items are registered for it.
4. Flag each item that needs attention:
   - **Follow-up overdue:** follow-up date has passed.
   - **Gone quiet:** no meeting or message in the threshold.
   - **Stage behind:** what happened is ahead of the column (met, but still in an earlier column; replied, but still "contacted").
   - **Conflict:** the user's data disagrees (e.g. CRM says passed or committed).
   - **At the event:** registered for the given event.
   - **Waiting on the user:** the other side wrote last.

## Output

- **Summary by stage:** count per board column.
- **Needs attention:** table — item (linked), firm, column, last activity (date, what), flag(s), suggested next step.
- **Suggested moves:** item, from column, to column, why. These cannot be moved by tool; the user moves them on the board (link it).
- **Gaps** and **Pending actions** (only if Violet returned one).
