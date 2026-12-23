# Economics and Investing Glossary

A working dictionary for prompts about economics, markets, portfolios and investing software, written for a Canadian self-directed investor. Definitions are in our own words. Terms without a citation are standard textbook usage; dated facts and study results link to the sources at the end.

**How to use it in prompts:** swap everyday words for these terms ("safe" becomes a stated maximum drawdown and time horizon; "beats the market" becomes excess return over a named total-return benchmark, after costs; "watch the economy" becomes named releases with their source and schedule). For what a bot may do with a Wealthsimple TFSA, read [`integrations/wealthsimple-tfsa.md`](../integrations/wealthsimple-tfsa.md). For bot designs, read [`guides/investing-bot-design.md`](../guides/investing-bot-design.md).

**Last checked:** 2026-12-23. Educational reference, not investment advice.

## Contents

1. [Macroeconomics](#1-macroeconomics)
2. [Central banks, rates and currency](#2-central-banks-rates-and-currency)
3. [Indicators: source, schedule and predictive value](#3-indicators-source-schedule-and-predictive-value)
4. [Market structure and orders](#4-market-structure-and-orders)
5. [Investments](#5-investments)
6. [Company analysis and valuation](#6-company-analysis-and-valuation)
7. [Portfolio construction](#7-portfolio-construction)
8. [Return and risk measures](#8-return-and-risk-measures)
9. [Evidence on common strategies](#9-evidence-on-common-strategies)
10. [Investor behaviour](#10-investor-behaviour)
11. [Backtesting and investing bots](#11-backtesting-and-investing-bots)
12. [Terms beginners often misuse](#12-terms-beginners-often-misuse)

---

## 1. Macroeconomics

- **Gross domestic product (GDP)** – Value of final goods and services produced in a country over a period.
- **Real vs nominal** – Real figures remove inflation; nominal figures do not. Long-horizon goals should be stated in real terms.
- **Business cycle** – Recurring but irregular swings between expansion and contraction.
- **Recession** – A broad, sustained fall in activity. "Two negative quarters of GDP" is a rule of thumb, not the full definition.
- **Output gap** – Difference between actual output and what the economy can sustain without added inflation pressure.
- **Inflation** – A general rise in prices, so each dollar buys less.
- **Disinflation** – Inflation slowing while prices still rise.
- **Deflation** – Prices falling across the economy.
- **Stagflation** – High inflation together with weak growth.
- **Consumer Price Index (CPI)** – Price of a fixed basket of household purchases; Canada's headline inflation measure.
- **Core inflation** – Inflation measures that filter out volatile items to show the underlying trend.
- **Base effect** – A year-over-year change distorted by an unusual figure twelve months earlier.
- **Unemployment rate** – Share of the labour force without work and looking for it. People who stopped looking are not counted.
- **Participation rate** – Share of the working-age population working or looking for work.
- **Productivity** – Output per hour worked; the main long-run source of rising living standards.
- **Fiscal policy** – Government spending and taxation, as opposed to central-bank policy.
- **Terms of trade** – Export prices relative to import prices; important for a commodity exporter like Canada.
- **Leading, coincident and lagging indicators** – Series that tend to turn before, with or after the economy.
- **Data revision** – Later correction to a published figure. A backtest must use the figure known on the day.
- **Seasonal adjustment** – Removing regular calendar patterns so months can be compared.

## 2. Central banks, rates and currency

- **Policy interest rate** – The short-term rate a central bank targets. In Canada it is the target for the overnight rate.
- **Bank of Canada (BoC)** – Canada's central bank. It raised its target to 2.75% on 2026-12-09 [1].
- **Federal Reserve (Fed)** – The US central bank, whose decisions affect global asset prices.
- **Federal Open Market Committee (FOMC)** – The Fed body that sets US policy rates.
- **Inflation targeting** – Setting policy to keep inflation near a stated goal.
- **Monetary Policy Report** – The BoC's quarterly forecast and risk review.
- **Basis point (bp)** – One hundredth of a percentage point; 25 bp is 0.25%.
- **Hawkish and dovish** – Leaning toward tighter or looser policy.
- **Quantitative easing and tightening** – Central-bank bond buying, or letting those holdings shrink.
- **Forward guidance** – Statements meant to shape expectations about future rates.
- **Yield curve** – Bond yields plotted by maturity.
- **Inverted yield curve** – Short-term yields above long-term yields.
- **Term premium** – Extra yield for holding a long bond instead of rolling short ones.
- **Credit spread** – Extra yield on a corporate bond over a government bond of similar maturity.
- **Real interest rate** – Nominal rate minus expected inflation.
- **Risk-free rate** – Return on an asset treated as having no default risk, usually short government bills.
- **Exchange rate (CAD/USD)** – Always state the direction: "1 USD = x CAD" avoids confusion.
- **Currency risk** – Change in a foreign holding's Canadian-dollar value caused by the exchange rate.
- **Currency hedging** – Contracts that offset currency moves, at a cost.
- **Priced in** – Already reflected in market prices. Markets react to surprises, not to expected news.

**How policy reaches a portfolio:** higher rates lower the present value of future cash flows, which weighs on bond prices and can weigh on stock valuations, while raising the yield on cash and new bonds. The direction for stocks is not dependable, because rates often rise when earnings are growing. A wider gap between Canadian and US rates can move the Canadian dollar and so the CAD value of US holdings.

## 3. Indicators: source, schedule and predictive value

Dates are the published 2027 schedules. Re-check them each year.

| Indicator | Official source | 2027 schedule | What it is good for |
|---|---|---|---|
| BoC policy rate | Bank of Canada | Jan 27, Mar 3, Apr 28, Jun 2, Jul 21, Sep 8, Oct 27, Dec 8, 09:45 ET [2] | Describes cash yields and borrowing costs now |
| Monetary Policy Report | Bank of Canada | Jan 27, Apr 28, Jul 21, Oct 27 [2] | Context and official forecasts |
| Fed policy rate | Federal Reserve | Meetings end Jan 27, Mar 17, Apr 28, Jun 9, Jul 28, Sep 15, Oct 27, Nov 17 (tentative) [3] | Describes US rates; often priced in |
| Canadian CPI | Statistics Canada | Monthly: Jan 18, Feb 16, Mar 15, Apr 19, May 17, Jun 21, Jul 19, Aug 16, Sep 20, Oct 18, Nov 15, Dec 20 [4] | Describes past inflation |
| Labour Force Survey | Statistics Canada | Monthly: Jan 8, Feb 5, Mar 12, Apr 9, May 7, Jun 4, Jul 9, Aug 6, Sep 10, Oct 8, Nov 5, Dec 3 [4] | Describes employment; noisy month to month |
| GDP | Statistics Canada | Monthly by industry; quarterly Mar 1, May 28, Aug 31, Nov 30 [4] | Describes the past; revised later |
| US yield curve (10-year minus 3-month) | US Treasury and Federal Reserve data | Daily | Some evidence for recessions, with false positives [5] |
| USD/CAD rate | Bank of Canada Valet API | Daily | Converts holdings; not a dependable forecast |

**Do indicators predict stock returns?** Mostly not well enough to trade on. A 2024 study re-tested 29 newer predictors plus 17 older ones. More than a third of the new ones lost statistical significance even in-sample, and about half of those that kept it forecast poorly out-of-sample. A small number did reasonably well [6]. The yield curve is a recession signal, not a stock-timing signal: a St. Louis Fed speaker noted in September 2023 that a negative spread had come before each US recession since the 1950s, but also gave false positives in the late 1960s and late 1990s [5].

**Prompt line to use:** "Report economic indicators as context. Do not turn a single release into a buy or sell signal."

## 4. Market structure and orders

- **Primary market** – Where new securities are first sold. **Secondary market** – where investors trade them with each other.
- **Exchange** – Regulated venue that matches orders, such as TSX, TSX Venture, Cboe Canada, NYSE and Nasdaq.
- **Listing** – A company or fund's admission to trade on an exchange. The same company may list in two countries and currencies.
- **Ticker** – Trading symbol. Always pair it with the exchange, because symbols repeat across markets.
- **Bid, ask and spread** – Highest price buyers offer, lowest sellers accept, and the gap between them. The spread is a trading cost.
- **Liquidity** – How much can be traded quickly without moving the price.
- **Market depth** – Quantity waiting at each price.
- **Slippage** – Difference between the expected and the actual fill price.
- **Market order** – Trade now at the best available price; the price is not guaranteed.
- **Limit order** – Trade only at a stated price or better; the fill is not guaranteed.
- **Stop order** – Becomes active when a trigger price is reached. A stop-market can fill far from the trigger in a fast market.
- **Stop-limit order** – Becomes a limit order at the trigger, so it may not fill at all.
- **Bracket order** – An entry with a linked profit target and stop.
- **Time in force** – How long an order stays open, such as day or good-until-cancelled.
- **Partial fill** – Only part of the order trades.
- **Fractional share** – Less than one share, usually handled by the broker as a market order.
- **Regular trading hours** – 9:30 to 16:00 Eastern for TSX and US exchanges.
- **Settlement** – When cash and securities actually change hands. Canada and the US moved to one business day after the trade (T+1) in May 2024 [7].
- **Ex-dividend date** – First day a buyer no longer receives the next dividend.
- **Trading halt** – Temporary stop in trading, for news or extreme moves.
- **Short selling** – Selling borrowed shares to profit from a fall.
- **Margin** – Borrowing against an account to invest. Losses can exceed what was put in.
- **Order-execution-only (OEO) account** – Self-directed account where the dealer carries out orders and does not assess suitability.
- **CIRO** – Canadian Investment Regulatory Organization, which oversees investment dealers and market trading.
- **CSA** – Canadian Securities Administrators, the group of provincial and territorial securities regulators.
- **CIPF** – Canadian Investor Protection Fund, which covers missing property if a member dealer becomes insolvent. It does not cover market losses.

## 5. Investments

- **Stock (equity)** – Part ownership of a company, with a claim on what is left after debts.
- **Common and preferred shares** – Common shares usually vote and take the residual; preferred shares have priority for dividends.
- **Dividend** – Cash paid to shareholders. The share price tends to drop by about the dividend on the ex-date.
- **Dividend reinvestment (DRIP)** – Using dividends to buy more of the same holding.
- **Exchange-traded fund (ETF)** – A fund whose units trade on an exchange.
- **Index fund** – A fund that aims to match an index rather than beat it.
- **Broad-market ETF** – Holds most of a market, weighted by company size.
- **All-in-one (asset-allocation) ETF** – One ETF holding several others at set weights, rebalanced by the manager.
- **Sector ETF** – Concentrates in one industry, such as energy or technology.
- **Factor ETF** – Tilts toward a trait such as value, size, quality, momentum or low volatility.
- **Thematic ETF** – Follows a story or trend; often concentrated and more expensive.
- **Leveraged and inverse ETFs** – Aim for a multiple or the opposite of a daily return. Over longer periods results drift from that multiple.
- **Covered-call ETF** – Sells options on its holdings for income and gives up part of the upside.
- **Bond** – A loan to a government or company that pays interest and returns principal at maturity.
- **Bond ETF** – A basket of bonds with no single maturity date, so its price does not pull back to a fixed value.
- **Duration** – Sensitivity to interest rates. A duration of 7 means roughly a 7% price fall for a one-point rise in yields.
- **Cash ETF** – Holds bank deposits or very short-term instruments and pays a floating yield. Not all are deposit-insured.
- **GIC** – Guaranteed investment certificate: a term deposit with a fixed or formula-based return.
- **CDIC** – Canada Deposit Insurance Corporation, which insures eligible deposits at member institutions, not stocks or ETFs.
- **REIT** – Real estate investment trust, which owns income property.
- **CDR** – Canadian Depositary Receipt: a Canadian-dollar security representing a foreign share, usually with built-in currency hedging.
- **ADR** – US-dollar receipt representing a non-US share.
- **Option** – The right to buy (call) or sell (put) at a set price before a date. A buyer can lose the whole premium.
- **Commodity exposure** – Direct (gold), through futures, or through producers' shares. The three behave differently.
- **Junior mining stock** – Early-stage exploration company with little or no revenue, funded by issuing shares; high failure and dilution risk.

| Investment | Role | Main cost | Main risk |
|---|---|---|---|
| Broad-market or all-in-one equity ETF | Long-term growth core | Management fee, spread, withholding tax | Large market falls |
| Sector or factor ETF | Deliberate tilt | Higher fee | Long stretches behind the market |
| Individual stock | Specific conviction | Spread, FX, research time | Permanent loss in one company |
| Bond ETF | Steadier returns, rebalancing source | Management fee | Rising yields, credit losses |
| Cash ETF | Parking money, near-term spending | Small fee | Yield falls with policy rates; inflation |
| GIC | Known return on a known date | Lost flexibility | Early exit limits; inflation |

## 6. Company analysis and valuation

- **Market capitalization** – Share price times shares outstanding.
- **Enterprise value (EV)** – Market cap plus debt minus cash; compares companies with different debt loads.
- **Income statement, balance sheet, cash-flow statement** – What was earned, what is owned and owed, and what cash moved.
- **Free cash flow** – Operating cash flow minus capital spending.
- **Earnings per share (EPS)** – Net income divided by shares; check whether diluted.
- **Price-to-earnings (P/E)** – Price divided by EPS. State trailing or forward.
- **Price-to-book (P/B)** – Price relative to accounting net assets.
- **EV/EBITDA** – Enterprise value relative to earnings before interest, tax, depreciation and amortization.
- **Dividend yield** – Annual dividend divided by price. A very high yield can signal an expected cut.
- **Payout ratio** – Share of earnings or cash flow paid out as dividends.
- **Return on equity (ROE)** – Net income relative to shareholders' equity; debt can inflate it.
- **Gross and operating margin** – Profit per revenue dollar before and after running costs.
- **Discounted cash flow (DCF)** – Present value of forecast cash flows; very sensitive to growth and discount-rate inputs.
- **Discount rate** – Return required for waiting and bearing risk.
- **Economic moat** – A lasting advantage that protects profits.
- **Dilution** – Existing holders' share shrinking as new shares are issued.
- **Guidance** – Management's own forecast.
- **SEDAR+ and EDGAR** – Official filing databases for Canadian and US issuers. Prefer them to news summaries.
- **MD&A** – Management's discussion and analysis, the narrative part of a filing.
- **NI 43-101** – Canadian standard for disclosing mineral-project information; see the [geology glossary](geoscience/geology.md).
- **Technical analysis** – Using past price and volume patterns to form expectations.
- **Moving average** – Mean price over a trailing window, used in trend rules.

## 7. Portfolio construction

- **Asset allocation** – Split between asset classes; the main driver of how much a diversified portfolio swings.
- **Diversification** – Holding assets that do not all fall for the same reason. It reduces company-specific risk, not market risk.
- **Systematic risk** – Risk shared by the whole market. **Idiosyncratic risk** – risk specific to one company.
- **Correlation** – How closely two returns move together, from -1 to 1. It often rises in a crisis.
- **Home bias** – Holding more of your own country than its share of world markets.
- **Concentration risk** – Too much riding on one company, sector or country.
- **Time horizon** – When the money will be needed. A longer horizon gives more time to recover from falls.
- **Risk tolerance vs risk capacity** – Willingness to bear losses versus financial ability to bear them. The lower one should set the limit.
- **Target allocation** – Chosen weights, written down in advance.
- **Drift** – Gap between current and target weights.
- **Rebalancing** – Trading, or directing new money, to return to target.
- **Rebalancing band** – Drift that triggers action, such as five percentage points.
- **Cash-flow rebalancing** – Buying the underweight holding with new contributions, which avoids selling.
- **Lump sum** – Investing available money at once.
- **Dollar-cost averaging (DCA)** – Splitting available money into scheduled purchases.
- **Periodic investing** – Investing each paycheque as it arrives. Often called DCA, but no cash is being held back.
- **Core and satellite** – A diversified core plus a small, capped portion for specific ideas.
- **Buy and hold** – Keeping a diversified portfolio through market moves.
- **Glide path** – Planned shift toward lower-risk assets as the goal approaches.
- **Sequence-of-returns risk** – Damage from poor returns just before or after withdrawals begin.
- **Investment policy statement (IPS)** – One page stating goal, horizon, targets, limits and rules for change. The best input for a bot.

## 8. Return and risk measures

- **Price return vs total return** – Without and with reinvested dividends. Compare total return with total return.
- **CAGR** – Compound annual growth rate: (end / start)^(1 / years) − 1, valid only when no money is added or withdrawn.
- **Time-weighted return** – Removes the effect of deposits; use it to compare a strategy with a benchmark.
- **Money-weighted return (IRR)** – Includes deposit timing; use it for the investor's own experience.
- **Excess return** – Return above a benchmark or the risk-free rate; say which.
- **Alpha** – Return not explained by the risk factors in a stated model.
- **Beta** – Sensitivity to the market's moves.
- **Volatility** – Annualized standard deviation of returns. Monthly figures scale by √12, daily by √252, as an approximation.
- **Drawdown** – Fall from a previous peak. **Maximum drawdown** – the largest such fall.
- **Time to recovery** – Time to regain the earlier peak. A 50% loss needs a 100% gain.
- **Sharpe ratio** – Excess return over the risk-free rate divided by volatility.
- **Sortino ratio** – Like Sharpe, but counts only downside volatility.
- **Tracking difference** – Fund return minus index return. **Tracking error** – volatility of that difference.
- **Value at risk (VaR)** – Loss not expected to be exceeded at a stated confidence over a stated period. It says nothing about how bad the rest can be.
- **Benchmark** – The realistic alternative, matched for assets, currency and dividends.
- **MER** – Management expense ratio: management fee plus fund operating costs and tax, as a yearly percentage. It excludes trading costs.
- **TER** – Trading expense ratio: a fund's own trading costs.
- **Turnover** – Share of the portfolio replaced in a year.
- **Fee drag** – Growth lost to costs. At equal gross returns, a cost of 1% a year for 30 years cuts the ending value by about 26% (0.99^30 ≈ 0.74).

**Worked reference point:** the MSCI World Index (USD, net dividends) returned 12.42% a year over the ten years to 2026-11-30 and 7.24% a year since 2000-12-29. Its largest fall in that record was 57.82%, from 2007-10-31 to 2009-03-09 [8]. An index has no fees or trading costs, and Canadian-dollar results differ. The gap between those two return figures shows why a single recent period is a poor forecast.

## 9. Evidence on common strategies

| Question | Evidence | Limits |
|---|---|---|
| Do active funds beat their index? | Over ten years to 2025-12-31, 98.8% of Canadian equity funds and 97.1% of US equity funds sold in Canada trailed their benchmarks, as reported from S&P's scorecard [9] | S&P sells index licences. Fund returns are in CAD after fees; indexes carry no costs [10] |
| Lump sum or DCA? | Lump sum finished ahead of a three-month DCA about 68% of the time for global stocks (USD, 1976 to 2022) and 67.2% for Canadian stocks (CAD, 1985 to 2022), over one year [11] | Uninvested cash earned nothing in this test. DCA can still help someone who would otherwise not invest |
| How often to rebalance? | Vanguard's after-cost simulations favoured annual over monthly, quarterly or two-yearly [12] | Model-based; assumes no need for tight tracking |
| Does trading more help? | Among 66,465 US households (1991 to 1996), the most active traders earned 11.4% a year while the market returned 17.9% [13] | Older data with higher commissions; spreads and FX still apply |
| Do published stock-picking factors last? | Across 97 predictors, returns were 26% lower out of sample and 58% lower after publication [14] | Averages; some factors held up better |
| Does moving-average timing work? | Out-of-sample tests with realistic trading costs found published results "highly overstated" [15] | Trend rules have at times reduced drawdowns; later gains are uncertain |

## 10. Investor behaviour

- **Loss aversion** – Feeling losses more strongly than equal gains.
- **Recency bias** – Expecting the recent past to continue.
- **Overconfidence** – Overrating one's own knowledge; linked to excess trading.
- **Disposition effect** – Selling winners early and holding losers.
- **Confirmation bias** – Seeking only supporting evidence. Counter it by asking for the case against.
- **Herding and FOMO** – Buying because others are.
- **Anchoring** – Fixing on an irrelevant price, such as what you paid.
- **Performance chasing** – Moving into last year's winners.
- **Market timing** – Moving in and out based on short-term forecasts.
- **Pre-commitment** – Deciding rules while calm, such as "no sale without a 48-hour wait".
- **Pump and dump** – Promoting a thinly traded stock to sell into the demand.
- **Registration check** – Looking up a firm or person in the CSA's national registration search before sending money. Fake "AI trading" platforms are a recurring subject of regulator alerts.

## 11. Backtesting and investing bots

- **Systematic strategy** – Rules precise enough that two people would place the same trades.
- **Signal** – A computed value that suggests action. **Execution** – turning it into orders.
- **Backtest** – Simulating rules on past data.
- **In-sample and out-of-sample** – Data used to design a rule, and data kept aside to test it.
- **Walk-forward test** – Repeatedly fitting on one window and testing on the next.
- **Look-ahead bias** – Using information not available at the time, such as revised GDP or a close price for a trade before the close.
- **Point-in-time data** – Data as it was known on each date.
- **Survivorship bias** – Testing only companies or funds that still exist, which inflates results.
- **Overfitting** – Tuning rules to noise. Trying even a modest number of variations can produce an impressive but meaningless backtest [16].
- **Data snooping (multiple testing)** – Testing many ideas and reporting the winner. Always log how many were tried.
- **Transaction-cost model** – Assumed spread, slippage, FX and commission applied to every simulated trade.
- **Corporate action** – Split, merger, dividend or symbol change that data must account for.
- **Adjusted close** – Price series adjusted for splits and usually dividends. Do not use it as the price actually traded.
- **End-of-day (EOD), delayed and real-time data** – Prices after the close, after a lag, or live. Long-term bots need only EOD.
- **Data licence** – Terms on storing, displaying and sharing data. Personal-use plans usually ban redistribution.
- **Paper trading** – Running live rules with no real money.
- **Human in the loop** – A person approves each action.
- **Order ticket (draft)** – Symbol, exchange, side, quantity, order type, limit price and reason, prepared for a person to place.
- **Idempotency** – Running the same job twice has the same effect as once, so no duplicate orders or alerts.
- **Reconciliation** – Checking recorded holdings against the broker's record.
- **Stale-data check** – Refusing to act when prices or holdings are too old.
- **Position limit** – Maximum weight in one holding.
- **Kill switch** – One action that stops all bot activity.
- **Audit log** – Record of inputs, rule version, output and the person's decision.
- **Aggregator** – Service that connects to financial accounts for the user. The connection method matters: official authorization or shared credentials.
- **Screen scraping** – Reading an account by logging in as the user and extracting pages.
- **OAuth scope** – Specific permission given to an app, such as read-only, without sharing a password.

**Data feeds an individual can use** (check terms before building):

| Feed | Covers | Terms found |
|---|---|---|
| Bank of Canada Valet API | Exchange rates, interest rates and other series; JSON, CSV or XML | Free, no key or registration; cache daily data [17] |
| Statistics Canada | CPI, jobs, GDP | Official source and release calendar [4] |
| Alpha Vantage | Market data | "Personal, non-commercial use" covering investment analysis, research, testing and monitoring [18]. TSX coverage and call limits: not confirmed |
| EODHD | Market data | Non-professional users may store and analyze for their own investing; no sharing, display or redistribution [19]. TSX coverage and price: not confirmed |
| Twelve Data | TSX and TSX Venture securities through a Cboe Canada add-on | Self-certify as non-professional; per-user exchange fees may apply [20] |

## 12. Terms beginners often misuse

- **"Volatile" is not "falling".** Volatility measures swings in both directions.
- **"Diversified" is not "many tickers".** Five Canadian bank stocks are one bet; two broad ETFs may overlap almost entirely.
- **"A TFSA" is not an investment.** It is an account type that can hold cash, GICs, ETFs or stocks.
- **"Free trading" is not costless.** Spreads, FX fees and fund fees remain.
- **"A cheap stock" is not a low share price.** Cheapness is price relative to value.
- **"High yield" is not "high return".** Total return includes price change.
- **"Average return" is not CAGR.** Up 50% then down 50% averages zero but loses 25%.
- **"Percent" is not "percentage point".** From 4% to 5% is one percentage point, or 25 percent.
- **"USD-listed" is not "exposed to USD".** Currency exposure comes from the underlying assets, not the trading currency.
- **"Realized" is not "real" loss.** An unrealized loss is still a loss of wealth today.
- **"Backtested" is not "proven".** It means the rule fit the past.
- **"Automated" is not "autonomous".** Scheduled purchases you chose differ from software deciding trades.

---

## Sources

All checked 2026-12-23.

1. Bank of Canada, rate decision, 2026-12-09: https://www.bankofcanada.ca/2026/12/fad-press-release-2026-12-09/
2. Bank of Canada, 2027 schedule: https://www.bankofcanada.ca/2026/07/bank-canada-publishes-2027-schedule-policy-interest-rate-announcements-other-major-publications/
3. Federal Reserve, FOMC calendars: https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
4. Statistics Canada, 2027 major release dates: https://www150.statcan.gc.ca/n1/release-diffusion/2027-eng.pdf
5. Federal Reserve Bank of St. Louis, *Does Past Success Guarantee Future Results? The Yield Curve*, 2023-09-05: https://www.stlouisfed.org/timely-topics/does-past-success-guarantee-future-results-yield-curve
6. Goyal, Welch and Zafirov, *Review of Financial Studies*, 2024 (abstract): https://ideas.repec.org/a/oup/rfinst/v37y2024i11p3490-3557..html
7. Alberta Securities Commission, move to T+1, 2024-05-27: https://www.asc.ca/en/news-and-publications/news-releases/2024/05/may-27-canadian-securities-regulators-announce-move-to-t1-settlement-cycle
8. MSCI World Index factsheet (USD, net), 2026-11-30: https://www.msci.com/documents/10199/255599/msci-world-index-usd-net.pdf
9. Wealth Professional, report on SPIVA Canada year-end 2025 (the S&P original could not be opened): https://www.wealthprofessional.ca/investments/etfs/active-managers-struggle-again-as-spiva-canada-data-shows-benchmarks-still-winning/391795
10. S&P Dow Jones Indices, SPIVA Canada mid-year 2025 (method; ten-year Canadian equity figure to 2025-06-30 was 97.65%): https://www.spglobal.com/spdji/en/documents/spiva/spiva-canada-mid-year-2025.pdf
11. Vanguard, *Cost averaging: Invest now or temporarily hold your cash?*: https://corporate.vanguard.com/content/dam/corp/research/pdf/cost_averaging_invest_now_or_temporarily_hold_your_cash.pdf
12. Vanguard Canada, *When and how to rebalance*: https://www.vanguard.ca/en/investor/insights/when_and_how_to_rebalance
13. Barber and Odean, *Journal of Finance*, 2000 (abstract): https://ideas.repec.org/a/bla/jfinan/v55y2000i2p773-806.html
14. McLean and Pontiff, *Journal of Finance*, 2016 (CFA Institute summary): https://rpc.cfainstitute.org/research/cfa-digest/2016/06/does-academic-research-destroy-stock-return-predictability-digest-summary
15. Zakamulin, *Journal of Asset Management*, 2014 (abstract): https://ideas.repec.org/a/pal/assmgt/v15y2014i4d10.1057_jam.2014.25.html
16. Bailey, Borwein, López de Prado and Zhu, *Notices of the AMS*, 2014: https://scholarworks.wmich.edu/math_pubs/40/
17. Bank of Canada, Valet API guide: https://www.bankofcanada.ca/valet-api-how-to/
18. Alpha Vantage terms: https://alphavantage.co/terms_of_service
19. EODHD terms: https://eodhd.com/financial-apis/terms-conditions
20. Twelve Data, Canadian equities: https://support.twelvedata.com/en/articles/15303158-canadian-equities-market-data
