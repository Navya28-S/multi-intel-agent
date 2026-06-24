import streamlit as st
import json
import pandas as pd

st.title("Market Intelligence Dashboard")

with open("market_report.json", "r", encoding="utf-8") as file:
    data = json.load(file)

st.metric("Total Themes", data["total_themes"])
st.metric("Total Posts", data["total_posts"])

rows = []

for theme in data["themes"]:

    rows.append({
        "Theme": theme["theme"],
        "Posts": theme["post_count"],
        "Trend Score": theme["trend_score"],
        "Sentiment": theme["sentiment"]
    })

df = pd.DataFrame(rows)

st.subheader("Themes")

st.dataframe(df)

st.subheader("Posts per Theme")

st.bar_chart(
    df.set_index("Theme")["Posts"]
)