# This script loads the Spotify listening data that can be requested through "spotify.com/account/privacy"
# This contains all the listening data including songs listened, length, podcasts, device, etc.

import json
from pathlib import Path
import pandas as pd

folder = Path(__file__).parent / "data" 
files = list((folder / "raw").glob("*.json"))
data = []

for file in files:
    with file.open(encoding="utf-8") as f:
        data.extend(json.load(f))

df = pd.DataFrame(data)
df.to_csv(folder / "processed" / "processed.csv", index=False)

print(len(files), "json files combined into one csv")
print(len(df), "total rows")

# to do
# if there are no files -> stop the code and print there are no files in the folder, else continue