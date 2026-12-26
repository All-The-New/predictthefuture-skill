# Predict The Future agent skill

A free skill that teaches an AI agent to read prediction markets live and explain the odds in plain words, the way [Predict The Future](https://predictthefuture.org) does.

Ask your agent things like "What are the odds of a Fed rate cut in March?" or "How have the chances for the 2028 election changed this week?" It finds the market on Polymarket, fetches it live, explains the chance by question type, says how far to trust it (Market size, thin-market and far-off warnings), notes what moved, and credits and links Polymarket with the time it fetched.

- **Read-only.** It never helps place bets or trades and never gives betting advice.
- **Nothing stored.** Your agent contacts Polymarket directly at the moment you ask. Nothing passes through or is kept by Predict The Future.
- **Two addresses only:** `gamma-api.polymarket.com` and `data-api.polymarket.com`, over HTTPS, no redirects, no cookies.
- **No death, violence or disease-count markets.** It does not give odds on whether people die, are hurt or get sick, including counts of disease cases and outbreaks.

## Example

> **What are the odds of a Fed rate cut in March?**
>
> Polymarket's traders put **a 28% chance** on a cut at the March meeting (Yes/No). It moved up 6 points in the past week.
> Market size: Large, so it is easy to trade at that price. That says how easy it is to trade, not that the crowd is right.
> These are the crowd's chances, not advice. Odds from Polymarket, read live at <time> UTC: <link to the market>

An illustration of the answer's shape, not live odds. The numbers are made up. Your agent fetches real ones each time you ask, and nothing is stored.

## Install in Claude Code

```
/plugin marketplace add All-The-New/predictthefuture-skill
/plugin install predictthefuture@predictthefuture
```

Then ask a question about a future event. Python 3 is used if present; otherwise the skill falls back to `curl`.

## Install in claude.ai

1. Download `predictthefuture-skill.zip` from the [latest release](https://github.com/All-The-New/predictthefuture-skill/releases/latest).
2. In claude.ai, open **Settings > Capabilities** and check that code execution is turned on.
3. In the same place, open **Allowed websites**, and under **Add a website** add `gamma-api.polymarket.com` and `data-api.polymarket.com` (keep "Standard download sites only" or allow all sites). On a Team or Enterprise plan, an owner sets this in **Organization settings > Capabilities**.
4. Open **Plugins** (in the sidebar or in Settings), then **Add > Upload plugin**, and pick the zip. (Older layouts: **Customize > Skills > + > Upload a skill**.)

Without network access the skill says live odds are unavailable and links Polymarket; it never guesses a number.

## Install in ChatGPT

Tested on ChatGPT Plus on 2026-12-25.

1. Download `predictthefuture-skill.zip` from the [latest release](https://github.com/All-The-New/predictthefuture-skill/releases/latest).
2. In ChatGPT, open **Plugins**, then **Skills**, **Add**, **Upload from your computer**, and pick the zip.
3. Set thinking to **High** before you ask. It worked at High. At **Instant**, ChatGPT did not use the skill.

Not tested: Free, Go, Pro, Business, Enterprise and Edu; the phone and desktop apps; the thinking levels between Instant and High.

## Install in Codex

```
codex plugin marketplace add All-The-New/predictthefuture-skill
codex plugin add predictthefuture@predictthefuture
```

Codex keeps internet access off by default, so the skill says live odds are unavailable until you allow it. Approve the request if Codex asks, or turn network access on in `config.toml` (see [OpenAI's page on approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security)):

```toml
[sandbox_workspace_write]
network_access = true
```

That opens the internet to every command Codex runs in that mode, not only the skill's two addresses.

Tested with Codex CLI 0.172.0 on 2026-12-25. Not tested: the Codex desktop app.

## Privacy

- The skill sends only short topic keywords (for example `fed rate cut`) or a market's address to Polymarket's public data feeds, `gamma-api.polymarket.com` and `data-api.polymarket.com`. It never sends your messages, your name or anything else from the chat.
- Your agent contacts Polymarket directly, so Polymarket sees that request, including your network address. Predict The Future and All The New receive nothing.
- It stores nothing, sets no cookies, needs no account or key, and reads no files on your computer.

## What's inside

| Path | What it is |
|---|---|
| `skills/read-prediction-markets/SKILL.md` | The skill: rules and how to answer |
| `skills/read-prediction-markets/references/` | How to explain each question type; Polymarket API notes |
| `skills/read-prediction-markets/scripts/pm.py` | Standard-library Python: search, read, history |
| `.claude-plugin/` | Claude Code plugin and marketplace files |
| `evals/` | Trigger and behavior tests |
| `docs/adding-a-venue.md` | How other prediction markets and a compare skill will be added |

The skill follows the open [Agent Skills](https://agentskills.io) format, so other agents that read it can use it too.

## Report a problem

Found a wrong answer, a broken install or a market the skill misread? [Open an issue](https://github.com/All-The-New/predictthefuture-skill/issues). Please leave out anything personal.

## Data and terms

Odds come from Polymarket's public API and belong to Polymarket. Other venues (Kalshi, Manifold, Metaculus, PredictIt) are named and linked only; this skill never calls their APIs. Odds are the crowd's chances, not advice.

## Development

```
python3 -m unittest discover -s tests
python3 scripts/check.py
bash scripts/build-zip.sh
```

The `evals/` folder holds the trigger and behavior tests, run with Claude Code's own [plugin test tool](https://code.claude.com/docs/en/plugin-evals.md) with its no-plugin comparison turned off: questions that should and shouldn't use the skill, plus checks that it never guesses a number offline and declines death, violence and disease-count markets. They run on your own Claude account, so they are not part of CI. Before adding another prediction market, read [docs/adding-a-venue.md](docs/adding-a-venue.md).

Made by All The New ([@allthenew](https://predictthefuture.org)). MIT license.
