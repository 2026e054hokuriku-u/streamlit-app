import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.title("App")

df = pd.read_csv("cleaned_data.csv")

df["pop_score"] = df["name"].str.len() * np.log1p(df["text1"].str.len())
df["price_dummy"] = df["text2"].str.len()

score_limit = st.sidebar.slider("Score", 0.0, float(df["pop_score"].max()), 0.0)
df_filtered = df[df["pop_score"] >= score_limit]

fig = px.scatter(
    df_filtered,
    x="pop_score",
    y="price_dummy",
    hover_data=["name"]
)
st.plotly_chart(fig)