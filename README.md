# Anthropic is now named on more SaaS subprocessor lists than OpenAI: 1,995 against 1,869 across 6,692 trust centers

SpecStream is the live web data engine. Between November 11 and December 3, 2026 it read the published subprocessor lists and trust centers of 6,692 SaaS companies and recorded every company and vendor pair: 74,675 listed pairs across 13,638 vendor names. This repository holds the counts, a 2,500 pair sample and the scripts that reproduce the finding.

![SaaS companies that name each AI vendor as a subprocessor](chart.png)

## The finding

| AI vendor | SaaS companies naming it |
|---|---:|
| Anthropic | 1,995 |
| OpenAI | 1,869 |
| OpenRouter | 349 |
| ElevenLabs | 340 |
| xAI | 197 |
| Mistral AI | 192 |
| Deepgram | 190 |
| Google Gemini | 175 |
| Perplexity | 159 |
| Groq | 138 |

Anthropic leads OpenAI by 126 companies. Among every vendor, only Amazon Web Services (2,984), Stripe (2,929), Google (2,497) and Cloudflare (2,137) are named by more SaaS companies than Anthropic. The full table of 581 vendors named by 10 or more companies is [`data/vendor_company_counts.csv`](data/vendor_company_counts.csv).

## Reproduce it

```bash
python3 analysis.py              # the AI vendor ranking
python3 analysis.py --top 25     # every vendor
python3 analysis.py --pairs      # services and processing countries in the pair sample
uv run --with matplotlib python3 chart.py   # redraw chart.png
```

## Files

| File | Rows | What it holds |
|---|---:|---|
| [`data/vendor_company_counts.csv`](data/vendor_company_counts.csv) | 581 | Every vendor named by 10 or more companies, with its company count and its SpecStream page |
| [`data/subprocessor_pairs_sample.csv`](data/subprocessor_pairs_sample.csv) | 2,500 | A seeded random sample of listed pairs: company, vendor, service, processing country, first and last seen, and the source page |

Every pair carries the URL of the trust center page it was read from. Companies are organizations; no person is named in either file.

## Method

1. SpecStream found each company's public subprocessor page or trust center and read it on a schedule.
2. Each vendor name as printed was matched to one vendor (so "Anthropic, PBC" and "Anthropic" count once).
3. A pair is listed while the company's current page names the vendor. A pair whose vendor left the page is kept as removed and is not counted here.
4. A company is counted once per vendor, however many services it names.

The live counts move every week. The current list of companies that name each vendor is on its page: [Anthropic](https://specstream.ai/data/subprocessors/vendor/anthropic), [OpenAI](https://specstream.ai/data/subprocessors/vendor/openai), and every vendor at [specstream.ai/data/subprocessors](https://specstream.ai/data/subprocessors).

## Use the data

- Check any company's subprocessors and its EU DORA ICT register in the browser: [DORA subprocessor check](https://specstream.ai/tools/dora-subprocessor-check).
- Get each week's additions and removals for a vendor by email: [Subprocessor Monitor](https://specstream.ai/subprocessor-monitor), from $49 a month for one vendor's weekly alert.
- Download the full list of companies that name a vendor as CSV or Excel on its page; a list's newest 100 rows cost $15.
- The write up of the study: [Anthropic now appears on more SaaS subprocessor lists than OpenAI](https://dev.to/specstream/anthropic-now-appears-on-more-saas-subprocessor-lists-than-openai-ai-vendors-across-6692-3akb).

## Cite

SpecStream (2026). SaaS AI subprocessors and trust center graph 2026. https://github.com/Specstreamai/saas-ai-subprocessor-study-2026

## Licence

Code MIT. Data CC BY 4.0, with attribution to SpecStream and a link to [specstream.ai/data/subprocessors](https://specstream.ai/data/subprocessors).
