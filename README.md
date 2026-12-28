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

## Tools and Reproducibility

- **Pandas:** Used to organize and process tabular data. It makes data cleaning, filtering, and grouping easier.
- **NumPy:** Used for fast numerical calculations and vectorized operations.
- **Git:** Keeps a history of project changes, making it possible to track changes and return to earlier versions.
- **Virtual environment:** Keeps project libraries separate and helps avoid differences between project dependencies.

These tools help make the analysis easier to repeat and maintain.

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

## Analysis Questions

**Question 1: Which game genre has the highest and lowest average global sales?**

The Platform genre has the highest average global sales, at approximately 0.947 million, while Adventure has the lowest average, at approximately 0.184 million.

**Question 2: Which game has the highest global sales?**

Wii Sports has the highest global sales, with 82.74 million.

**Question 3: Which Action games have global sales greater than 1 million?**

Pandas filtering is used to select Action games with global sales above 1 million. This helps examine successful games within the Action genre.

## Limitations

The dataset includes games with reported sales greater than 100,000 copies. Therefore, games below this sales threshold are not represented.

## AI Assistance

AI assistance was used for guidance, code explanations, and documentation improvements. The project was reviewed and tested by the student.