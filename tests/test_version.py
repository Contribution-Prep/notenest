from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10
    import tomli as tomllib


def test_version(client):
    with (Path(__file__).resolve().parents[1] / "pyproject.toml").open(
        "rb"
    ) as metadata:
        expected = tomllib.load(metadata)["project"]["version"]

    res = client.get("/version")
    assert res.status_code == 200
    assert res.json() == {"version": expected}
