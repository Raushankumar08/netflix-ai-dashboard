import pandas as pd
from ai_insights import generate_dataset_summary

df = pd.read_csv("data/netflix_cleaned.csv")

result = generate_dataset_summary(df)

print(result)