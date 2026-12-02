import streamlit as st
import sqlite3

from analyzer import analyzer
from import_manager import import_json, import_api
import recommendations


st.title("Music Analyzer")

col1, col2 = st.columns([5, 1], vertical_alignment="bottom")

import_method = col1.selectbox("Import your music history", ["Upload a file", "Import from Spotify"])

import_button = col2.button("Import")

@st.dialog("Import")
def importer(method):
    if method == "Upload a file":
        jsons = st.file_uploader(label="Upload your music history", type=".json", accept_multiple_files=True)
    #elif method == "Import from Spotify":

    if st.button("Confirm"):
        import_json(jsons)
        st.rerun()


if import_button:
    importer(import_method)

con = sqlite3.connect("data.db")


con.execute("""
        CREATE TABLE IF NOT EXISTS history (
            platform TEXT,
            ms_played INTEGER,
            master_metadata_track_name TEXT,
            master_metadata_album_artist_name TEXT,
            master_metadata_album_album_name TEXT,
            spotify_track_uri TEXT,
            reason_start TEXT,
            reason_end TEXT,
            shuffle BOOLEAN,
            skipped BOOLEAN
        )
        """)


if con.execute("""SELECT name
                FROM sqlite_master
                WHERE type='table'
                """):

    analyze = analyzer(con)

    bar_by_name = st.plotly_chart(analyze.bar_by_track())

    bar_by_artist = st.plotly_chart(analyze.bar_by_artist())


get_recommend = st.button("Get recommendation!", icon="👍")

@st.dialog("Here is your recommendation:")
def print_recommendation():
    recommendation = recommendations.get_recommendations()
    st.write(recommendation["name"])
    st.write(f"By: {", ".join(recommendation["artists"])}")
    embed_url = recommendation["url"].replace("open.spotify.com/", "open.spotify.com/embed/")
    st.iframe(embed_url)

if get_recommend:
    print_recommendation()

clear_data = st.button("Clear Data", icon="⚠", type="primary")

@st.dialog("Are you sure you want to clear stored data?")
def clear_data_confirmation():
    col3, col4, col5 = st.columns([1, 2, 1])
    if col3.button("Cancel"):
        st.rerun()
    if col5.button("Confirm", type="primary"):
        con1 = sqlite3.connect("data.db")
        con1.execute("DELETE FROM history")
        con1.commit()
        st.rerun()

if clear_data:
    clear_data_confirmation()
