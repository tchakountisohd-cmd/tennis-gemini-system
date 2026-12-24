
name: Refresh tennis data

on:
  workflow_dispatch:
  schedule:
    - cron: "17 * * * *"

permissions:
  contents: write

jobs:
  refresh:
    runs-on: ubuntu-latest

    steps:
      - name: Check out repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Fetch live matches
        env:
          LIVETENNISAPI_KEY: ${{ secrets.LIVETENNISAPI_KEY }}
          RUN_STATUS: live
        run: python fetch_tennis.py

      - name: Fetch upcoming matches
        env:
          LIVETENNISAPI_KEY: ${{ secrets.LIVETENNISAPI_KEY }}
          RUN_STATUS: upcoming
        run: python fetch_tennis.py

      - name: Save updated data
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add data/
          git diff --cached --quiet || git commit -m "Refresh tennis data"
          git push
