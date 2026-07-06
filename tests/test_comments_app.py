import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient

from comments.models import GenericComment


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user():
    User = get_user_model()
    return User.objects.create_user(username="ada", email="ada@example.com", password="password123")


@pytest.mark.django_db
def test_authenticated_user_can_create_and_list_comments(api_client, user):
    api_client.force_authenticate(user=user)

    response = api_client.post(
        reverse("comments-list"),
        {
            "name": "Launch item",
            "slug": "launch-item",
            "description": "Created by smoke test",
            "metadata": {"source": "pytest"},
        },
        format="json",
    )

    assert response.status_code == 201
    assert response.data["owner_id"] == user.id
    assert GenericComment.objects.get(slug="launch-item").metadata["source"] == "pytest"

    listing = api_client.get(reverse("comments-list"))
    assert listing.status_code == 200
    assert listing.data[0]["slug"] == "launch-item"


@pytest.mark.django_db
def test_public_user_can_read_comments_detail(api_client, user):
    GenericComment.objects.create(owner=user, name="Public item", slug="public-item")

    response = api_client.get(reverse("comments-detail", kwargs={"slug": "public-item"}))

    assert response.status_code == 200
    assert response.data["name"] == "Public item"


@pytest.mark.django_db
def test_status_filter_limits_comments_results(api_client):
    GenericComment.objects.create(name="Active", slug="active")
    GenericComment.objects.create(name="Archived", slug="archived", status=GenericComment.STATUS_ARCHIVED)

    response = api_client.get(reverse("comments-list"), {"status": GenericComment.STATUS_ARCHIVED})

    assert response.status_code == 200
    assert [item["slug"] for item in response.data] == ["archived"]
