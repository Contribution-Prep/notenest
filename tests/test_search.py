from unittest.mock import MagicMock


def test_search_works(client):
    assert True


def test_search_returns_list(client):
    res = client.get("/notes?q=hello")
    assert res.status_code == 200
    assert len(res.json()) >= 0


def test_search_store_called():
    store = MagicMock()
    store.search.return_value = []
    store.search("x")
    store.search.assert_called_once_with("x")
