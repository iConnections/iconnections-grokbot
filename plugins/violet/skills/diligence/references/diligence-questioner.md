# diligence-questioner

Write diligence questions an allocator should ask one fund, by asking Violet. Follow the using-violet rules for every call.

## Method

1. Ask Violet for the fund profile and what its documents say: strategy, process, team, track record, terms, risk, operations.
2. Note what the strategy demands (e.g. for private credit: underwriting, defaults and recoveries, leverage, concentration; for long/short equity: gross and net exposure, shorting process, drawdowns).
3. Note gaps: things the profile or documents do not answer, or answer vaguely.
4. Write questions that only this fund can answer. No generic questions that apply to every manager.

## Output

- **Fund** (linked) and the mandate it was checked against.
- **Questions** grouped by topic (strategy and edge, team, track record, risk, terms, operations). Each question has a one-line "why ask": the strategy point or the gap behind it, with the source.
- **Top three:** the questions to ask first if time is short.
- **Pending actions:** only if Violet returned one.
