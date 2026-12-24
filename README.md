# Video Game Sales Analysis

## About the project
This project analyzes video game sales using Python, Pandas, and NumPy.

## Dataset
The dataset is called Video Game Sales. It contains 16,598 rows and 11 columns.

Sales values are measured in millions.

Dataset source: https://zenodo.org/records/5898311

## How to run
1. Create a virtual environment:
   `python3 -m venv .venv`

2. Activate the environment:
   `source .venv/bin/activate`

3. Install the libraries:
   `python -m pip install pandas numpy`

4. Run the analysis:
   `python analysis.py`

## Findings
The dataset contains 16,598 rows and 11 columns before cleaning. The Year column had 271 missing values, and Publisher had 58 missing values. Platform games had the highest average global sales among genres, while Adventure games had the lowest average. Wii Sports had the highest global sales with 82.74 million. One limitation is that the dataset may not represent every video game or every market.

Edited on GitHub to practice fetch and pull.




## Results

The summary table groups games by genre and shows the average and maximum global sales for each genre.

The EU_Sales_Zscore column shows how each game's European sales compare with the average sales. Positive values are above average, while negative values are below average.



The summary table makes it easier to compare game sales by genre. It shows the average and maximum global sales for each genre.


## Limitations

The dataset may not represent every video game or every market.