import pandas as pd
import plotly.express as px

class analyzer:
    def __init__(self, con):
        self.data = pd.read_sql_query("""
            SELECT *
            FROM history
            """, con)

    def bar_by_artist(self):
        return px.bar(self.data, x="artists")

    def bar_by_track(self):
        return px.bar(self.data, x="trackName")