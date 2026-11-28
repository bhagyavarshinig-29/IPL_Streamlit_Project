import streamlit as st
import pandas as pd

st.set_page_config(page_title="IPL Data Analysis", page_icon="📊", layout="wide")

if not st.session_state.get("logged_in", False):
    st.warning("Please login from the Home page first.")
    st.stop()

st.title("📊 IPL Data Analysis")

@st.cache_data
def load_data():
    return pd.read_csv("IPL_Matches_Data_2008_2026.csv")

df = load_data()

st.header("Dataset Overview")

st.write("Dataset Preview")
st.dataframe(df.head(10), use_container_width=True)

st.subheader("Dataset Information")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Matches", len(df))

with col2:
    st.metric("Total Columns", len(df.columns))

col1, col2 = st.columns(2)

with col1:
    st.write("Number of Rows:", df.shape[0])

with col2:
    st.write("Number of Columns:", df.shape[1])

st.subheader("Missing Values")

missing_values = df.isnull().sum().reset_index()
missing_values.columns = ["Column", "Missing Values"]
st.dataframe(missing_values, use_container_width=True)

st.header("🔍 Filter IPL Matches")

col1, col2 = st.columns(2)

with col1:
    seasons = sorted(df["season"].dropna().astype(str).unique())
    selected_season = st.selectbox("Select Season", ["All Seasons"] + seasons)

with col2:
    teams = sorted(set(df["team1"].dropna().unique()) | set(df["team2"].dropna().unique()))
    selected_team = st.selectbox("Select Team", ["All Teams"] + teams)

filtered_df = df.copy()

if selected_season != "All Seasons":
    filtered_df = filtered_df[filtered_df["season"].astype(str) == selected_season]

if selected_team != "All Teams":
    filtered_df = filtered_df[
        (filtered_df["team1"] == selected_team) |
        (filtered_df["team2"] == selected_team)
    ]

st.write("Filtered Matches:", len(filtered_df))
st.dataframe(filtered_df, use_container_width=True)

st.header("📈 IPL Match Statistics")

team1_runs = pd.to_numeric(filtered_df["team1_runs"], errors="coerce").fillna(0)
team2_runs = pd.to_numeric(filtered_df["team2_runs"], errors="coerce").fillna(0)

team1_wickets = pd.to_numeric(filtered_df["team1_wickets"], errors="coerce").fillna(0)
team2_wickets = pd.to_numeric(filtered_df["team2_wickets"], errors="coerce").fillna(0)

match_runs = team1_runs + team2_runs
total_runs = match_runs.sum()
average_runs = match_runs.mean() if len(match_runs) > 0 else 0
highest_score = match_runs.max() if len(match_runs) > 0 else 0
total_wickets = team1_wickets.sum() + team2_wickets.sum()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Runs", f"{total_runs:,.0f}")

with col2:
    st.metric("Average Match Runs", f"{average_runs:.2f}")

with col3:
    st.metric("Highest Combined Score", f"{highest_score:,.0f}")

with col4:
    st.metric("Total Wickets", f"{total_wickets:,.0f}")

st.success("Data Analysis completed successfully!")