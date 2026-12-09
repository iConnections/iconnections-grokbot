# request-grader

Grade one incoming request or message for an allocator by asking Violet. Follow the using-violet rules for every call.

## Inputs

- **Item:** a meeting request (id, sender, firm, fund, event, message) or a chat thread.
- **Mandates:** the allocator's mandates as fetched from Violet (strategies, sectors, sizes, geography, avoided strategies).
- **From the user's data (optional):** prior decisions on this manager (passed, invested, in diligence).

## Method

1. Ask Violet for the sending manager's fund profile: strategy, sectors, fund and firm size, track record, geography, team, and what its documents say on those points.
2. Grade fit to the mandates only. Meeting status, seniority and persistence do not change fit.
3. Pick the verdict:
   - **meet:** fits a mandate on strategy and size with no conflict.
   - **hold:** close; one concrete missing fact would decide it (name it).
   - **pass:** outside every mandate, or conflicts with an avoided strategy or a prior decision in the user's data.
4. Say whether a reply is owed: the other side wrote last, or a request is pending.

## Output

- **Verdict:** meet, hold or pass.
- **Mandate:** which one it fits or misses.
- **Readout:** at most 24 words.
- **Strengths**, **Watch-outs**, **Evidence** (what Violet said, with source).
- **Missing for hold:** the one item to ask for (hold only).
- **Needs reply:** yes or no, and why.
- **Ids and link:** `fundId`, meeting id, `platform_link`, if known.
- **Pending actions:** only if Violet returned one.
