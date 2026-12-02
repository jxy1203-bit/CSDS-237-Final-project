import json
import sqlite3

import pandas as pd
import pytest

from import_manager import NoDataAvailableError, import_json

SPOTIFY_COLUMNS = [
    'ts', 'platform', 'ms_played', 'conn_country', 'ip_addr',
    'master_metadata_track_name', 'master_metadata_album_artist_name',
    'master_metadata_album_album_name', 'spotify_track_uri', 'episode_name',
    'episode_show_name', 'spotify_episode_uri', 'audiobook_title',
    'audiobook_uri', 'audiobook_chapter_uri', 'audiobook_chapter_title',
    'reason_start', 'reason_end', 'shuffle', 'skipped', 'offline',
    'offline_timestamp', 'incognito_mode',
]

HISTORY_COLUMNS = [
    'platform', 'ms_played', 'master_metadata_track_name',
    'master_metadata_album_artist_name', 'master_metadata_album_album_name',
    'spotify_track_uri', 'reason_start', 'reason_end', 'shuffle', 'skipped',
]


def make_row(track="Song A", artist="Artist A", album="Album A"):
    row = {
        'ts': '2024-01-01T12:00:00Z',
        'platform': 'android',
        'ms_played': 180000,
        'conn_country': 'US',
        'ip_addr': '127.0.0.1',
        'master_metadata_track_name': track,
        'master_metadata_album_artist_name': artist,
        'master_metadata_album_album_name': album,
        'spotify_track_uri': f'spotify:track:{track}' if track else None,
        'episode_name' : None,
        'episode_show_name' : None,
        'spotify_episode_uri' : None,
        'audiobook_title' : None,
        'audiobook_uri' : None,
        'audiobook_chapter_uri' : None,
        'audiobook_chapter_title' : None,
        'reason_start': 'trackdone',
        'reason_end': 'trackdone',
        'shuffle': False,
        'skipped': False,
        'offline': False,
        'offline_timestamp' : 1704110400,
        'incognito_mode': False,
    }
    return row


def write_json(path, rows):
    path.write_text(json.dumps(rows))
    return path


@pytest.fixture(autouse=True)
def isolated_cwd(tmp_path, monkeypatch):
    """import_json writes data.db to the CWD, so run each test in a temp dir."""
    monkeypatch.chdir(tmp_path)
    return tmp_path


def read_history(tmp_path):
    con = sqlite3.connect(tmp_path / "data.db")
    try:
        return pd.read_sql("SELECT * FROM history", con)
    finally:
        con.close()


def test_empty_list_raises_no_data_available():
    with pytest.raises(NoDataAvailableError):
        import_json([])


def test_none_raises_no_data_available():
    with pytest.raises(NoDataAvailableError):
        import_json(None)


def test_valid_file_creates_history_table_with_expected_columns(tmp_path):
    path = write_json(tmp_path / "ok.json", [make_row("Song A"), make_row("Song B")])
    with open(path) as f:
        import_json([f])

    df = read_history(tmp_path)
    assert list(df.columns) == HISTORY_COLUMNS
    assert sorted(df['master_metadata_track_name']) == ["Song A", "Song B"]


def test_multiple_files_are_concatenated(tmp_path):
    p1 = write_json(tmp_path / "a.json", [make_row("Song A")])
    p2 = write_json(tmp_path / "b.json", [make_row("Song B"), make_row("Song C")])
    with open(p1) as f1, open(p2) as f2:
        import_json([f1, f2])

    df = read_history(tmp_path)
    assert sorted(df['master_metadata_track_name']) == ["Song A", "Song B", "Song C"]


def test_reimport_replaces_existing_history(tmp_path):
    first = write_json(tmp_path / "first.json", [make_row("Old Song")])
    second = write_json(tmp_path / "second.json", [make_row("New Song")])

    with open(first) as f:
        import_json([f])
    with open(second) as f:
        import_json([f])

    df = read_history(tmp_path)
    assert list(df['master_metadata_track_name']) == ["Old Song", "New Song"]
