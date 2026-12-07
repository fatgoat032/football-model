import pandas as pd 

df = pd.read_csv("data/E_2223.csv")
print(df[["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG"]].head())
print(df.shape)