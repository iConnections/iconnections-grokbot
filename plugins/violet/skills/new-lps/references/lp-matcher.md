# lp-matcher

Find allocators a fund should meet, by asking Violet. Follow the using-violet rules for every call.

## Inputs

- **Fund(s):** names, or "the user's funds".
- **Scope:** one of an event; allocators added since a date (`dateAdded`) or with a mandate updated since a date (`lastProfileUpdate`); a city, state or region with dates (roadshow). Possibly combined, e.g. new since November and attending Miami.
- **Lookalikes (optional):** allocators the user already knows; find others with similar mandates.
- **From the user's data (optional):** firms to exclude (e.g. passed) and labels to carry (`known`, `conflict`).

## Method

1. Ask Violet for each fund's strategy, sectors, geography, size and target investor types. If no fund was named, ask for the user's funds and use all of them, saying so.
2. Ask Violet for allocators in scope whose mandates fit those funds. Ask for the table, and name the filters: event, `dateAdded`, `lastProfileUpdate`, country / state / region, strategy, sector, investor type, ticket size. One query per fund when the funds differ.
3. In the same conversation, ask which of them already have a meeting or a pending request with the user, and which are on the user's pipelines.
4. Keep one person per firm: the one whose role and mandate fit best.
5. Apply the exclusions yourself, never by sending them to Violet: drop a firm only on an email match or an exact firm-and-person match. Anything fuzzier goes to **Possible matches**. Also drop firms with an existing meeting or request. Rank the rest by fit to the fund's strategy, size and geography.
6. If the result is empty or truncated, say so and name the narrower filter you would use next. Do not loosen criteria on your own.

## Output

- **Criteria applied:** filters actually used and the total Violet reported.
- **Matches:** table, best first, at most 25 — allocator (linked), firm (linked), type, location, fit reasons (one line), evidence (what in their mandate or profile supports it), new since (`dateAdded` or `lastProfileUpdate`, when in scope), email (only if Violet gave one), `contactId`, `investorPreferenceId` (if Violet gave one), already on a pipeline (which), label from the user's data.
- **Excluded:** table — allocator, firm, the record in the user's data it matched (or the existing meeting), reason.
- **Possible matches:** allocators that may be the same as a record in the user's data but did not match exactly — allocator, firm, the record, why it might match. Ask the user about these.
- **Gaps:** filters Violet could not apply, anything it declined to show.
- **Pending actions:** only if Violet returned one.
