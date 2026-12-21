def test_web_ui_served(client):
    res = client.get("/ui/", follow_redirects=True)
    assert res.status_code == 200
    assert "text/html" in res.headers.get("content-type", "")
