# Monthly bike rentals

This pipeline turns five daily Capital Bikeshare rental counts into a CSV with one row per calendar month. Each output total covers only the days supplied. The included sample spans January 30 through February 3, 2011.

![Daily CSV enters the container, passes through extract, transform and load, and reaches the mounted output folder.](assets/architecture.svg)

## Run with Docker

From the project directory, build the image once:

```sh
docker build -t bike-etl .
```

Run the sample (PowerShell, Bash or zsh):

```sh
docker run --rm -v "${PWD}/output:/app/output" bike-etl
```

Open `output/monthly_rentals.csv` on the host. Compare it with `expected/monthly_rentals.csv`. Re-running replaces the output file. The sample is included in the image. Docker and access to the base image during the initial build are the only setup requirements.

Run all five automated tests inside the image:

```sh
docker run --rm bike-etl python -m unittest discover -s tests -v
```

## Data processing

- **Extract.** Read the date (`dteday`) and daily rental count (`cnt`) from `data/day_sample.csv`. A missing required column raises an error.
- **Transform.** Parse dates in YYYY-MM-DD format and counts as integers. Skip invalid dates and missing, non-integer or negative counts. Keep zero counts. Group by year and month and add the counts in each group.
- **Load.** Write `year_month,total_rentals` to the mounted folder in chronological order.

## Credits

Data: Hadi Fanaee-T (2013), *Bike Sharing*, UCI Machine Learning Repository. The sample retains two columns from five consecutive records (IDs 30–34) of `day.csv`. Source: https://doi.org/10.24432/C5W894. Data license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Code and tests were drafted with OpenAI ChatGPT for DS 2022 Project 1. The code uses the Python standard library and the Docker workflow from DS 2022 Lab 09. See LICENSE for the code license.
