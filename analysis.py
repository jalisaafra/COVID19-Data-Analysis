import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
df = pd.read_csv("owid-covid-data.csv")
print(df.head())
df = df[['location',
         'date',
         'total_cases',
         'new_cases',
         'total_deaths',
         'new_deaths',
         'total_vaccinations',
         'population']]
df = df.dropna()
df['date'] = pd.to_datetime(df['date'])
print(df.info())
india = df[df['location'] == 'India']
print(india.head())
plt.figure(figsize=(12,6))

plt.plot(india['date'],
         india['total_cases'])

plt.title("India COVID Total Cases")
plt.xlabel("Date")
plt.ylabel("Total Cases")

plt.show()
countries = ['India',
             'United States',
             'Brazil']
plt.figure(figsize=(14,7))

for country in countries:

    data = df[df['location'] == country]

    plt.plot(data['date'],
             data['total_cases'],
             label=country)

plt.legend()

plt.title("COVID Country Comparison")

plt.xlabel("Date")
plt.ylabel("Total Cases")

plt.show()
plt.figure(figsize=(12,6))

plt.plot(india['date'],
         india['new_cases'])

plt.title("India Daily COVID Cases")

plt.xlabel("Date")
plt.ylabel("Daily Cases")

plt.show()
plt.figure(figsize=(12,6))

plt.plot(india['date'],
         india['total_vaccinations'])

plt.title("India Vaccination Trend")

plt.xlabel("Date")
plt.ylabel("Vaccinations")

plt.show()
sns.lineplot(
    x='date',
    y='total_cases',
    data=india
)

plt.title("India Total Cases Using Seaborn")

plt.show()
fig = px.line(
    india,
    x='date',
    y='total_cases',
    title='India COVID Trend'
)

fig.show()
plt.savefig("charts/india_cases.png")
latest = df.groupby('location')['total_cases'].max()

print(
    latest.sort_values(
        ascending=False
    ).head(10)
)
df['death_rate'] = (
    df['total_deaths']
    /
    df['total_cases']
) * 100
df['vaccinated_percent'] = (
    df['total_vaccinations']
    /
    df['population']
) * 100
