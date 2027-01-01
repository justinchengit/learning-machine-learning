import pandas as pd
print(pd.__version__)

import pandas as pd 

data = [100.1, 102.2, 104, 200, 202] # series data

series = pd.Series(data, index=["a", "b","c","d", "e"])

# print(series)
# print(series.loc["a"]) # return value where label is a
# print(series.iloc[2]) # integer location

print(series[series > 200]) # print all which is above 200
