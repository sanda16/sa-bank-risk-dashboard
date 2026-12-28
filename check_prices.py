# 1. Import pandas and Path
import pandas as pd
from pathlib import Path

# 2. Store the path to the data folder
path = Path('data')

# 3. Create a variable for the first bank's dates, starting as None
first_dates = None
last_dates = None

# 4. Loop through every CSV file in the folder:
#       a. Load the file, with Date as the index
#       b. Count the missing values and the bad rows
#       c. Print the bank name, rows, missing values and bad rows
#       d. Compare its dates with the first bank's dates
for file in path.glob('*.csv'):
    data = pd.read_csv(file, index_col='Date', parse_dates=True)
    missing_values = data.isna().sum().sum()

    bad_rows = data[(data['Close'] < data['Low']) | (data['Close'] > data['High'])]
    print(f'{file.stem}: with {len(data)} rows and {missing_values} missing values\n\nThese are bad rows for  {file.stem}:\n{bad_rows}')

    if first_dates is None:
        first_dates = data.index
    elif not data.index.equals(first_dates):
        print(f'{file.stem} has different times')