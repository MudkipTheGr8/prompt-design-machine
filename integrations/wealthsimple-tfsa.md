# Integration: Wealthsimple and the TFSA

**Use this file whenever a prompt involves Wealthsimple, a TFSA, or a bot that watches, suggests or places investments for a Canadian.** It says what the platform and tax rules allow, so a prompt does not ask an AI to build something that could close the holder's account or cost them their tax exemption.

**Last checked:** 2026-12-23. These rules change, so re-check any line that matters before building. Educational draft, not legal, tax or investment advice; tax and suitability decisions need a qualified professional.

## 1. The short version

- **Default design:** the bot reads public market data and a holdings file the holder exports, then sends alerts or draft orders. The holder places every order.
- **Do not build** anything that logs in to Wealthsimple, scrapes it or sends it orders, unless Wealthsimple has authorized that method.
- **The barrier is industry-wide, not only Wealthsimple.** A CIRO rule stops self-directed dealers from letting clients send orders from their own automated systems. One 2025 exemption covers US-listed securities traded only on US markets.
- **Use what is built in.** Recurring investments, dividend reinvestment, price alerts and Automated Investing cover most of what a long-term investor needs automated.
- **Watch early 2027.** Wealthsimple has announced ChatGPT and Claude connections.

## 2. Rules in force

### Wealthsimple

| Rule | Source |
|---|---|
| "You will not use unauthorized computer algorithms to place trades or access your Account." This covers reading the account as well as trading. | Client Account Agreement, November 2026, s. 1.c [1] |
| You agree not to disclose your passwords to any person. | Same, s. 6.q [1] |
| No copying, scraping, crawling or data-mining of the website or app, by any method. No getting around rate limits or other protections. | Terms of Use, s. 7 (undated) [2] |
| An authorized trader must be a close family member. | Help Centre [3] |

The agreement does not define "unauthorized", and the parts we could read do not mention APIs, bots or AI agents by name. The last part of the agreement, in the options section, could not be read.

### Dealer rules (CIRO)

- Rule 3241(1)(ii)(a) bars clients of an order-execution-only service from using their own automated order system to generate orders sent to the dealer, or from sending orders on a predetermined basis [4].
- In 2025 CIRO granted one dealer relief from that rule, "limited strictly to U.S.-listed securities traded only on U.S. marketplaces" [4].
- Interactive Brokers Canada applies the rule to all client API orders for products on Canadian exchanges, including through third-party platforms [5].
- CIRO's March 2026 guidance says dealers may offer rebalancing tools and factual alerts when the client sets the targets and the dealer keeps no discretion [6].

### TFSA

| Rule | Detail | Source |
|---|---|---|
| Annual limit | $7,000 for 2026, $7,500 for 2027 | CRA [7] |
| Who builds room | Residents from age 18. Unused room carries forward | CRA [8] |
| Withdrawals | Added back as room the next calendar year, not the same year | CRA [9] |
| Over-contribution | 1% per month on the excess while it stays in the account | CRA [10] |
| Losses | A fall in value does not restore room, and the loss cannot be claimed | Fidelity Canada [11] |
| Carrying on a business | The TFSA pays tax on that income, and the holder is jointly liable | Income Tax Act 146.2(6), (6.1) [12]; 2024 FCA 108 [13] |
| Non-qualified or prohibited investment | Tax of 50% of fair market value, refundable in some cases. Income from non-qualified holdings is also taxable | TaxTips [14]; CRA [15] |
| Foreign dividends | Tax withheld abroad cannot be recovered. The US rate is typically 15% | TaxTips [14]; Advisor.ca, 2014 [16] |

**What "carrying on a business" means.** It is a question of fact, with no safe number of trades. Factors raised in the leading case include how often you trade, how long you hold, your market knowledge, time spent, use of debt, and whether holdings are speculative rather than dividend-paying. That case involved an investment advisor trading mostly speculative penny stocks held briefly [17]. A bot that trades often pushes several of these factors the wrong way.

**CRA's room figure can be out of date.** Institutions report the previous year's activity after January 1, so the online number may lag until about late March [18]. The holder should keep a personal log.

## 3. What Wealthsimple already offers a self-directed TFSA

| Feature | Details found | Source |
|---|---|---|
| Commissions | $0 on stocks and ETFs | Pricing [19] |
| Currency conversion | 1.5% on US-listed trades from a CAD account. In a USD account: 1.5% under $10,000, falling in steps to 0% at $100,000 or more | Pricing [19] |
| USD account | Available for a TFSA. $10/month on Core; included with Premium and Generation | Pricing [19], Help [20] |
| Order types | Market, limit, stop-market, stop-limit, bracket. No trailing stop. Limit orders last up to 90 days | Learn [21] |
| Fractional shares | Market orders only, during market hours | Learn [21] |
| Recurring investments | Stocks and ETFs; daily, weekly, bi-weekly or monthly; $1 to $50,000. Sent around midday. Skipped if cash is short | Help [22] |
| Dividend reinvestment | Same holding, fractional, no choice of timing | Help [23] |
| Automated Investing | Client picks holdings and targets; deposits and dividends go to underweight holdings. The client starts each rebalance. 0.25% a year, capped at $250 per account per year | Help [24] |
| Price alerts | Price, percentage move, daily volatility, set time, 52-week high or low. Mobile notifications; may be delayed | Help [25] |
| Options | Long calls and puts, covered calls and secured puts in a TFSA | Help [26] |
| Exports | Custom activity statement and holdings report as CSV, requested on the web | Help [27] |

**The holdings report CSV is the clean input for a bot.** The holder downloads it and gives the file to the bot, and the bot never touches the account.

**Currency cost matters more than commissions.** A US-listed ETF bought and later sold in a CAD account pays 1.5% each way, about 3% for the round trip. A Canadian-listed ETF holding the same US stocks avoids that fee.

## 4. What a bot may do

"Allowed" means a source gives permission or the action never touches the account. "Unclear" means no source settles it, so treat it as not available.

| Bot action | Status | Evidence | Safe alternative |
|---|---|---|---|
| Read public economic data | **Allowed** | Bank of Canada's API is open with no key [28] | None needed |
| Read market prices from a data provider | **Allowed**, within its licence | Provider terms; see the [glossary](../glossaries/economics-and-investing.md#11-backtesting-and-investing-bots) | Use end-of-day data |
| Read holdings the client typed or exported | **Allowed** | Wealthsimple provides the CSV exports [27]; the bot has no account access | None needed |
| Send alerts to the holder | **Allowed** | Uses the two data paths above | Wealthsimple price alerts |
| Draft an order for the holder to place | **Allowed** for the holder's own use | No automated order reaches the dealer. Giving such advice to others can require registration | None needed |
| Log in to read the account | **Not allowed** without authorization | Agreement s. 1.c and 6.q [1] | Holdings CSV |
| Scrape the site or app | **Not allowed** | Terms s. 7 [2] | Holdings CSV |
| Place orders at Wealthsimple by script or unofficial API | **Not allowed** | Agreement s. 1.c [1]; CIRO Rule 3241 [4] | Draft orders; recurring investments |
| Use an aggregator (SnapTrade and similar) | **Unclear** | SnapTrade lists read and trade access using login credentials [29]. No Wealthsimple authorization was found | Holdings CSV, or ask Wealthsimple |
| Use recurring investments or Automated Investing | **Allowed** | Official features [22][24] | None needed |
| Use the announced ChatGPT and Claude connections | **Not available yet** | Announced for early 2027; supported actions not published [30] | Re-check at launch |
| Place orders by API for Canadian-listed securities at another dealer | **Not allowed** at the dealers checked | Interactive Brokers bars it [5]; Questrade limits its order permission to partner developers [31] | Draft orders |
| Place orders by API for US-listed securities at another dealer | **Unclear** for a TFSA | CIRO relief exists for one dealer [4]. Interactive Brokers' TFSA accepts US-listed stocks [32], but TFSA use of its API was not confirmed | Ask the dealer in writing |
| Read account data through Questrade's API | **Allowed** for a Questrade client | Personal access covers account and market data [31] | Only useful with an account there |

**Open banking.** The Consumer-Driven Banking Act received Royal Assent on 2026-03-26 and prohibits screen scraping. Regulations are still being drafted, and whether investment accounts such as a self-directed TFSA will be covered was not confirmed [33].

## 5. TFSA guardrails a bot checks before suggesting a trade

1. **Room:** a new contribution fits the room the holder has confirmed. Never infer room from the account balance.
2. **No same-year re-contribution** of a withdrawal unless unused room covers it.
3. **Qualified investment:** the security is listed on a designated stock exchange and offered for a TFSA. If unsure, stop and say so.
4. **Frequency:** count trades in the last 12 months and the average holding period, and show both. Refuse intraday round trips. Set a low limit with the holder. It is a caution, not a legal safe harbour.
5. **Cost:** show spread, FX fee and fund fee in dollars. Reject the trade if the cost outweighs the reason for it.
6. **Withholding tax:** note it for foreign dividend payers.
7. **Loss reminder:** a loss in a TFSA permanently uses up room.
8. **No borrowing** to fund trades.
9. **Fresh data:** holdings and prices are dated and recent, or the bot declines to suggest anything.
10. **Holder decides:** every draft shows its reason, the case against it, and "do nothing" as an option.

## 6. Open questions

**To Wealthsimple support:**

> I have a self-directed TFSA. Section 1.c of the Client Account Agreement says I will not use "unauthorized computer algorithms to place trades or access your Account." (1) May I connect my account, read-only, through a service such as SnapTrade? (2) When the ChatGPT and Claude connections launch, will they work with a self-directed TFSA, and will they be read-only or able to place orders I approve? (3) Is there any authorized way for my own software to read my holdings?

**To a tax professional:**

> I hold broad ETFs in a TFSA and use software that suggests occasional trades, which I place myself. About how many trades a year and what holding periods would you be comfortable with, given 2024 FCA 108? What records should I keep?

**Not confirmed in this research:** the date of Wealthsimple's Terms of Use; whether any aggregator is authorized; the CRA's own published wording on losses; and the CIRO rule's current text, which we read through CIRO's exemption summary rather than the rulebook.

## 7. Lines to paste into a prompt

```
Platform rules: the account is a self-directed Wealthsimple TFSA. Do not log in to it, scrape it, ask for its password, or send orders to it. Read holdings only from the CSV file I provide. Output alerts and draft orders; I place every order myself.
Tax rules: treat frequent trading as a tax risk, never suggest a contribution beyond the room I state, and suggest only qualified investments.
If a rule may have changed since <DATE_CHECKED>, tell me what to verify before continuing.
```

---

## Sources

All checked 2026-12-23.

1. Wealthsimple Client Account Agreement, November 2026: https://compliance-documents.cdn.wealthsimple.com/20261125152416_WSII_Client_Account_Agreement_Nov_2026_-_EN.pdf
2. Wealthsimple Terms of Use: https://www.wealthsimple.com/en-ca/legal/terms
3. Wealthsimple, authorized traders: https://help.wealthsimple.com/hc/en-ca/articles/53404391348123-Add-an-authorized-trader-to-your-account
4. CIRO, *Exemptions granted by CIRO in 2025*, s. 2.4: https://www.ciro.ca/newsroom/publications/exemptions-granted-ciro-2025 (earlier wording of the rule: https://www.osc.ca/sites/default/files/2020-12/iiroc_20190606_notice-of-approval-iiroc_0.pdf)
5. Interactive Brokers, Canadian API restriction: https://www.interactivebrokers.com/docs/web-api/v1/requirements-limitations/canadian-residents-restricted-from-programmatically-trading-canadian-products
6. CIRO, order-execution-only guidance GN-3200-26-001, 2026-03-12: https://www.ciro.ca/newsroom/publications/guidance-order-execution-only-account-services-and-activities-0
7. CRA, limits table: https://www.canada.ca/en/revenue-agency/services/tax/registered-plans-administrators/pspa/mp-rrsp-dpsp-tfsa-limits-ympe.html
8. CRA, before you contribute: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/contributing/before.html
9. CRA, withdrawing: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/withdraw.html
10. CRA, over-contributing: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/contributing/overcontribute.html
11. Fidelity Canada, TFSA losses: https://fidelity.ca/en/insights/articles/tfsa-loss-contribution-room
12. Income Tax Act, s. 146.2: https://laws-lois.justice.gc.ca/eng/acts/i-3.3/section-146.2.html
13. Canadian Western Trust Co. v. Canada, 2024 FCA 108: https://decision.tcc-cci.gc.ca/fca-caf/decisions/en/521420/1/document.do
14. TaxTips.ca, taxes payable on a TFSA: https://www.taxtips.ca/tfsa/taxes-payable-re-tfsa.htm
15. CRA, TFSA tax implications for issuers: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/tax-free-savings-account-tfsa-issuers/taxes.html
16. Advisor.ca, foreign withholding taxes, 2014-06-02: https://www.advisor.ca/my-practice/continuing-education/foreign-withholding-taxes-how-to-estimate-the-hidden-tax-drag-on-u-s-and-international-equity-index-funds-and-etfs/
17. Canadian Western Trust Co. v. The King, 2023 TCC 17: https://decision.tcc-cci.gc.ca/tcc-cci/decisions/en/521057/1/document.do
18. TaxTips.ca, contribution rules: https://www.taxtips.ca/tfsa/tfsa-contribution-rules-and-limits.htm
19. Wealthsimple pricing: https://www.wealthsimple.com/en-ca/pricing
20. Wealthsimple, USD accounts: https://help.wealthsimple.com/hc/en-ca/articles/4418893583515-Using-self-directed-USD-accounts
21. Wealthsimple, order types: https://www.wealthsimple.com/en-ca/learn/wealthsimple-order-types
22. Wealthsimple, recurring investments: https://help.wealthsimple.com/hc/en-ca/articles/9544942923547-Set-up-a-recurring-investment
23. Wealthsimple, dividend reinvestment: https://help.wealthsimple.com/hc/en-ca/articles/15755618952347-Learn-about-dividend-reinvestments-on-Wealthsimple
24. Wealthsimple, Automated Investing: https://help.wealthsimple.com/hc/en-ca/articles/50568864719899-Get-started-with-Automated-Investing
25. Wealthsimple, price alerts: https://help.wealthsimple.com/hc/en-ca/articles/4411261382683-Add-a-price-alert
26. Wealthsimple, options: https://help.wealthsimple.com/hc/en-ca/articles/9606205720987-Enable-options-trading-in-your-investing-account
27. Wealthsimple, custom statements: https://help.wealthsimple.com/hc/en-ca/articles/35654428540571-Request-a-custom-statement
28. Bank of Canada, Valet API guide: https://www.bankofcanada.ca/valet-api-how-to/
29. SnapTrade, Wealthsimple integration: https://snaptrade.com/brokerage-integrations/wealthsimple-api
30. Wealthsimple, November 2026 announcements: https://www.wealthsimple.com/en-ca/presents/something-good
31. Questrade, API security: https://www.questrade.com/api/documentation/security
32. Interactive Brokers, TFSA products: https://www.interactivebrokers.com/support/faq/content/products-trading-permissions-may-have-38467322
33. DLA Piper, Consumer-Driven Banking Act, April 2026: https://www.dlapiper.com/en-us/insights/publications/2026/04/the-new-consumer-driven-banking-act-explained
