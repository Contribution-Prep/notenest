def test_web_ui_served(client):
    res = client.get("/ui/", follow_redirects=True)
    assert res.status_code == 200
    assert "text/html" in res.headers.get("content-type", "")


def test_edit_note_title_and_body(client):
    note = client.post(
        "/notes", json={"title": "Old", "body": "Before", "tags": ["work"]}
    ).json()

    response = client.patch(
        f"/notes/{note['id']}", json={"title": "New", "body": "After"}
    )

    assert response.status_code == 200
    assert response.json() == {
        **note,
        "title": "New",
        "body": "After",
    }
    assert client.get(f"/notes/{note['id']}").json() == response.json()
