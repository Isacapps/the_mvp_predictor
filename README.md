# NBA MVP predictor

Which player statistics set MVP candidates apart?
This group project collects NBA data from the web and brings them together in a Power BI dashboard to compare players and teams.

The repository covers data collection, cleaning and visualisation. A model to predict the MVP was the original goal and is not included here.

## Data

| Data | Source |
|---|---|
| Per-game and advanced player statistics, 2010-2025 | Basketball Reference (web scraping) |
| Player salaries, 2010-2025 | ESPN (web scraping) |
| Players' personal data (height, weight, country, date of birth) | NBA website (Selenium) |
| Box scores, standings, shot charts, season totals | NBA.com, through `nba_api` |

## Dashboard

`NBA_viz.pbix` (open with Power BI Desktop) has six main pages: NBA teams, player statistics, shot charts, player nationality, statistics by role, and team statistics.

## Files

- `scrape_data/`: web scraping of statistics, salaries and players' personal data
- `get_data/`: data from the NBA API
- `process_folder_and_files/`: cleaning, such as adding the season to each file
- `data/`: collected data (CSV)
- `NBA_viz.pbix`: Power BI dashboard

**Tools:** Python (pandas, BeautifulSoup, Selenium, nba_api), Power BI

## Authors

Isabella Cappiello, Carl-Dimitri Fogue, Célestin Lig

**My part (Isabella):** the scraper of players' personal data, [`scrape_players_personal_data.ipynb`](scrape_data/scrape_players_personal_data.ipynb).

*Fork of the [original repository](https://github.com/akacarlll/the_mvp_predictor) by Carl-Dimitri Fogue, with this README in English and my scraping notebook added.*
