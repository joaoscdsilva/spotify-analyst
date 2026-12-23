# This script loads the csv that has the combined data from the json files.
# It replaces the csv with a cleaner version of it, without unncessary rows and collumns.


from pathlib import Path
import pandas as pd


file = Path(__file__).parent / "data" / "processed" / "processed.csv"
df = pd.read_csv(file)
print(df.head())