# 1. Import yfinance and Path
import yfinance as yf
from pathlib import Path
from pandas import DataFrame

# 2. Create a dictionary of bank names and tickers
banks = {
    'Absa': 'ABG.JO',
    'Capitec': 'CPI.JO',
    'FirstRand': 'FSR.JO',
    'Nedbank': 'NED.JO',
    'Standard Bank': 'SBK.JO'
}

# 3. Create the data folder if it does not exist
file_path = Path('data')

if not file_path.exists():
    file_path.mkdir()

# 4. Loop through the banks:
for bank, tick in banks.items():
    prices: DataFrame | None = yf.download(
        tick,
        period='5y',
        interval='1d',
        auto_adjust=True,
        multi_level_index=False
    )

    if prices.empty:
        print(f'{bank} is empty')
        continue

    prices.to_csv(file_path / f'{bank}.csv')
    print(f'{bank}:\t{len(prices)}')
