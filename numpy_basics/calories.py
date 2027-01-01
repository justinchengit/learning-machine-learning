import pandas as pd

# dataframes

data = {"Name": ["spongebob", "patrick", "squidward"], 
        "age": [30,35,50]}

df = pd.DataFrame(data, index=["employee1", "employee2", "employee3"])

print(df.loc["employee1"]) # set the index
print(df)

# add a new row (create each frame, then add it)
new_row = pd.DataFrame([{"Name": "Sandy", "Age": 28, "Job": "Engineer"}], index = ["employee4"])
df = pd.concat([df, new_row])

print(df)



