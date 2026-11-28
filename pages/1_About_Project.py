import streamlit as st

st.set_page_config(page_title="About IPL Project", page_icon="🏏", layout="wide")

if not st.session_state.get("logged_in", False):
    st.warning("Please login from the Home page first.")
    st.stop()

st.title("🏏 About IPL Data Analysis Project")

st.write("""
The Indian Premier League (IPL) is a professional T20 cricket league.
This project analyses IPL match data from 2008 to 2026 using Python,
Pandas and Streamlit.
""")

st.header("📊 Dataset Description")

st.write("""
The dataset contains IPL match information, including:
- Match dates and venues
- Participating teams
- Toss winners and decisions
- Team scores and wickets
- Match winners
- Player of the Match awards
""")

st.header("🎯 Project Objectives")

st.write("""
1. Analyse IPL match records.
2. Identify the most successful teams.
3. Study toss decisions and match results.
4. Calculate match scores and winning statistics.
5. Create interactive charts and visualizations.
""")

st.header("🛠️ Technologies Used")

st.write("""
- Python
- Pandas
- Streamlit
- Matplotlib
- Plotly
""")

st.success("About Project page loaded successfully!")