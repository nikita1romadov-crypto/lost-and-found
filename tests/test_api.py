import os
from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine

# Тестовая БД в памяти
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

client = TestClient(app)

def setup_module():
    Base.metadata.create_all(bind=engine)

def teardown_module():
    Base.metadata.drop_all(bind=engine)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_create_and_get_item():
    r = client.post("/items", json={
        "title": "Ключи от машины",
        "description": "Чёрный брелок",
        "category": "other",
        "location": "Вход в КФУ",
        "status": "found",
        "contact": "89120000000"
    })
    assert r.status_code == 201
    item_id = r.json()["id"]

    r2 = client.get(f"/items/{item_id}")
    assert r2.status_code == 200
    assert r2.json()["title"] == "Ключи от машины"

def test_filter_by_category():
    client.post("/items", json={"title": "Паспорт", "category": "документы"})
    client.post("/items", json={"title": "Наушники", "category": "электроника"})
    r = client.get("/items?category=документы")
    assert r.status_code == 200
    assert all(i["category"] == "документы" for i in r.json())

def test_update_item():
    r = client.post("/items", json={"title": "Рюкзак"})
    item_id = r.json()["id"]
    r2 = client.put(f"/items/{item_id}", json={"is_returned": True, "status": "returned"})
    assert r2.status_code == 200
    assert r2.json()["is_returned"] is True

def test_delete_item():
    r = client.post("/items", json={"title": "Зонт"})
    item_id = r.json()["id"]
    r2 = client.delete(f"/items/{item_id}")
    assert r2.status_code == 204
    r3 = client.get(f"/items/{item_id}")
    assert r3.status_code == 404

def test_not_found():
    r = client.get("/items/99999")
    assert r.status_code == 404
