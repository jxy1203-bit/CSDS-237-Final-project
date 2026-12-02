import pandas as pd
import sqlite3

class NoDataAvailableError(BaseException):
    pass

class IllFormatError(BaseException):
    pass


def import_json(jsons):
    if not jsons:
        raise NoDataAvailableError()

    music_dfs = []
    
    for json in jsons:
        df = pd.read_json(json)
        if list(df.columns) != ['ts', 'platform', 'ms_played', 'conn_country', 'ip_addr', 'master_metadata_track_name', 'master_metadata_album_artist_name',
                'master_metadata_album_album_name', 'spotify_track_uri', 'episode_name', 'episode_show_name', 'spotify_episode_uri',
                'audiobook_title', 'audiobook_uri', 'audiobook_chapter_uri', 'audiobook_chapter_title', 'reason_start', 'reason_end',
                'shuffle', 'skipped', 'offline', 'offline_timestamp', 'incognito_mode']:
            raise IllFormatError(f"{json.name} does not have the correct format for a Spotify exported user data.")
        else:
            df_music = df.loc[:, ['platform', 'ms_played', 'master_metadata_track_name', 'master_metadata_album_artist_name',
                'master_metadata_album_album_name', 'spotify_track_uri', 'reason_start', 'reason_end',
                'shuffle', 'skipped']]

            df_music = df_music[df_music['master_metadata_track_name'].notnull()]

            music_dfs.append(df_music)

    all_music_df = pd.concat(music_dfs)

    con = sqlite3.connect("data.db")

    all_music_df.to_sql(
            name="history",
            con=con,
            if_exists="replace",
            index=False
        )


        

def import_api():
    return