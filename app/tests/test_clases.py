def test_sin_token_rechazado(client):
    assert client.post("/clases", json={"nombre": "X"}).status_code == 401


def test_no_admin_rechazado(client):
    client.post("/auth/registro", json={
        "nombre": "Ana", "email": "ana@test.cr", "password": "password123"})
    token = client.post("/auth/login", json={
        "email": "ana@test.cr", "password": "password123"}).json()["access_token"]
    r = client.post("/clases", json={
        "nombre": "Vinyasa", "instructor": "Ana", "nivel": 1},
        headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 403


def test_admin_crea_y_borra(client, db_session):
    from app.models import User
    from app.services.auth_service import hash_password

    db_session.add(User(id="u1", nombre="Admin", email="admin@test.cr",
                        hashed_password=hash_password("password123"), es_admin=True))
    db_session.commit()
    token = client.post("/auth/login", json={
        "email": "admin@test.cr", "password": "password123"}).json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    r = client.post("/clases", json={
        "nombre": "Vinyasa Flow", "instructor": "Ana", "nivel": 2}, headers=headers)
    assert r.status_code == 201
    clase_id = r.json()["id"]
    assert len(client.get("/clases").json()) == 1

    r = client.put(f"/clases/{clase_id}", json={"nivel": 3}, headers=headers)
    assert r.status_code == 200 and r.json()["nivel"] == 3

    assert client.delete(f"/clases/{clase_id}", headers=headers).status_code == 204
    assert client.get(f"/clases/{clase_id}").status_code == 404