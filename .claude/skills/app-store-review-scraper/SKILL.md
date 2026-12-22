---
name: app-store-review-scraper
description: "Export an iOS app's public App Store reviews, every country merged, to Excel and CSV with Roastmyapp's own script (Apple's public feed, no key, up to the 500 newest reviews per country). Use for competitor research and before customer voice mining. Trigger on: scrape App Store reviews, export App Store reviews, download reviews, competitor reviews, review export, reviews to Excel, reviews to CSV, App Store review scraper, get the reviews of <app>."
---

# App Store review scraper

A thin skill: it runs `scripts/fetch.mjs` (core `scripts/app-reviews.mjs`, the same code as Roastmyapp's free tool at
https://www.roastmyapp.co/app-store-review-scraper-voice-of-customer).

## What it gets

- Apple's public reviews feed, every App Store country (about 155), merged and de-duplicated, newest first.
- At most the **500 newest written reviews per country** (page 11 of the feed answers 400). Stars given without a written
  review are not in it. Big apps therefore give their newest reviews, not all of them: say so wherever the file is used.
- Columns: `date, country, stars, title, review, app_version, votes_helpful, votes_total`. No reviewer names.
- Files: `<app>-<id>-app-store-reviews-<date>.csv` and `.xlsx` (tabs Reviews and Counts).
- iOS only. Google Play is not covered.

## Steps

1. **Collect the links.** One App Store URL (or bare app id) per app.
2. **Check the network.** The machine must reach `itunes.apple.com` (and `apps.apple.com` for lookups). If the script
   prints "Apple's feed is not reachable", stop and say so.
3. **Run, one app at a time** (gentle on Apple), from the repo root:
   ```bash
   node .claude/skills/app-store-review-scraper/scripts/fetch.mjs "<App Store URL>" --out research/app-store-reviews
   ```
   Behind a proxy, prefix `NODE_USE_ENV_PROXY=1`. `--countries us,gb` limits the countries. A run takes 1-2 minutes for a
   big app. A country Apple did not answer is named at the end: run again later to fill it in.
4. **Report** per app: reviews, countries, stars split, missed countries, the file paths.
5. **Offer the next step:** a full `customer-voice-mining` worksheet per app, with the review file as input.

## Rules

- Public data only, for research. No reviewer names in any output.
- Quotes taken from the files stay verbatim (typos kept) with stars, country and month.
