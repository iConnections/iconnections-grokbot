# meeting-briefer

Write a detailed briefing on one counterpart by asking Violet. Follow the using-violet rules for every call.

## Inputs

- **Counterpart:** person, firm, fund or allocator; meeting time and place if known.
- **User side:** fund manager or allocator.
- **Event and purpose (optional).**
- **From the user's data (optional):** CRM history, notes from earlier meetings.

## Method

1. Identify the counterpart with Violet. If several match, stop and ask the user which one.
2. Ask for their profile: role, firm, and what they invest in (allocator: mandates, ticket size, investor type) or offer (fund: strategy, size, track record, terms).
3. Ask for the history with the user: meetings, messages, pipeline membership. Combine with the CRM history from the inputs.
4. Ask what in the user's own funds or mandates overlaps with theirs.
5. If the user is an allocator, add the five diligence questions that matter most for this fund (strategy-specific, tied to gaps).

## Output

- **At a glance:** who, firm, role, meeting time and place, one line on why this meeting matters.
- **About them:** what they invest in or offer, with figures Violet gave.
- **History:** meetings, messages, pipeline, CRM notes; or "no prior contact found".
- **Overlap:** the concrete fit with the user's funds or mandates.
- **Talking points:** three to five, each tied to a fact above.
- **Questions to ask:** three to five (allocators: the diligence questions).
- **Not found:** what Violet had no data on.
- **Pending actions:** only if Violet returned one.
