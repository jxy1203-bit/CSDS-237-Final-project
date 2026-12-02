import os
import random

import sqlite3
import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN_URL = "https://accounts.spotify.com/api/token"
SEARCH_URL = "https://api.spotify.com/v1/search"


def _get_access_token() -> str:
    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
    if not client_id or not client_secret:
        raise RuntimeError("SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET must be set in .env")

    response = requests.post(
        TOKEN_URL,
        data={"grant_type": "client_credentials"},
        auth=(client_id, client_secret),
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["access_token"]


def recommend(top_artists_list: list):
    if not top_artists_list:
        return None

    token = _get_access_token()

    artists = random.sample(top_artists_list, k=len(top_artists_list))
    for artist in artists:
        for offset in (random.randint(40, 100), random.randint(0, 40), 0):
            response = requests.get(
                SEARCH_URL,
                headers={"Authorization": f"Bearer {token}"},
                params={
                    "q": f'artist:"{artist}"',
                    "type": "track",
                    "limit": 10,
                    "offset": offset,
                },
                timeout=10,
            )
            response.raise_for_status()
            tracks = response.json().get("tracks", {}).get("items", [])

            tracks = [
                t for t in tracks
                if any(a["name"].lower() == artist.lower() for a in t["artists"])
            ]
            if tracks:
                track = random.choice(tracks)
                return {
                    "name": track["name"],
                    "artists": [a["name"] for a in track["artists"]],
                    "url": track["external_urls"]["spotify"],
                    "preview_url": track.get("preview_url"),
                }

    return None

def get_recommendations():
    with sqlite3.connect("data.db") as conn:
        try:
            data = pd.read_sql("SELECT * FROM history", conn, parse_dates=["endTime"])
        except pd.errors.DatabaseError as e:
            if "no such table" in str(e).lower():
                data = pd.DataFrame()
            else:
                raise
    top_artists = data.master_metadata_album_artist_name.value_counts().head(50).keys()
    print(top_artists.to_list())
    return recommend(top_artists.to_list())



if __name__ == "__main__":
    print(get_recommendations())