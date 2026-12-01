import pandas as pd 

df = pd.read_csv('inputs/2026/day01.txt', names=["ids"])

counts = df['ids'].value_counts().reset_index()

most_common = counts.head(3)
least_common = counts.tail(3)

print(f"Result 1: {most_common['ids'].product()}")
print(f"Result 2: {least_common['ids'].product()}")