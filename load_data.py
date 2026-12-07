from pathlib import Path
import pandas as pd

files = sorted(Path("data").glob("E_*.csv"))
mylist = []

for file in files:
    df = pd.read_csv(file)
    df = df[["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]]
    df["Season"] = file.stem[2:]
    mylist.append(df)

merged = pd.concat(mylist, ignore_index=True)   
merged["Date"] = pd.to_datetime(merged["Date"], dayfirst=True)
merged = merged.sort_values("Date").reset_index(drop=True)
avg_home_goals = merged.groupby("Season")["FTHG"].mean()
avg_away_goals = merged.groupby("Season")["FTAG"].mean()
avg_home_advantage = avg_home_goals - avg_away_goals
print(avg_home_advantage)