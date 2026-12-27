# Video Game Sales Analysis

## About the Project

This project analyzes video game sales using Python, Pandas, and NumPy.
It focuses on data cleaning, numerical calculations, and understanding
sales differences between game genres and regions.

## Dataset

Dataset name: Video Games Sales

Original size: 16,598 rows and 11 columns.

Creator: Gregory Smith (2022).

Dataset source:
https://doi.org/10.5281/zenodo.5898311

Publisher: Zenodo.

License: Creative Commons Attribution 4.0 International (CC BY 4.0).
https://creativecommons.org/licenses/by/4.0/

All sales values are measured in millions.

The original dataset was modified for this project.
Rows with missing release years were removed, and the remaining
missing Publisher values were replaced with "Unknown".
See the Data Cleaning section for details.

## Reproducibility

Git is used to track project changes through commits and branches.
This makes it easier to review the work and return to earlier versions.

Pandas organizes the data into rows and columns using DataFrames.
It makes cleaning, filtering, and grouping the data easier.

NumPy is used for numerical calculations with arrays.
Vectorized operations help perform calculations on many values
without writing a loop for every row.

A virtual environment keeps the project libraries separate
from other Python projects. The requirements.txt file records
the library versions needed to run the project.

## Data Cleaning

The original dataset contains 16,598 rows and 11 columns.

The Year column had 271 missing values.
These rows were removed because their release year was unknown.

The original dataset had 58 missing Publisher values.
After removing rows with missing years, 36 missing Publisher
values remained. These were replaced with "Unknown".

The dataset was also checked for duplicate rows, extra spaces
in text columns, and negative sales values.
No issues were found in these checks.

After cleaning, the dataset contains 16,327 rows and 11 columns.

## How to Run

1. Create a virtual environment:

   python3 -m venv .venv

2. Activate it:

   source .venv/bin/activate

3. Install the required libraries:

   python -m pip install -r requirements.txt

4. Run the analysis:

   python analysis.py

## Project Outputs

The project creates two CSV files:

- results/vgsales_cleaned.csv
- results/summary.csv

The first file contains the cleaned dataset.
The second file contains average and maximum global sales
grouped by game genre.

## Findings

Platform games had the highest average global sales
among genres, while Adventure games had the lowest average.

Wii Sports had the highest global sales in the dataset,
with 82.74 million.

The summary table makes it easier to compare average and
maximum sales across different game genres.

The European sales Z-score shows how each game's European
sales compare with the average.

## Limitations

The dataset includes games with reported sales greater than 100,000 copies. Therefore, games below this sales threshold are not represented.

