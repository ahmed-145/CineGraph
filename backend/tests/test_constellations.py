import asyncio
from unittest.mock import AsyncMock

import pytest


@pytest.fixture
def routes(monkeypatch):
    monkeypatch.setenv("TMDB_API_KEY", "")
    monkeypatch.setenv("PYTHON_DOTENV_DISABLED", "1")
    import constellations
    return constellations


def test_save_preserves_group_membership_and_links(routes, monkeypatch):
    graph = {
        "nodes": [{"id": "1"}, {"id": "2"}, {"id": "3"}],
        "links": [{"source": "1", "target": "3"}, {"source": "2", "target": "3"}],
        "seeds": [{"id": "1"}, {"id": "2"}],
        "intersectResultIds": ["3"],
    }
    post = AsyncMock(return_value={"id": "abc", "name": "Drama"})
    monkeypatch.setattr(routes.db, "rest_post", post)
    req = routes.SaveRequest(name="Drama", data=graph)
    assert asyncio.run(routes.save_constellation(req, "alice")) == {"id": "abc", "name": "Drama"}
    post.assert_awaited_once_with("constellations", {
        "user_id": "alice", "name": "Drama", "data": graph,
    })


def test_load_scoped_to_owner(routes, monkeypatch):
    get = AsyncMock(return_value=[])
    monkeypatch.setattr(routes.db, "rest_get", get)
    with pytest.raises(routes.HTTPException) as error:
        asyncio.run(routes.load_constellation("abc", "bob"))
    assert error.value.status_code == 404
    assert get.await_args.args[1]["user_id"] == "eq.bob"
