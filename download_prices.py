# 1. Import yfinance and Path (from pathlib)
import yfinance as yf
from pathlib import Path

# 2. Create the data folder if it does not exist
report_folder = Path('data')

if not report_folder.exists():
    report_folder.mkdir()

# 3. Download 5 years of daily prices for SBK.JO
std_bank = yf.download(
    "SBK.JO",
    period="5y",
    interval="1d",
    auto_adjust=True,
    multi_level_index=False
)

# 4. Stop with a clear message if the table is empty
if std_bank.empty:
    raise SystemExit("No Standard Bank data!")

# 5. Save the prices to data/sbk_prices.csv
std_bank.to_csv(report_folder / "Standard_Bank.csv")

# 6. Print the first and last five rows
print(std_bank.head())
print('...')
print(std_bank.tail())