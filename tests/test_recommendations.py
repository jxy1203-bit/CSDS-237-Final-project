from recommendations import recommend


def test_recommend_returns_real_track():
    artists = ["Radiohead", "Tame Impala", "Olivia Rodrigo"]

    result = recommend(artists)

    assert result is not None
    assert isinstance(result["name"], str) and result["name"]
    assert result["url"].startswith("https://open.spotify.com/track/")

    returned = {a.lower() for a in result["artists"]}
    assert returned & {a.lower() for a in artists}


def test_recommend_empty_list_returns_none():
    assert recommend([]) is None
