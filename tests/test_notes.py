def make_note(client, title="Hello", body="World", tags=None):
    return client.post(
        "/notes", json={"title": title, "body": body, "tags": tags or []}
    )


def test_create_note(client):
    res = make_note(client, title="  Groceries  ", tags=[" Food "])
    assert res.status_code == 201
    data = res.json()
    assert data["id"] == 1
    assert data["title"] == "Groceries"
    assert data["tags"] == ["food"]


def test_get_note(client):
    make_note(client)
    res = client.get("/notes/1")
    assert res.status_code == 200
    assert res.json()["title"] == "Hello"


def test_get_missing_note_returns_404(client):
    assert client.get("/notes/999").status_code == 404


def test_update_note(client):
    make_note(client)
    res = client.patch("/notes/1", json={"body": "Updated"})
    assert res.status_code == 200
    assert res.json()["body"] == "Updated"
    assert res.json()["title"] == "Hello"


def test_list_returns_newest_first(client):
    make_note(client, title="first")
    make_note(client, title="second")
    titles = [n["title"] for n in client.get("/notes").json()]
    assert titles == ["second", "first"]


def test_delete_note(client):
    make_note(client)
    assert client.delete("/notes/1").status_code == 204
    assert client.get("/notes/1").status_code == 404


def test_update_missing_note_returns_404(client):
    res = client.patch("/notes/999", json={"title": "x"})
    assert res.status_code == 404
