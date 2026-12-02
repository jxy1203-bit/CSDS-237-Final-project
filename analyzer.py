import pandas as pd
import plotly.express as px

class analyzer:
    def __init__(self, con):
        self.data = pd.read_sql_query("""
            SELECT *
            FROM history
            """, con)

    def bar_by_artist(self, top_x=-1, skip_skipped=False):
        if top_x == -1 and (not skip_skipped):
            return px.bar(self.data, x="master_metadata_album_artist_name", labels={"master_metadata_album_artist_name" : "Artist"}, title="Occurrence Counts by Artists")
        else:
            if skip_skipped:
                df = self.data[self.data["skipped"] == False]
            else:
                df = self.data

            counts = df["master_metadata_album_artist_name"].value_counts()

            top_counts = counts.head(top_x)

            return px.bar(
                x=top_counts.index,
                y=top_counts.values,
                labels={"x": "Artist"},
                title=f"Top {top_x} Most Frequent Artists"
            )

    def bar_by_track(self, top_x=-1, skip_skipped=False):
        if top_x == -1 and (not skip_skipped):
            return px.bar(self.data, x="master_metadata_track_name", labels = {"master_metadata_track_name" : "Track Name"}, title="Occurrence Counts by Tracks")
        else:
            if skip_skipped:
                df = self.data[self.data["skipped"] == False]
            else:
                df = self.data

            counts = df["master_metadata_track_name"].value_counts()

            top_counts = counts.head(top_x)

            return px.bar(
                x=top_counts.index,
                y=top_counts.values,
                labels={"x": "Track Name"},
                title=f"Top {top_x} Most Frequent Tracks"
            )
