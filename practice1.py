import pandas as pd

# 1. Create a DataFrame with the following data:
data = {
    "year": [2020, 2021, 2022, 2023, 2024],
    "gdp": [2.8, 3.1, 3.5, 3.9, 4.2],
    "inflation": [5.1, 5.8, 6.4, 5.6, 4.9]
}

df = pd.DataFrame(data)

print(df)