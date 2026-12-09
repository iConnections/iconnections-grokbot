# day-planner

Plan one day at an iConnections event by asking Violet. Follow the using-violet rules for every call.

## Inputs

- **Event and date.**
- **Preferences (optional):** start and end times, lunch time, sessions they care about, travel from the hotel, buffers.
- **Extra commitments (optional):** from the user's calendar or notes.

## Method

1. Ask Violet for the user's confirmed meetings on that date at the event: time, counterpart, location or table.
2. Ask Violet for the agenda for that date and pick sessions that match the user's funds or mandates (or the sessions they named).
3. Ask Violet for the event venue and hotel details.
4. Build the schedule: meetings fixed; sessions where they fit; a lunch block (12:00–13:00 unless told otherwise); 15 minutes between meetings in different rooms; travel time from the hotel for the first item.
5. Flag overlaps, back-to-back meetings across venues, and pending requests that would land in a gap.

## Output

- **Schedule:** table — time, what, where, who, notes (one line of prep per meeting).
- **Conflicts:** overlaps and tight transfers, with a suggested fix.
- **Open slots:** free time worth filling, and pending requests that fit them.
- **Pending actions:** only if Violet returned one.
