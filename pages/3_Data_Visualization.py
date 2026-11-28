import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

st.set_page_config(page_title="IPL Data Visualization", page_icon="📈", layout="wide")

if not st.session_state.get("logged_in", False):
    st.warning("Please login from the Home page first.")
    st.stop()

st.title("📈 IPL Data Visualization")

@st.cache_data
def load_data():
    return pd.read_csv("IPL_Matches_Data_2008_2026.csv")

df = load_data()

st.header("1. Matches Played by Teams")

team_matches = pd.concat([df["team1"], df["team2"]]).value_counts().reset_index()
team_matches.columns = ["Team", "Matches"]

fig1 = px.bar(team_matches, x="Team", y="count" if "count" in team_matches.columns else "Matches",
              title="Matches Played by Each Team")

st.plotly_chart(fig1, use_container_width=True)

st.header("2. Match Results by Team")

wins = df["winner"].value_counts().reset_index()
wins.columns = ["Team", "Wins"]

fig2 = px.bar(wins, x="Team", y="Wins", title="Total Wins by Each Team")
st.plotly_chart(fig2, use_container_width=True)

st.header("3. Toss Decisions")

toss_data = df["toss_decision"].value_counts().reset_index()
toss_data.columns = ["Decision", "Count"]

fig3 = px.pie(toss_data, names="Decision", values="Count",
              title="Toss Decisions Distribution")
st.plotly_chart(fig3, use_container_width=True)

st.header("4. Match Score Distribution")

score_data = pd.concat([df["team1_runs"], df["team2_runs"]]).dropna()

fig4 = px.histogram(x=score_data, nbins=30,
                    title="Distribution of Team Scores",
                    labels={"x": "Runs", "y": "Number of Innings"})
st.plotly_chart(fig4, use_container_width=True)

st.header("5. Runs Comparison")

fig5 = px.scatter(df, x="team1_runs", y="team2_runs",
                  title="Team 1 Runs vs Team 2 Runs",
                  labels={"team1_runs": "Team 1 Runs", "team2_runs": "Team 2 Runs"})
st.plotly_chart(fig5, use_container_width=True)

st.header("6. Matches Over Time")

date_df = df.copy()
date_df["date"] = pd.to_datetime(date_df["date"], dayfirst=True, errors="coerce")
yearly_matches = date_df.dropna(subset=["date"]).groupby(date_df["date"].dt.year).size().reset_index(name="Matches")
yearly_matches.columns = ["Year", "Matches"]

fig6 = px.line(yearly_matches, x="Year", y="Matches",
               title="IPL Matches Played Each Year", markers=True)
st.plotly_chart(fig6, use_container_width=True)

st.success("All visualizations created successfully!")