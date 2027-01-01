import pandas as pd
# data clearning

#fixing and removing incomplete data

df = pd.read_json("pokemon.json")

# handle missing data (dropna method)

df[["type1", "type2"]] = pd.DataFrame(df["type"].tolist(), index=df.index)
df = df.fillna({"type2": "None"})

df = df.drop(columns=["type"])
df = df.dropna(subset=["type2"])
print(df.to_string())

# remove duplicates:
df = df.drop_duplicates()