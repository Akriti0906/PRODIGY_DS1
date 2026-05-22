import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(
    "API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv",
    skiprows=4
)

# Select year
year = '2024'

# Keep only valid country codes
population = df[
    df['Country Code'].str.match(r'^[A-Z]{3}$', na=False)
][['Country Name', 'Country Code', year]].dropna()

# Remove regions and groups
population = population[
    ~population['Country Name'].str.contains(
        'OECD|Euro|North America|Latin America|Caribbean|situations|income|IDA|IBRD|World|states|dividend|countries|Pacific|Europe|Asia|Africa',
        case=False,
        na=False
    )
]

# Get top 10 countries
top10 = population.sort_values(
    by=year,
    ascending=False
).head(10)

# Create figure
plt.figure(figsize=(12,6))

# Create bar chart
sns.barplot(
    data=top10,
    x=year,
    y='Country Name'
)

# Titles and labels
plt.title("Top 10 Countries by Population (2024)")
plt.xlabel("Population")
plt.ylabel("Country")

# Save chart
plt.savefig("population_chart.png")

# Show chart
plt.show()