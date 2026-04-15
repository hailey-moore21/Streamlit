import streamlit as st 
import pandas as pd
import altair as alt

st.title("Handwashing Saves Lives: Deaths During Childbirth Decrease by 79%")

st.write('Hailey Moore, Quinn Davis, Naoh Sarmiento')

st.write("Findings of Dr. Ignaz Semmelweis on handwashing's impact on mortality rates within two maternity clinics.")

df = pd.read_csv('yearly_deaths_by_clinic-1.csv')
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df = df.sort_values("Year")

# Code assisted by ChatGPT
chart = alt.Chart(df, title='Number of Deaths Per Year By Clinic').mark_line(point=True).encode(
    x=alt.X("Year:O", title="Year"),  # 👈 forces exact year labels (no weird increments)
    y=alt.Y("Deaths:Q", title="Deaths"),
    color="Clinic:N",  # 👈 separates the two clinics
    tooltip=["Year", "Clinic", "Deaths"]
)

rule = alt.Chart(pd.DataFrame({"Year": [1847]})).mark_rule(
    color="red",
    size=2
).encode(
    x="Year:O"
)

text = alt.Chart(pd.DataFrame({
    "Year": [1847],
    "label": ["Handwashing Implemented"]
})).mark_text(
    align="left",
    dx=5,
    dy=-100
).encode(
    x="Year:O",
    text="label"
)

chart = chart + rule + text

st.altair_chart(chart, use_container_width=True)

st.write("This dashboard showcases the mortality rate before and after handwashing was implemented in 1847. We are observing two clinics between the years 1841 and 1849. Mortality rates dramatically drop after the introduction of handwashing in both clinics.")