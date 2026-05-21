import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(
    "API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv",
    skiprows=4
)

year='2024'

# Remove non-country groups
exclude = ['WLD','IDA','IBD','INX']

population = df[
    (df['Country Code'].str.len() == 3)
][['Country Name', 'Country Code', year]].dropna()

population = population[
    ~population['Country Code'].str.contains('|'.join(exclude), na=False)
]

# Top 10 real countries
top10 = population.sort_values(
    by=year,
    ascending=False
).head(10)

plt.figure(figsize=(12,6))

sns.barplot(
    data=top10,
    x=year,
    y='Country Name'
)

plt.title("Top 10 Countries by Population (2024)")
plt.xlabel("Population")
plt.ylabel("Country")
plt.savefig("population_chart.png")
plt.show()