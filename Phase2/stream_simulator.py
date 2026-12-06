import pandas as pd
import time

df = pd.read_csv("Phase2_Dataset.csv")

# Stop the stream at any time with Ctrl+C.
for _, row in df.iterrows():
    print(row.to_dict())
    time.sleep(0.5)
