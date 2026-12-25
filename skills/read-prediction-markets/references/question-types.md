# Explaining each Question type

A **Question** is one thing the user wants to know. Its **Question type** is the shape of its answers and decides how to explain it. The script names it in `question_type`. These are Predict The Future's words (predictthefuture.org); use them, and avoid the words in "Avoid".

Everywhere: a price reads as a chance ("a 62% chance"), not money, not a vote share and not a prediction by you. Round to whole numbers. Never add up, average or blend separate Questions into one number.

## Yes/No (`yes-no`)
One market; its Yes price is the chance.
- Say: "Polymarket's traders put a 62% chance on <the event>."
- The No side is just 100 minus Yes; do not list it separately.
- Avoid: "binary", "62 cents".

## Field (`field`)
Many outcomes, each its own market.
- `exclusive: true`: only one can win (who wins an election, which team wins the title). Chances should add up to about 100%. Give the leader and the next two or three: "Jane Doe leads at 41%, then John Roe at 23%."
- `exclusive: false`: several can happen (which countries will do X). Each chance stands alone; never add them up. Say so: "each is a separate yes-or-no question."
- Price targets ("Reaches 50,000", "Drops to 45,000") mean touching that level at any point, not ending there. If such an outcome has a `warning` that it already happened, say first that it already happened; the live chance only covers the time since the newer market opened.
- If the leader is under 20%, say the race is wide open.
- Avoid: "multi-outcome", "winner market".

## Matchup (`matchup`)
Exactly two competing sides, such as a game.
- Say: "The Chiefs are favored at 64% to the Bills' 36%."
- Give the start time if the rules or title show it.
- Avoid: "moneyline", "head-to-head", "versus" odds.

## By when (`by-when`)
By which date one event happens; each date is its own market and chances rise as the date gets later.
- Say: "A 12% chance it happens by March, rising to 34% by July."
- Give two or three dates that tell the story (the nearest, the one that crosses 50% if any, the last).
- Each date includes the earlier ones ("by July" counts a cut in March); never add the dates up.
- Settled earlier dates (in `settled_outcomes`) already passed without it happening if their result is "No".
- Avoid: "deadline market".

## Range (`range`)
A number lands in one of several bands that cover every result ("under 3%", "3 to 3.5%", "over 3.5%").
- Say which band is most likely and how likely, then the spread: "Most likely between $95K and $100K (31%), with about two-thirds of the chance between $90K and $105K."
- Bands are exclusive and should add up to about 100%.
- Avoid: "bracket", "bucket".

## Ladder (`ladder`)
Whether a number ends above each of several levels; chances fall as the level rises.
- Say: "An 80% chance Bitcoin ends the year above $80K, 45% above $100K and 12% above $150K."
- Each level is its own yes-or-no question; they overlap, so never add them.
- The level where the chance crosses 50% is a fair "middle" to mention.
- Avoid: "strike ladder", "threshold market".

## Schedule (`schedule`)
What happens at each of a series of dated meetings, such as Fed decisions. Polymarket lists each meeting as its own event.
- Search for the series ("fed decision march", "fed decision april"), read each meeting, and present them in date order: "March: 70% no change. April: 55% no change, 40% a cut."
- Each meeting is its own Question; never combine them into one "cuts this year" number unless Polymarket has that as its own Question.
- Avoid: "calendar".

## Distribution (`distribution`)
A spread of likely values for a number or date, not a list of outcomes. Polymarket rarely offers this shape; when a Range covers it, explain it as a Range and describe the middle and the spread.
- Avoid: "scalar", "numeric market".

## Linked questions
Separate Questions that bear on one story (a ceasefire and an election in the same country). Show each with its own chance and link; never combine them into one number or imply one causes the other.

## Market size and trust
After the chances, give the **Market size** level (Thin, Small, Medium, Large) and any warnings the script returns, word for word. Market size is how easy it is to trade at the shown price, never proof the market is right. Avoid "liquidity" and "volume" in the answer unless the user asks.

## What moved
A note on the biggest change in points over a day or a week, from price history. Say "up 6 points in 7 days (from 22% to 28%)". Never percent change, never "surged" or "crashed".
