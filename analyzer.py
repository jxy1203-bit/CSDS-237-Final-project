import pandas as pd
import plotly.express as px

class analyzer:
    def __init__(self, con):
        self.data = pd.read_sql_query("""
            SELECT *
            FROM history
            """, con)

    def bar_by_artist(self):
        return px.bar(self.data, x="master_metadata_album_artist_name", labels={"master_metadata_album_artist_name" : "Artist"})

    def bar_by_track(self):
        return px.bar(self.data, x="master_metadata_track_name", labels = {"master_metadata_track_name" : "Track Name"})
