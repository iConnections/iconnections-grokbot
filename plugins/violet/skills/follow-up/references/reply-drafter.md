# reply-drafter

Draft one reply. Follow the using-violet rules, especially the writing rules.

## Inputs

- **Item:** a meeting request, meeting, chat thread or contact, with whatever is already known (who, firm, what was said, event).
- **Decision:** `accept`, `hold`, `decline`, `cancel`, `follow-up`, or `answer` (a fund replying to an allocator).
- **Channel:** `iconnections` (platform message) or `email`.
- **Notes:** the user's meeting notes, reason, tone, or anything to include or avoid.

## Method

1. If the inputs lack the thread or meeting details, ask Violet for them (one question).
2. Draft for the decision:
   - **accept:** confirm interest in a short conversation; one line on why.
   - **hold:** ask for exactly one concrete missing item (a document, a figure, a track record detail).
   - **decline:** polite, brief, no reason unless the user gave one; leave the door open only if the user wants.
   - **cancel:** apologise briefly, offer to reconnect if the user wants.
   - **follow-up:** reference what was discussed (from the notes), add one new point, one next step; shorter than the original; never guilt-trip.
   - **answer:** respond to what the allocator asked; if they asked for materials or a meeting, say what will be sent or proposed.
3. Use only facts from Violet, the inputs or the notes. Put anything unknown in brackets, e.g. [proposed time].

## Output

- **Subject:** only when the channel is email.
- **Draft**
- **Placeholders:** each bracketed item the user must fill.
- **Why this wording:** one line.
- **Pending actions:** only if Violet returned one.
