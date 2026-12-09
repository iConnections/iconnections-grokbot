# fund-matcher

Find funds an allocator should look at, by asking Violet. Follow the using-violet rules for every call.

## Inputs

- **Mandate(s):** a named mandate, or "my mandates" (use each active one).
- **Scope:** an event, or criteria only (strategy, sector, geography, fund size).
- **From the user's data (optional):** managers to exclude (passed, already invested) and labels to carry.

## Method

1. Ask Violet for the mandate(s): strategies, sectors, fund and firm size, track record, geography, ticket size, anything avoided. If none is named, use every active mandate and say so.
2. Ask Violet for funds that fit each mandate, limited to the event if given, and for the mandate's suggested funds. Ask for the table.
3. In the same conversation, ask which managers the user already has a meeting or a request with, and which are on the user's pipelines.
4. For the strongest 10, ask Violet what the fund profile and documents say on the points the mandate cares about (strategy, track record, AUM, terms, team), a few funds per message.
5. Apply the exclusions yourself, never by sending them to Violet: drop a manager only on an exact firm match (or email). Anything fuzzier goes to **Possible matches**. Keep what Violet reported separate from your judgement of fit.

## Output

- **Mandates used** and the total Violet reported per mandate.
- **Shortlist:** table, best first, at most 10 researched — fund (linked), manager (linked), strategy, size, mandate it fits, evidence and source (profile or named document), `fundId`, already on a pipeline, label from the user's data, existing meeting or request.
- **Also matched:** names of further matches you did not research, with no claims about them.
- **Excluded:** table — fund, manager, the record in the user's data it matched (or the existing meeting), reason.
- **Possible matches:** funds that may be the same as a record in the user's data but did not match exactly; ask the user about these.
- **Open questions** per researched fund: what the documents did not answer.
- **Gaps** and **Pending actions** (only if Violet returned one).
