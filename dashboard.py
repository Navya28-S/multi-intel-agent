import streamlit as st
import json
import pandas as pd

st.title("Market Intelligence Dashboard")

# ---------------- LOAD DATA ----------------
with open("market_report.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# ---------------- METRICS ----------------
st.metric("Total Themes", data["total_themes"])
st.metric("Total Posts", data["total_posts"])

# ---------------- THEMES TABLE ----------------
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
st.dataframe(df, use_container_width=True)

# ---------------- BAR CHART ----------------
st.subheader("Posts per Theme")

st.bar_chart(
    df.set_index("Theme")["Posts"]
)

# ---------------- STARTUP IDEAS SECTION ----------------
st.subheader("Recommended Startup Ideas")

startup_ideas = [
    {
        "Startup Idea": "Smart Travel Planner",
        "Related Theme": "Travel & Tourism",
        "Market Need / Opportunity": "Users want personalized, budget-friendly travel planning.",
        "Potential Impact": "High",
        "Trend Score": "High",
        "Sentiment": "Positive"
    },
    {
        "Startup Idea": "AI Property Price Predictor",
        "Related Theme": "Property & Housing",
        "Market Need / Opportunity": "People need accurate home price predictions.",
        "Potential Impact": "High",
        "Trend Score": "High",
        "Sentiment": "Positive"
    },
    {
        "Startup Idea": "Community Discussion Hub",
        "Related Theme": "General Discussion",
        "Market Need / Opportunity": "Users want niche local community spaces.",
        "Potential Impact": "Medium",
        "Trend Score": "High",
        "Sentiment": "Positive"
    },
    {
        "Startup Idea": "Rental Management System",
        "Related Theme": "Property & Housing",
        "Market Need / Opportunity": "Landlords need easy tenant tracking tools.",
        "Potential Impact": "Medium",
        "Trend Score": "High",
        "Sentiment": "Positive"
    },
    {
        "Startup Idea": "Eco Travel Marketplace",
        "Related Theme": "Travel & Tourism",
        "Market Need / Opportunity": "Growing demand for sustainable travel options.",
        "Potential Impact": "Medium",
        "Trend Score": "Medium",
        "Sentiment": "Positive"
    },
    {
        "Startup Idea": "Local Experience Booking App",
        "Related Theme": "Travel & Tourism",
        "Market Need / Opportunity": "Tourists want unique local experiences.",
        "Potential Impact": "Medium",
        "Trend Score": "High",
        "Sentiment": "Positive"
    }
]

df_ideas = pd.DataFrame(startup_ideas)

st.subheader("Recommended Startup Ideas Table")
st.dataframe(df_ideas, use_container_width=True, hide_index=True)