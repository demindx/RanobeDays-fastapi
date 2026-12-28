from datetime import UTC, datetime

import pytest

from src.auth.utils import generate_jwt_token
from src.teams.models import TeamUserRole
from src.users.models import UserRoleEnum


def auth_headers(user_id: int) -> dict[str, str]:
    return {"Authorization": f"Bearer {generate_jwt_token(user_id)}"}


def novel_payload(team_id: int, language_id: int, country_id: int) -> dict:
    return {
        "title": "Unauthorized Novel",
        "age_limit": 16,
        "team_id": team_id,
        "language_id": language_id,
        "country_id": country_id,
        "description": "Some description",
        "publish_date": datetime.now(UTC).isoformat(),
        "type": "original",
    }


def chapter_payload(novel_id: int, team_id: int) -> dict:
    return {
        "title": "Unauthorized Chapter",
        "number": 1,
        "content": "Chapter body",
        "novel_id": novel_id,
        "team_id": team_id,
    }


async def _seed_domain(seed):
    owner, owner_profile = await seed.user(
        login="owner", email="owner@example.com", nickname="Owner"
    )
    outsider, _ = await seed.user(
        login="outsider", email="outsider@example.com", nickname="Outsider"
    )
    newbie, _ = await seed.user(
        login="newbie", email="newbie@example.com", nickname="Newbie"
    )
    admin, _ = await seed.user(
        login="admin",
        email="admin@example.com",
        nickname="Admin",
        role=UserRoleEnum.ADMIN,
    )

    team = await seed.team(owner.id, name="Owner Team")
    await seed.membership(team.id, owner.id, role=TeamUserRole.CREATOR)
    await seed.membership(team.id, newbie.id, role=TeamUserRole.NEWBIE)

    language = await seed.language(name="Japanese")
    country = await seed.country(name="Japan")
    category = await seed.category(name="Fantasy")
    novel = await seed.novel(team.id, language.id, country.id, title="Owner Novel")
    chapter = await seed.chapter(novel.id, team.id, title="Owner Chapter", number=1)

    return {
        "owner": owner,
        "owner_profile": owner_profile,
        "outsider": outsider,
        "newbie": newbie,
        "admin": admin,
        "team": team,
        "language": language,
        "country": country,
        "category": category,
        "novel": novel,
        "chapter": chapter,
    }


# ---------------------------------------------------------------------------
# Admin-only reference endpoints (category, country, language)
# ---------------------------------------------------------------------------

REFERENCE_MUTATIONS = [
    pytest.param(
        "POST",
        lambda d: "/api/v1/category/",
        {"name": "Action", "type": "genre"},
        id="POST /category/",
    ),
    pytest.param(
        "PATCH",
        lambda d: f"/api/v1/category/{d['category'].id}",
        {"name": "Sci-Fi"},
        id="PATCH /category/{id}",
    ),
    pytest.param(
        "DELETE",
        lambda d: f"/api/v1/category/{d['category'].id}",
        None,
        id="DELETE /category/{id}",
    ),
    pytest.param(
        "POST",
        lambda d: "/api/v1/country/",
        {"name": "Korea"},
        id="POST /country/",
    ),
    pytest.param(
        "PATCH",
        lambda d: f"/api/v1/country/{d['country'].id}",
        {"name": "China"},
        id="PATCH /country/{id}",
    ),
    pytest.param(
        "DELETE",
        lambda d: f"/api/v1/country/{d['country'].id}",
        None,
        id="DELETE /country/{id}",
    ),
    pytest.param(
        "POST",
        lambda d: "/api/v1/lang/",
        {"name": "Korean"},
        id="POST /lang/",
    ),
    pytest.param(
        "PATCH",
        lambda d: f"/api/v1/lang/{d['language'].id}",
        {"name": "English"},
        id="PATCH /lang/{id}",
    ),
    pytest.param(
        "DELETE",
        lambda d: f"/api/v1/lang/{d['language'].id}",
        None,
        id="DELETE /lang/{id}",
    ),
]


@pytest.mark.parametrize(("method", "path_factory", "payload"), REFERENCE_MUTATIONS)
async def test_reference_mutations_require_auth(
    client, seed, method, path_factory, payload
):
    data = await _seed_domain(seed)
    resp = await client.request(method, path_factory(data), json=payload)
    assert resp.status_code == 401


@pytest.mark.parametrize(("method", "path_factory", "payload"), REFERENCE_MUTATIONS)
async def test_reference_mutations_forbidden_for_common_user(
    client, seed, method, path_factory, payload
):
    data = await _seed_domain(seed)
    resp = await client.request(
        method,
        path_factory(data),
        json=payload,
        headers=auth_headers(data["outsider"].id),
    )
    assert resp.status_code == 403


@pytest.mark.parametrize(
    ("method", "path_factory", "payload"),
    [
        pytest.param(
            "POST",
            lambda d: "/api/v1/category/",
            {"name": "Action", "type": "genre"},
            id="POST /category/",
        ),
        pytest.param(
            "PATCH",
            lambda d: f"/api/v1/category/{d['category'].id}",
            {"name": "Sci-Fi"},
            id="PATCH /category/{id}",
        ),
        pytest.param(
            "DELETE",
            lambda d: f"/api/v1/category/{d['category'].id}",
            None,
            id="DELETE /category/{id}",
        ),
        pytest.param(
            "POST",
            lambda d: "/api/v1/country/",
            {"name": "Korea"},
            id="POST /country/",
        ),
        pytest.param(
            "PATCH",
            lambda d: f"/api/v1/country/{d['country'].id}",
            {"name": "China"},
            id="PATCH /country/{id}",
        ),
        pytest.param(
            "POST",
            lambda d: "/api/v1/lang/",
            {"name": "Korean"},
            id="POST /lang/",
        ),
        pytest.param(
            "PATCH",
            lambda d: f"/api/v1/lang/{d['language'].id}",
            {"name": "English"},
            id="PATCH /lang/{id}",
        ),
    ],
)
async def test_reference_mutations_allowed_for_admin(
    client, seed, method, path_factory, payload
):
    data = await _seed_domain(seed)
    resp = await client.request(
        method,
        path_factory(data),
        json=payload,
        headers=auth_headers(data["admin"].id),
    )
    assert resp.status_code == 200


# ---------------------------------------------------------------------------
# Teams
# ---------------------------------------------------------------------------

TEAM_MUTATIONS = [
    pytest.param(
        "PATCH",
        lambda d: f"/api/v1/teams/{d['team'].id}",
        lambda d: {"name": "Hacked"},
        id="PATCH /teams/{id}",
    ),
    pytest.param(
        "DELETE",
        lambda d: f"/api/v1/teams/{d['team'].id}",
        lambda d: None,
        id="DELETE /teams/{id}",
    ),
    pytest.param(
        "PATCH",
        lambda d: f"/api/v1/teams/{d['team'].id}/users",
        lambda d: {"user_id": d["outsider"].id, "role": "manager"},
        id="PATCH /teams/{id}/users",
    ),
    pytest.param(
        "DELETE",
        lambda d: f"/api/v1/teams/{d['team'].id}/users/{d['newbie'].id}",
        lambda d: None,
        id="DELETE /teams/{id}/users/{user_id}",
    ),
]


async def test_create_team_requires_auth(client):
    resp = await client.post(
        "/api/v1/teams/",
        json={
            "name": "Anon Team",
            "type": "translators",
        },
    )
    assert resp.status_code == 401


async def test_add_user_with_creator_role_forbidden(client, seed):
    data = await _seed_domain(seed)
    resp = await client.patch(
        f"/api/v1/teams/{data['team'].id}/users",
        json={"user_id": data["outsider"].id, "role": "creator"},
        headers=auth_headers(data["owner"].id),
    )
    assert resp.status_code == 403


async def test_remove_team_creator_forbidden(client, seed):
    data = await _seed_domain(seed)
    resp = await client.delete(
        f"/api/v1/teams/{data['team'].id}/users/{data['owner'].id}",
        headers=auth_headers(data["owner"].id),
    )
    assert resp.status_code == 403


@pytest.mark.parametrize(
    ("method", "path_factory", "payload_factory"),
    [
        pytest.param(
            "PATCH",
            lambda d: f"/api/v1/teams/{d['team'].id}",
            lambda d: {"name": "Hacked"},
            id="PATCH /teams/{id}",
        ),
        pytest.param(
            "PATCH",
            lambda d: f"/api/v1/teams/{d['team'].id}/users",
            lambda d: {"user_id": d["outsider"].id, "role": "manager"},
            id="PATCH /teams/{id}/users",
        ),
        pytest.param(
            "DELETE",
            lambda d: f"/api/v1/teams/{d['team'].id}/users/{d['newbie'].id}",
            lambda d: None,
            id="DELETE /teams/{id}/users/{user_id}",
        ),
    ],
)
async def test_team_mutations_allowed_for_admin(
    client, seed, method, path_factory, payload_factory
):
    data = await _seed_domain(seed)
    resp = await client.request(
        method,
        path_factory(data),
        json=payload_factory(data),
        headers=auth_headers(data["admin"].id),
    )
    assert resp.status_code == 200


async def test_delete_team_allowed_for_admin(client, seed):
    data = await _seed_domain(seed)
    empty_team = await seed.team(data["owner"].id, name="Empty Team")
    resp = await client.delete(
        f"/api/v1/teams/{empty_team.id}",
        headers=auth_headers(data["admin"].id),
    )
    assert resp.status_code == 200


@pytest.mark.parametrize(("method", "path_factory", "payload_factory"), TEAM_MUTATIONS)
async def test_team_mutations_require_auth(
    client, seed, method, path_factory, payload_factory
):
    data = await _seed_domain(seed)
    resp = await client.request(method, path_factory(data), json=payload_factory(data))
    assert resp.status_code == 401


@pytest.mark.parametrize("actor_key", ["outsider", "newbie"])
@pytest.mark.parametrize(("method", "path_factory", "payload_factory"), TEAM_MUTATIONS)
async def test_team_mutations_forbidden_for_non_privileged_user(
    client, seed, actor_key, method, path_factory, payload_factory
):
    data = await _seed_domain(seed)
    resp = await client.request(
        method,
        path_factory(data),
        json=payload_factory(data),
        headers=auth_headers(data[actor_key].id),
    )
    assert resp.status_code == 403


# ---------------------------------------------------------------------------
# Novels
# ---------------------------------------------------------------------------

NOVEL_MUTATIONS = [
    pytest.param(
        "POST",
        lambda d: "/api/v1/novel/",
        lambda d: novel_payload(d["team"].id, d["language"].id, d["country"].id),
        id="POST /novel/",
    ),
    pytest.param(
        "PATCH",
        lambda d: f"/api/v1/novel/{d['novel'].id}",
        lambda d: {"title": "Hacked Novel"},
        id="PATCH /novel/{id}",
    ),
    pytest.param(
        "DELETE",
        lambda d: f"/api/v1/novel/{d['novel'].id}",
        lambda d: None,
        id="DELETE /novel/{id}",
    ),
]


@pytest.mark.parametrize(("method", "path_factory", "payload_factory"), NOVEL_MUTATIONS)
async def test_novel_mutations_require_auth(
    client, seed, method, path_factory, payload_factory
):
    data = await _seed_domain(seed)
    resp = await client.request(method, path_factory(data), json=payload_factory(data))
    assert resp.status_code == 401


@pytest.mark.parametrize("actor_key", ["outsider", "newbie"])
@pytest.mark.parametrize(("method", "path_factory", "payload_factory"), NOVEL_MUTATIONS)
async def test_novel_mutations_forbidden_for_non_privileged_user(
    client, seed, actor_key, method, path_factory, payload_factory
):
    data = await _seed_domain(seed)
    resp = await client.request(
        method,
        path_factory(data),
        json=payload_factory(data),
        headers=auth_headers(data[actor_key].id),
    )
    assert resp.status_code == 403


# ---------------------------------------------------------------------------
# Chapters
# ---------------------------------------------------------------------------

CHAPTER_MUTATIONS = [
    pytest.param(
        "POST",
        lambda d: "/api/v1/chapter/",
        lambda d: chapter_payload(d["novel"].id, d["team"].id),
        id="POST /chapter/",
    ),
    pytest.param(
        "PATCH",
        lambda d: f"/api/v1/chapter/{d['chapter'].id}",
        lambda d: {"title": "Hacked Chapter"},
        id="PATCH /chapter/{id}",
    ),
    pytest.param(
        "DELETE",
        lambda d: f"/api/v1/chapter/{d['chapter'].id}",
        lambda d: None,
        id="DELETE /chapter/{id}",
    ),
]


@pytest.mark.parametrize(
    ("method", "path_factory", "payload_factory"), CHAPTER_MUTATIONS
)
async def test_chapter_mutations_require_auth(
    client, seed, method, path_factory, payload_factory
):
    data = await _seed_domain(seed)
    resp = await client.request(method, path_factory(data), json=payload_factory(data))
    assert resp.status_code == 401


@pytest.mark.parametrize("actor_key", ["outsider", "newbie"])
@pytest.mark.parametrize(
    ("method", "path_factory", "payload_factory"), CHAPTER_MUTATIONS
)
async def test_chapter_mutations_forbidden_for_non_privileged_user(
    client, seed, actor_key, method, path_factory, payload_factory
):
    data = await _seed_domain(seed)
    resp = await client.request(
        method,
        path_factory(data),
        json=payload_factory(data),
        headers=auth_headers(data[actor_key].id),
    )
    assert resp.status_code == 403


async def test_create_chapter_for_foreign_novel_with_own_team_forbidden(client, seed):
    data = await _seed_domain(seed)
    foreign_team = await seed.team(data["outsider"].id, name="Foreign Team")
    await seed.membership(
        foreign_team.id, data["outsider"].id, role=TeamUserRole.CREATOR
    )

    resp = await client.post(
        "/api/v1/chapter/",
        json=chapter_payload(data["novel"].id, foreign_team.id),
        headers=auth_headers(data["outsider"].id),
    )
    assert resp.status_code == 403


# ---------------------------------------------------------------------------
# User profiles
# ---------------------------------------------------------------------------


async def test_update_user_profile_requires_auth(client, seed):
    data = await _seed_domain(seed)
    resp = await client.patch(
        f"/api/v1/users/{data['owner_profile'].id}/profile",
        json={"nickname": "Hacked"},
    )
    assert resp.status_code == 401


async def test_update_other_user_profile_forbidden(client, seed):
    data = await _seed_domain(seed)
    resp = await client.patch(
        f"/api/v1/users/{data['owner_profile'].id}/profile",
        json={"nickname": "Hacked"},
        headers=auth_headers(data["outsider"].id),
    )
    assert resp.status_code == 403


async def test_admin_can_update_other_user_profile(client, seed):
    data = await _seed_domain(seed)
    resp = await client.patch(
        f"/api/v1/users/{data['owner_profile'].id}/profile",
        json={"nickname": "Admin Renamed"},
        headers=auth_headers(data["admin"].id),
    )
    assert resp.status_code == 200
    assert resp.json()["data"]["nickname"] == "Admin Renamed"
