# Formula 1 Results Scraper (Scrapy)

A web scraper that collects Formula 1 race results from Wikipedia and stores them as CSV files, one per Grand Prix.

This was a **second-year university project** for the Data Acquisition course of the Bachelor's Degree in IMAT at ICAI (Universidad Pontificia Comillas). I built it mainly to learn how to work with **Scrapy**: how spiders, requests and callbacks fit together, how to follow links across pages, and how to combine Scrapy with pandas to parse HTML tables.

## What it does

The spider scrapes the Formula One World Championship pages on Wikipedia for the 2019 to 2024 seasons. For each season it:

1. Starts on the season's Wikipedia page (for example, `2021_Formula_One_World_Championship`).
2. Finds every "Report" link, which points to the article for an individual Grand Prix, and reads the name of the race from the same table row.
3. Follows each link and, on the race page, uses `pandas.read_html` to locate the results table (the one containing the `Laps` / `Grid` columns).
4. Cleans the table (removing trailing "Fastest lap" / "Source" rows) and saves it as a CSV named after the Grand Prix, inside a folder for that year.

The scraping logic lives in `f1_scraper/spiders/formula1_spider.py`. The rest of the files are the standard Scrapy project layout; items and pipelines are left with their default (empty) definitions, since parsing and saving are done directly in the spider.

## Data source

All data comes from Wikipedia, which is licensed under CC BY-SA. This project is for educational purposes.

## Requirements

- Python 3.10 or higher
- Dependencies:

```bash
pip install -r requirements.txt
```

## How to run

From the project root (the folder containing `scrapy.cfg`), you can run it in two ways:

```bash
# Option 1: via the helper script
python main.py

# Option 2: with the Scrapy command line
scrapy crawl formula1_spider
```

The spider creates one folder per season and writes a CSV per race inside it:

```
2019/Spanish_Grand_Prix.csv
2019/Monaco_Grand_Prix.csv
2020/...
...
2024/...
```

A set of already-scraped CSVs (seasons 2019 to 2024) is included as an example of the output; running the spider again regenerates them.

## Project structure

```
.
├── main.py                     # Runs the spider with a CrawlerProcess
├── scrapy.cfg                  # Scrapy project configuration
├── f1_scraper
│   ├── spiders
│   │   └── formula1_spider.py  # The spider: crawling and parsing logic
│   ├── items.py                # Item definitions (unused, default)
│   ├── pipelines.py            # Item pipelines (unused, default)
│   ├── middlewares.py          # Default middlewares
│   └── settings.py             # Scrapy settings
├── 2019/ ... 2024/             # Scraped results, one CSV per Grand Prix
└── requirements.txt
```

## Author

Second-year course project by Guillermo Ruiz de Azúa, Bachelor's Degree in IMAT, ICAI (Universidad Pontificia Comillas).
