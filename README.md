# Free tennis data collector for Gemini

This project collects live OR upcoming tennis match snapshots from the free tier of Live Tennis API and stores the JSON in this GitHub repository. Gemini can then analyze the latest JSON you provide to it.

## What is free, and what is not included

- Live Tennis API free tier: current live/upcoming matches, scores, fixtures and player profiles; published limit is 100 requests/day and 30/minute.
- This workflow runs once per hour (24 calls/day) and fetches the live scoreboard by default.
- Historical results, full H2H, rankings tables, injury/stoppage feeds, detailed live statistics and point-by-point feeds are not guaranteed on the free plan.
- Gemini API has a free tier for eligible models/regions, subject to quotas. You can also paste the JSON into the regular Gemini app without using an API key.
- SofaScore and Tennis Explorer are not scraped. Use their websites manually to cross-check; automated extraction may violate site terms or break.

## Setup

1. Create a free account and API key at https://livetennisapi.com/subscribe/free
2. Create a GitHub repository and upload these project files.
3. In GitHub, open **Settings → Secrets and variables → Actions → New repository secret**.
4. Name the secret `LIVETENNISAPI_KEY` and paste your API key.
5. Open **Actions → Refresh tennis data → Run workflow**. Choose `live` or `upcoming`.
6. The scheduled workflow will refresh the live scoreboard hourly. To fetch upcoming fixtures, manually run the workflow and choose `upcoming`.

## Give the data to Gemini

Open `data/live.json` (or `data/upcoming.json`) in your repository, copy its contents, then paste it into Gemini together with the text in `gemini_instructions.txt` and your question.

Example:
"Using the attached latest tennis JSON and the instructions, analyze [Player A] vs [Player B]. Separate verified facts from assumptions and list missing data."

## Optional Gemini API automation

You can add a Gemini API key and a separate workflow step later, but this starter deliberately avoids storing or transmitting your tennis data to a model automatically. It keeps the first setup simpler and avoids surprise usage. Never commit API keys to source files.

## Quota and troubleshooting

- The hourly schedule uses about 24 API requests per day.
- GitHub scheduled workflows can be delayed and are not guaranteed to run at an exact minute.
- A 403 response usually means a key, account verification, plan entitlement or quota issue.
- If no matches are live, an empty live list is normal.
- Check the provider's current documentation and terms before expanding polling frequency.
