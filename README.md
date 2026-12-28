# Video Game Sales Analysis

## About the Project

This project analyzes video game sales using Python, Pandas, and NumPy. It focuses on data cleaning, numerical calculations, and understanding sales differences between game genres and regions.

## Dataset

- Dataset name: Video Game Sales
- Original size: 16,598 rows and 11 columns
- Creator: Gregory Smith (2022)
- Source: https://doi.org/10.5281/zenodo.5898311
- License: Creative Commons Attribution 4.0 International (CC BY 4.0)

All sales values are measured in millions.

## Data Cleaning

The original dataset contains 16,598 rows and 11 columns.

- The Year column had 271 missing values. These rows were removed because their release year was unknown.
- The Publisher column had 58 missing values originally. After removing rows with missing years, 36 missing values remained. These were replaced with "Unknown".
- The dataset was checked for duplicate rows, extra spaces in text columns, and negative sales values. No issues were found.

After cleaning, the dataset contains 16,327 rows and 11 columns, with no missing values.

## Tools and Reproducibility

- **Pandas:** Used to load, clean, filter, and group the dataset.
- **NumPy:** Used for numerical calculations and statistical operations.
- **Git:** Used to track project changes through commits and branches.
- **Virtual environment:** Keeps the required Python libraries separate from other projects.

## How to Run

1. Create a virtual environment:

   `python3 -m venv .venv`

2. Activate it:

   `source .venv/bin/activate`

3. Install the required libraries:

   `python -m pip install -r requirements.txt`

4. Run the analysis:

   `python analysis.py`

## Project Outputs

The project creates two CSV files:

- `results/vgsales_cleaned.csv`: Contains the cleaned dataset.
- `results/summary.csv`: Contains average and maximum global sales grouped by game genre.

## Findings

The Platform genre had the highest average global sales, while the Adventure genre had the lowest average.

Wii Sports had the highest global sales in the dataset, with 82.74 million.

The European sales Z-score shows how each game's European sales compare with the average.

## Limitations

The dataset includes games with reported sales greater than 100,000 copies. Therefore, games below this sales threshold are not represented.

## AI Assistance

AI assistance was used for guidance, code explanations, and documentation improvements. The project was reviewed and tested by the student.