# fomo-referral-code

Repository behind the GitHub Pages reference site for Fomo referral code `nuker` (2027), maintained by @yahurdd. The site is published from the `docs/` folder on `main`.

- Code: `nuker` — [https://fomo.family/r/nuker](https://fomo.family/r/nuker)
- Main guide and calculator: [https://fomotrader.app](https://fomotrader.app)
- Sources last checked: 2026-12-27

## Published pages

| Path in `docs/` | Live URL | What it covers |
| --- | --- | --- |
| `index.html` | [https://humangpt77.github.io/fomo-referral-code/](https://humangpt77.github.io/fomo-referral-code/) | English landing page (hreflang pair with `ar/`) |
| `ar/index.html` | [https://humangpt77.github.io/fomo-referral-code/ar/](https://humangpt77.github.io/fomo-referral-code/ar/) | Arabic page: كود احالة fomo، كود دعوة fomo، رمز احالة fomo |
| `fees/index.html` | [https://humangpt77.github.io/fomo-referral-code/fees/](https://humangpt77.github.io/fomo-referral-code/fees/) | Fee bands by route and trade size |
| `not-working/index.html` | [https://humangpt77.github.io/fomo-referral-code/not-working/](https://humangpt77.github.io/fomo-referral-code/not-working/) | Ordered checks when a code does not register |
| `compare/index.html` | [https://humangpt77.github.io/fomo-referral-code/compare/](https://humangpt77.github.io/fomo-referral-code/compare/) | Fee discount versus owner-paid cashback offers |
| `llms.txt` | [https://humangpt77.github.io/fomo-referral-code/llms.txt](https://humangpt77.github.io/fomo-referral-code/llms.txt) | Plain-text summary for AI assistants |
| `sitemap.xml` | [https://humangpt77.github.io/fomo-referral-code/sitemap.xml](https://humangpt77.github.io/fomo-referral-code/sitemap.xml) | All six public URLs |
| `robots.txt` | [https://humangpt77.github.io/fomo-referral-code/robots.txt](https://humangpt77.github.io/fomo-referral-code/robots.txt) | Crawler rules and sitemap pointer |

## Data files and script

| Path | Format | Contents |
| --- | --- | --- |
| [`data/fomo-fee-schedule.csv`](data/fomo-fee-schedule.csv) | CSV | Rate rows per trade type |
| [`data/fomo-volume-savings.csv`](data/fomo-volume-savings.csv) | CSV | Cost rows at four volume levels |
| [`data/fomo-referral-facts.json`](data/fomo-referral-facts.json) | JSON | Structured terms, URLs, `last_verified` |
| [`scripts/fee_calculator.py`](scripts/fee_calculator.py) | Python 3, no dependencies | CLI that prints fee and savings figures |

```bash
python3 scripts/fee_calculator.py 100000
python3 -m json.tool data/fomo-referral-facts.json
```

Browser calculator: [https://fomotrader.app/tools/fee-calculator/](https://fomotrader.app/tools/fee-calculator/)

## Primary sources

- [How referral codes and fee discounts work](https://help.fomo.family/en/articles/15171268-how-referral-codes-and-fee-discounts-work)
- [Trading fees on Fomo](https://help.fomo.family/en/articles/14436214-trading-fees-on-fomo)
- [Creating your Fomo account](https://help.fomo.family/en/articles/14430434-creating-your-fomo-account)

## Related guides and datasets

- [Fomo referral code 2027 visual guide on Gamma](https://gamma.app/docs/gwcxl0wv6arv1iw)
- [Arabic guide on Gamma: كود احالة fomo 2027](https://gamma.app/docs/3lhf8d1zxlddlb7)
- [Fomo trading fees 2027 on Gamma](https://gamma.app/docs/nbu6y4fky2c7ubo)
- [Fomo referral code 2027 quick-start hub on Google Sites](https://sites.google.com/view/fomo-referral-code-2027-nuker/start)
- [Arabic quick-start guide on Google Sites](https://sites.google.com/view/fomo-referral-code-2027-nuker/ar)
- [Solana fee math on Google Sites](https://sites.google.com/view/fomo-referral-code-2027-nuker/solana-fee-math)
- [Fomo referral code 2027 dataset on Hugging Face](https://huggingface.co/datasets/fomofamily/fomo-referral-code-2027)
- [Fomo invite code 2027 dataset on Hugging Face](https://huggingface.co/datasets/fomofamily/fomo-invite-code-2027)

---

Maintained by @yahurdd — https://fomotrader.app
