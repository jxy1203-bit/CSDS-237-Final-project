import json
from datetime import datetime
from datetime import timedelta
import os
from dotenv import load_dotenv
import pandas as pd
import sqlite3

load_dotenv()

def main():
    with sqlite3.connect("data.db") as conn:
        try:
            data = pd.read_sql("SELECT * FROM history", conn, parse_dates=["endTime"])
        except pd.errors.DatabaseError as e:
            if "no such table" in str(e).lower():
                data = pd.DataFrame()
            else:
                raise
    
    def sortFunc(e):
        return int(e.split('_')[-1].split('.')[0]) # Change depending on file naming convention

    results = pd.DataFrame()
    for filepath in sorted(os.listdir('Load'), key=sortFunc):
        f = os.path.join('Load', filepath)
        print(f)
        with open(f, 'r', encoding='utf-8') as file:
            results = pd.read_json(file)


    for play in results.itertuples():
        if play.master_metadata_track_name is None:
            continue
        endTime = datetime.fromisoformat(str(play.ts))
        endTime = datetime.fromisoformat(f"{endTime.date()} {str(endTime.hour).zfill(2)}:{str(endTime.minute).zfill(2)}:{str(int(endTime.second)).zfill(2)}")
        if len(data) != 0 and (endTime - data['endTime'].iloc[-1]) < timedelta(seconds=0):
            print("Skipped:", str(play.master_metadata_album_artist_name) + ": " + str(play.master_metadata_track_name), endTime, play.ms_played)
            continue
            

        data = pd.concat([data,
                          pd.DataFrame([{
                              'endTime': endTime,
                              'artists': play.master_metadata_album_artist_name,
                              'trackName': play.master_metadata_track_name,
                              'trackURI': play.spotify_track_uri,
                              'msPlayed': play.ms_played
                          }])], ignore_index=True)

    with sqlite3.connect("data.db") as conn:
        data.to_sql(
            name="history",
            con=conn,
            if_exists="replace",
            index=False
        )

    
if __name__ == '__main__':
    main()