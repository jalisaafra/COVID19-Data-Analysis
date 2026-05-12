import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------------
# Page Title
# -----------------------------------

st.title("COVID-19 Data Analysis Dashboard")

# -----------------------------------
# Load Dataset
# -----------------------------------

df = pd.read_csv("owid-covid-data.csv")

# Convert date column
df['date'] = pd.to_datetime(df['date'])

# -----------------------------------
# Sidebar
# -----------------------------------

st.sidebar.header("Select Country")

country = st.sidebar.selectbox(
    "Choose Country",
    sorted(df['location'].dropna().unique())
)

# -----------------------------------
# Filter Data
# -----------------------------------

data = df[df['location'] == country]

# -----------------------------------
# Show Data
# -----------------------------------

st.subheader(f"{country} COVID Data")

st.write(data.head())

# -----------------------------------
# Total Cases Chart
# -----------------------------------

fig1 = px.line(
    data,
    x='date',
    y='total_cases',
    title=f"{country} Total COVID Cases"
)

st.plotly_chart(fig1)

# -----------------------------------
# Daily Cases Chart
# -----------------------------------

fig2 = px.line(
    data,
    x='date',
    y='new_cases',
    title=f"{country} Daily COVID Cases"
)

st.plotly_chart(fig2)

# -----------------------------------
# Vaccination Chart
# -----------------------------------

fig3 = px.line(
    data,
    x='date',
    y='total_vaccinations',
    title=f"{country} Vaccination Trend"
)

st.plotly_chart(fig3)

# -----------------------------------
# Statistics
# -----------------------------------

st.subheader("Statistics")

latest_cases = data['total_cases'].max()
latest_deaths = data['total_deaths'].max()
latest_vaccinations = data['total_vaccinations'].max()

st.write("Total Cases:", latest_cases)
st.write("Total Deaths:", latest_deaths)
st.write("Total Vaccinations:", latest_vaccinations)