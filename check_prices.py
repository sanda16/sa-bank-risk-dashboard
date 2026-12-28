# 1. Import pandas and Path (from pathlib)
import pandas as pd
from pathlib import Path

# 2. Store the path to data/Standard_Bank.csv
file_path =  Path('data/Standard_Bank.csv')

# 3. Load the CSV, using Date as the index and reading it as dates
data = pd.read_csv(file_path,
                   index_col='Date',
                   parse_dates=True)

# 4. Add a Close_Rand column (cents to rand)
data['Close_Rand'] = data['Close'] / 100

# 5. Print the number of rows, and the first and last dates
print(f'Number of rows: {len(data)}')
print(f'First date: {data.index.min()}')
print(f'Last date: {data.index.max()}')

# 6. Print the number of missing values in each column
print(f'Total missing values:\n{data.isna().sum()}')

# 7. Find the rows where Close is below Low or above High
bad_rows = data[(data['Close'] < data['Low']) | (data['Close'] > data['High'])]


# 8. Print how many there are, then show them
print(f'Total of bad rows: {len(bad_rows)}')
print('Bad rows:')
print(bad_rows)