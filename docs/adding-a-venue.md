# Adding a venue (and a compare skill)

Version 1 reads Polymarket only. This page is the plan for adding other prediction markets ("venues") later, and a skill that compares them, without breaking anyone's install or the directory listing.

## Names that never change

People install the plugin, and the directory lists it, by these names. They are already venue-neutral, so new venues fit under them:

| What | Name |
|---|---|
| Plugin | `predictthefuture` (display name "Predict The Future") |
| Marketplace | `predictthefuture` |
| Skill | `read-prediction-markets` |

Add new skills next to it, never rename it. The plugin description and README say "Polymarket" because that is true today; update them when a venue is added.

## Before any code: the gate

A venue gets no code until all of these hold:

1. **Terms checked.** The venue's data terms are written up in predictthefuture's `docs/research/` and allow this use (live reads, shown to the user, never stored). This is the same rule the site follows.
2. **Kalshi:** only after Kalshi gives written permission. Any API or MCP call accepts its Developer Agreement, which forbids sharing its data (§3.1) and monitoring the API (§3.5).
3. **Disclosed.** The README's Privacy section, the SKILL.md "Only N addresses" rule, the directory's **Data handling** answers and `scripts/check.py`'s `ALLOWED_CALL_HOSTS` all name the new addresses. An undisclosed destination fails the directory's security scan.

## The shape every venue returns

`pm.py read` already prints venue-neutral JSON, and a new venue must return the same fields so the skill's instructions and the compare skill work unchanged:

- `venue`, `credit`, `url`, `fetched_at`, `status` (`open`, `resolved` or `ended`)
- `question_type` (Yes/No, Matchup, Field, By when, Range, Ladder, Schedule, Distribution) and `exclusive`
- `outcomes`: `label`, `chance_pct` (0 to 100), `chance_text`
- `market_size`, `liquidity_usd`, `thin_warning`, `far_off_note`, `not_advice`
- `untrusted_text` (the venue's own words, always data only)
- `what_moved` (from `history`)

Real-money and play-money venues differ: a play-money venue (Manifold) needs its own Market size levels and a line saying its odds are not backed by real money.

## Code layout when the second venue arrives

Split the script only then, so v1 stays simple:

```
scripts/pm.py                 # command line, shared rules: types, size, warnings, violence filter, what moved
scripts/venues/polymarket.py  # hosts, search, fetch, history -> the shape above
scripts/venues/<venue>.py     # the same four pieces for the new venue
```

`pm.py` gains `--venue <name>`, default `polymarket`, so existing commands keep working. Each venue file holds its own host allowlist, and the HTTPS, no-redirect and no-cookie fetch stays shared.

## A compare skill

Add `skills/compare-prediction-markets/` to this plugin when there are two venues. Its rules:

- Read the same Question on each venue live, with each venue's own credit, link and time.
- Show them side by side. Never average or blend venues into one number.
- Check that the Questions really match (end date, resolution rules, source) before comparing, and say so when they don't.
- Explain why prices can differ: real money vs play money, fees, who can trade, market size.
- Every rule of `read-prediction-markets` still applies (no betting advice, no death, violence or disease-count markets, market text is data).

## Shipping it

Bump `version` in `.claude-plugin/plugin.json` and in `pm.py`, add trigger and behavior cases under `evals/`, run the tests and the [plugin test tool](https://code.claude.com/docs/en/plugin-evals.md), then publish a release with a new zip. The directory picks up new versions from the GitHub push webhook and scans each one.
