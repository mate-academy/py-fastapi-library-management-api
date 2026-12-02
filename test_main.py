from fastapi.testclient import TestClient

from database import SessionLocal
import models
from main import app


client = TestClient(app)


def setup_function():
    db = SessionLocal()
    db.query(models.Book).delete()
    db.query(models.Author).delete()
    db.commit()
    db.close()


def test_create_and_list_authors():
    response = client.post(
        "/authors/",
        json={"name": "George Orwell", "bio": "English novelist"},
    )
    assert response.status_code == 201
    author = response.json()
    assert author["name"] == "George Orwell"

    response = client.get("/authors/")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_create_and_filter_books():
    author = client.post(
        "/authors/",
        json={"name": "Jane Austen", "bio": "English novelist"},
    ).json()

    response = client.post(
        f"/authors/{author['id']}/books/",
        json={
            "title": "Pride and Prejudice",
            "summary": "A classic novel",
            "publication_date": "1813-01-28",
        },
    )
    assert response.status_code == 201
    assert response.json()["author_id"] == author["id"]

    response = client.get("/books/", params={"author_id": author["id"]})
    assert response.status_code == 200
    assert len(response.json()) == 1
