import pandas as pd

df = pd.read_csv("industry.csv", index_col="Industry")
print(df.to_string())

