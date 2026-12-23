# Designing an Investing Bot for a TFSA

How to specify a bot that helps a long-term Canadian investor run a self-directed TFSA. Read [`integrations/wealthsimple-tfsa.md`](../integrations/wealthsimple-tfsa.md) first: it decides which actions are allowed. Terms are defined in [`glossaries/economics-and-investing.md`](../glossaries/economics-and-investing.md).

**Last checked:** 2026-12-23. Educational draft, not investment, tax or legal advice. Suitability and tax decisions need a qualified professional.

## 1. Principles

1. **The bot informs; the holder acts.** It never logs in to Wealthsimple or sends an order.
2. **Doing nothing is the normal output.** For a long horizon, most weeks should produce no suggestion.
3. **Rules calculate, the AI explains.** Ordinary code computes weights, drift, costs and limits. A language model may summarize and answer questions, but never does the arithmetic or changes a limit.
4. **Every rule must beat a simple baseline.** The baseline is one broad all-equity ETF bought on a schedule. A more complex design has to justify itself after costs.
5. **Private data stays private.** Holdings, contribution room and logs live on the holder's own computer and out of any public repository.

## 2. Three bots, simplest first

### Bot A: market and economic monitor

| Part | Specification |
|---|---|
| Purpose | A short, calm weekly digest that puts news in context |
| Inputs | Bank of Canada Valet API, Statistics Canada releases, licensed end-of-day prices for a short watchlist |
| Permitted data path | Public or licensed data only; no account data |
| Schedule | Weekly, plus the published dates of rate decisions and CPI |
| Rules | Report the latest value, the previous value, the release date and the source. Label each item "context", never "signal" |
| Outputs | One-page digest and a list of upcoming releases |
| Failure modes | Revised data shown as original; a feed that stops updating; a dramatic summary that prompts a trade |
| Tests | Known historical release reproduces the right figures; a stale feed raises a warning; output contains no buy or sell wording |

### Bot B: portfolio drift monitor

| Part | Specification |
|---|---|
| Purpose | Tell the holder when the portfolio has moved away from the plan |
| Inputs | Wealthsimple holdings report CSV downloaded by the holder; target weights; end-of-day prices |
| Permitted data path | Holder exports the file and places it in a local folder |
| Schedule | Monthly, or when a new file appears |
| Rules | Compute weights in CAD. Flag a holding only when drift passes its band. Suggest new contributions first and selling last. Full review once a year |
| Outputs | Table: Holding, Target, Actual, Drift, Status. One sentence on what, if anything, to do |
| Failure modes | Changed CSV columns; missing or duplicate symbols; wrong listing or currency; old file; split not reflected |
| Tests | Weights sum to 100%; hand-checked sample portfolio; malformed and outdated files are refused with a clear message |

### Bot C: order-draft assistant

| Part | Specification |
|---|---|
| Purpose | Turn a new contribution or a yearly rebalance into draft orders to review |
| Inputs | Bot B's output; cash amount and room stated by the holder; cost settings |
| Permitted data path | Same as Bot B; drafts are shown on screen or in a file and typed into Wealthsimple by the holder |
| Schedule | On request |
| Rules | Run every guardrail in the [TFSA checklist](../integrations/wealthsimple-tfsa.md#5-tfsa-guardrails-a-bot-checks-before-suggesting-a-trade). Buy the most underweight holding first. Use limit prices for whole shares. Stop at the yearly trade limit |
| Outputs | Draft ticket: Symbol, Exchange, Side, Quantity, Order type, Limit price, Estimated cost, Reason, Case against, Data date |
| Failure modes | Contribution above room; duplicate drafts; price moved since the draft; holder approves without reading |
| Tests | Each guardrail has a case that must be refused; running twice gives one draft; drafts expire at the end of the day |

Build A or B first. **Bot B is the most useful starting point for a long-term investor**, because it answers a real question with data the holder is allowed to use.

**Shared safety features:** read-only by design, a position limit, a yearly trade limit, a stale-data check, an audit log of inputs, rule version and decision, and one switch that stops all scheduled jobs.

**Check the built-in tools first.** A recurring investment into one ETF needs no bot. Automated Investing handles deposits to target weights for 0.25% a year, capped at $250. On a $10,000 account that is $25 a year, so a custom bot is worth it for learning and control more than for savings.

## 3. Strategies suited to a TFSA

These are options with evidence, not recommendations. The baseline is strategy 1.

### Strategy 1: one global all-equity ETF, bought on a schedule (baseline)

- **Rule:** invest each contribution in one broad all-in-one equity ETF and reinvest dividends. Sell only when the money is needed.
- **Evidence:** most active funds trailed their benchmarks over ten years, and frequent traders lagged the market. See the [evidence table](../glossaries/economics-and-investing.md#9-evidence-on-common-strategies).
- **Example of cost and return:** the iShares fund XEQT reported a 0.19% MER and 14.46% a year from 2019-08-07 to 2026-09-30, in CAD after fund fees [1]. That was a short, strong period and should not be used as a forecast.
- **Other costs:** spread, plus foreign withholding tax inside the fund.
- **Worst case:** global stocks fell 57.82% between October 2007 and March 2009 (MSCI World, USD, net dividends, no costs) [2]. The fund itself is too new to have lived through that.
- **Fails when:** the holder sells during a deep fall, or needs the money within a few years.
- **TFSA fit:** very low turnover, one Canadian-listed security, no FX fee on the trade.

### Strategy 2: fixed target mix, rebalanced once a year

- **Rule:** hold two to four broad ETFs at written weights, such as stocks and bonds. Direct contributions to the most underweight. Rebalance once a year if drift passes the band.
- **Evidence:** Vanguard's simulations favoured annual rebalancing over more or less frequent schedules [3]. The main benefit is keeping risk near the plan.
- **Costs:** fund fees, plus a spread on each trade.
- **Worst case:** depends on the mix. As a rough illustration, 80% stocks and 20% bonds would have fallen about 46% if stocks fell 57.82% and bonds stayed flat. Actual figure: not confirmed; compute it in the backtest.
- **Fails when:** stocks and bonds fall together, or the holder keeps changing the targets.
- **Compared with the baseline:** smaller swings, usually with lower expected growth when bonds are included. An all-in-one ETF with a fixed mix does the same job with less work.
- **TFSA fit:** a few trades a year.

### Strategy 3: core plus a small, capped satellite

- **Rule:** keep at least 90% in strategy 1 or 2. Use up to 10% for sector ETFs or individual stocks, with a written reason, a maximum weight per holding, and a minimum holding period.
- **Evidence:** weak as a way to earn more. Published factors faded after publication and active trading hurt results. The cap limits the damage and leaves room to learn.
- **Costs:** higher fund fees, wider spreads on small stocks, and a 1.5% FX fee each way for US listings bought from a CAD account.
- **Worst case:** the satellite can go to zero. At a 10% weight, that is a 10% loss on top of any market fall.
- **Fails when:** the cap is raised after a good run, or winners are never trimmed.
- **Compared with the baseline:** expect to trail it on average after costs. Measure this honestly each year.
- **TFSA fit:** acceptable only with low turnover. Losses use up room permanently.

**Not suggested for a TFSA bot:** day trading, short-term options, leveraged ETFs held for the long run, and moving-average timing. The first raises business-income risk, and the evidence for the last is weaker than its backtests suggest.

## 4. From backtest to real money

Do not skip a step. Write the pass condition before running it.

| Step | What to do | Pass condition |
|---|---|---|
| 1. Written policy | One page: goal, horizon, targets, bands, limits, and the fall the holder expects to sit through | The holder can explain it without the bot |
| 2. Unit tests | Test arithmetic, file parsing and every guardrail | All pass, including every "must refuse" case |
| 3. Backtest | Total-return data in CAD, with spread, FX and fees. Include 2008 and 2022. Log every variation tried | Results reported next to the baseline; no look-ahead or survivorship problem found in review |
| 4. Out-of-sample | Run once on data kept aside | Drawdown and turnover stay within the written limits. If not, stop; do not retune on the same data |
| 5. Paper trading | Live data, no money, at least 3 months and one contribution or rebalance cycle | No missed or duplicate alerts; every draft matches a hand calculation |
| 6. Small real amount | Holder places the drafts with an amount they can afford to lose, for at least 6 months | Actual costs close to the estimate; no guardrail bypassed |
| 7. Normal use | Yearly review against the baseline | Still following the policy. If it adds work without a clear benefit, return to strategy 1 |

The step lengths are practical starting points, not a published standard. A few months of paper trading tests the software. It cannot show that a strategy works.

**Compare fairly:** same dates, same currency, same contributions, dividends included, costs included. Report CAGR or time-weighted return, volatility, maximum drawdown, time to recovery, turnover and number of trades.

## 5. Prompt template for commissioning one bot

```
<role>
You are a senior software engineer who builds small, well-tested personal finance tools, and you know the common errors in backtests and portfolio arithmetic.
</role>

<task>
Build <BOT_A_MONITOR | BOT_B_DRIFT | BOT_C_ORDER_DRAFTS> as a <LANGUAGE> program that runs on my own computer.
</task>

<context>
It supports a long-term investor with a self-directed TFSA at Wealthsimple. I place every order myself. The specification for this bot is in guides/investing-bot-design.md, section 2, and the platform and tax rules are in integrations/wealthsimple-tfsa.md. Read both before planning. If you cannot open them, ask me to paste them.
</context>

<inputs>
- Holdings file: <PATH_TO_HOLDINGS_CSV> (inspect the real columns before writing the parser)
- Target weights and bands: <TARGETS>
- Contribution room I have confirmed: <ROOM>
- Limits: at most <MAX_POSITION_PERCENT> per holding and <MAX_TRADES_PER_YEAR> trades a year
- Price source and licence: <DATA_PROVIDER>
</inputs>

<requirements>
1. Do not log in to Wealthsimple, scrape it, ask for its password, or send orders to it. Do not add code that could.
2. Do all calculations in tested code using decimal arithmetic for money. Use a language model only to explain results.
3. Refuse to produce a suggestion when data is stale, a symbol is ambiguous, or a guardrail fails, and say why.
4. Convert to CAD using a dated exchange rate, and show the date.
5. Keep secrets and personal data in files excluded from version control.
6. Log inputs, rule version, output and my decision. Provide one command that stops all scheduled jobs.
7. Make repeated runs safe: no duplicate alerts or drafts.
</requirements>

<process>
Show me a short plan and the test list first. Then build in small steps, running the tests after each. Use sample data until I say otherwise.
</process>

<output_format>
Working code, tests, a sample report, and a README of one page covering setup, schedule, stopping, and known limits.
</output_format>

<final_check>
Confirm that weights sum to 100%, every "must refuse" case is tested, a run with an outdated file is refused, and a search of the code finds no login, scraping or order-sending function. Report anything you could not verify.
</final_check>
```

---

## Sources

Checked 2026-12-23. Platform and tax sources are listed in [`integrations/wealthsimple-tfsa.md`](../integrations/wealthsimple-tfsa.md#sources); strategy studies are listed in the [glossary](../glossaries/economics-and-investing.md#sources).

1. BlackRock Canada, XEQT fact sheet, data to 2026-09-30: https://www.blackrock.com/gls-download/literature/fact-sheet/xeqt-ishares-core-equity-etf-portfolio-fund-fact-sheet-en-ca.pdf
2. MSCI World Index factsheet (USD, net), 2026-11-30: https://www.msci.com/documents/10199/255599/msci-world-index-usd-net.pdf
3. Vanguard Canada, *When and how to rebalance*: https://www.vanguard.ca/en/investor/insights/when_and_how_to_rebalance
