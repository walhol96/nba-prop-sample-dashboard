# streamlit_app_ready.py
import streamlit as st
import pandas as pd

st.set_page_config(page_title="NBA Prop Dashboard", layout="wide")
st.title("📊 NBA Prop Analytics Dashboard (Sample Data)")

# Sample player stats
player_stats = pd.DataFrame([
    {"player_name": "Shai Gilgeous-Alexander", "points": 33, "assists": 4, "rebounds": 5, "minutes": 35},
    {"player_name": "Luka Doncic", "points": 28, "assists": 9, "rebounds": 7, "minutes": 36},
    {"player_name": "LeBron James", "points": 30, "assists": 8, "rebounds": 7, "minutes": 34},
    {"player_name": "Kevin Durant", "points": 31, "assists": 5, "rebounds": 8, "minutes": 33},
])

# Sample prop lines
prop_lines = pd.DataFrame([
    {"player_name": "Shai Gilgeous-Alexander", "prop_type": "points", "line": 31.5},
    {"player_name": "Luka Doncic", "prop_type": "assists", "line": 7.5},
    {"player_name": "LeBron James", "prop_type": "points", "line": 29.5},
    {"player_name": "Kevin Durant", "prop_type": "points", "line": 30.5},
])

st.subheader("Player Stats")
st.dataframe(player_stats)

st.subheader("Sample Prop Lines")
st.dataframe(prop_lines)

# Simple EV-like metric (for demonstration)
st.subheader("Sample Over/Under Analysis")
merged = pd.merge(player_stats, prop_lines, on="player_name")
merged["over_line?"] = merged.apply(lambda row: row["points"] >= row["line"] if row["prop_type"]=="points" else row["assists"] >= row["line"], axis=1)
st.dataframe(merged)
