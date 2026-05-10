import pandas as pd

data = [1, 100, 300, 50, 202]

series = pd.Series(data, index=["a", "b", "c", "d", "e"])

print(series[series >= 100])
