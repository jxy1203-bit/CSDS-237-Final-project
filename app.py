import streamlit as st
from analyzer import analyzer
import sqlite3

from import_manager import import_json, import_api


st.title("Music Analyzer")

con = sqlite3.connect("data.db")

col1, col2 = st.columns([5, 1], vertical_alignment="bottom")

import_method = col1.selectbox("Import your music history", ["Upload a file", "Import from Spotify"])

import_button = col2.button("Import")

@st.dialog("Cast your vote")
def importer(method):
    if method == "Upload a file":
        jsons = st.file_uploader(label="Upload your music history", type=".json", accept_multiple_files=True)
    #elif method == "Import from Spotify":

    if st.button("Confirm"):
        print("test")
        import_json(jsons)


if import_button:
    importer(import_method)

if con.execute("""SELECT name
                FROM sqlite_master
                WHERE type='table'
                """):

    analyze = analyzer(con)

    bar_by_name = st.plotly_chart(analyze.bar_by_track())

    bar_by_artist = st.plotly_chart(analyze.bar_by_artist())
