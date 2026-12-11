import pandas as pd

df = pd.DataFrame({
    'id': [1, 2, 3, 4],
    'amount': [10_000, 12_000, 5_000, 7_000],
    'exp': [3, 5, 2, 2]
})

print(df)