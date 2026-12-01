import streamlit as st
from analyzer import analyzer
import sqlite3

st.title("Music Analyzer")

con = sqlite3.connect("data.db")

analyze = analyzer(con)

bar_by_name = st.plotly_chart(analyze.bar_by_track())

bar_by_artist = st.plotly_chart(analyze.bar_by_artist())