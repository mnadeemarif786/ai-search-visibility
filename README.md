# AI Search Visibility: what ChatGPT, Perplexity, Gemini and Google recommend

Open notes on how often AI search engines recommend a brand versus its competitors, which pages they cite, and what that costs to track. All figures below come from real runs on 24 December 2026.

## The test

- 6 CRM questions ("best CRM for small business", "best free CRM", "HubSpot vs Salesforce for small teams"…).
- Asked to 5 engines: ChatGPT, Perplexity, Gemini, Google AI Mode, Google AI Overviews.
- Tracked brand: HubSpot. Competitors: Salesforce, Pipedrive, Zoho CRM, monday.com.
- Plus a repeat test (the same ChatGPT question 3 times) and 10 Google AI Overviews for everyday "best X" questions.

Data was collected with two Apify Actors: [hyperbach/ai-search-answers](https://apify.com/hyperbach/ai-search-answers) and [apify/google-ai-overviews-scraper](https://apify.com/apify/google-ai-overviews-scraper). The prompt sets are in [prompt-sets/](prompt-sets/).

## What we found

**1. The leader is named first, almost every time.**
- HubSpot appeared in 25 of 29 answers.
- It was the first CRM named in 20 of those 25.

**2. Niche questions are where brands disappear.**
- For "best CRM for real estate agents", HubSpot was missing on ChatGPT, Gemini and Google AI Mode.
- Those engines recommended real-estate CRMs such as Follow Up Boss instead.
- Generic questions favour the big brand. Specific ones open the door for specialists.

**3. Answers are stable.**
- Asked the same ChatGPT question 3 times, Klaviyo was named first all 3 times, with the same competitor list.
- When a brand is missing, it tends to stay missing.

**4. AI engines cite a small set of pages again and again.**

Across the 29 CRM answers, the most cited domains were:

| Domain | Answers citing it |
|---|---|
| zapier.com | 10 |
| hubspot.com | 9 |
| youtube.com | 8 |
| forbes.com | 6 |
| zoho.com, reddit.com | 5 each |
| attio.com, fitsmallbusiness.com, technologyadvice.com | 4 each |

The pages cited in answers where hubspot.com was **not** cited are the "citation gap": zapier.com, attio.com, fitsmallbusiness.com, technologyadvice.com, techradar.com, zdnet.com, forbes.com and others. For any brand, that list is the outreach list: the pages worth getting mentioned on.

**5. Google AI Overviews showed up for all 10 everyday "best X" questions we tried.** They averaged about 2,300 characters with 3 to 12 sources each.

## What it costs

| Source | Price per answer |
|---|---|
| ChatGPT / Gemini / Google answers via hyperbach (queued) | $0.010 |
| Perplexity via hyperbach (API) | $0.026 |
| Google AI Overviews via Apify | $0.003 |

The whole test (46 answers) cost about $0.48.

## Make your own citation-gap list

1. Run hyperbach/ai-search-answers with your questions, brand and competitors.
2. Export the dataset as JSON.
3. Run:

```
python scripts/citation_gap.py dataset.json
```

You get the most cited domains, the domains cited where your site is not, and how often each competitor is named.

## About

Made by Arfinity Nexus. We build marketing data tools on Apify: competitor ad monitors for Facebook, Instagram, Google, LinkedIn and Microsoft ads ([our Apify Store page](https://apify.com/muhammadnadeemarif)).

Contact: arfinitynexus@gmail.com
