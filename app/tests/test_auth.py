def test_registro_y_login(client):
    r = client.post("/auth/registro", json={
        "nombre": "Ana", "email": "ana@test.cr", "password": "password123"})
    assert r.status_code == 201

    r = client.post("/auth/login", json={
        "email": "ana@test.cr", "password": "password123"})
    assert r.status_code == 200
    assert "access_token" in r.json()

    r = client.get("/me", headers={
        "Authorization": f"Bearer {r.json()['access_token']}"})
    assert r.status_code == 200
    assert r.json()["email"] == "ana@test.cr"


def test_login_password_mal(client):
    client.post("/auth/registro", json={
        "nombre": "Ana", "email": "ana@test.cr", "password": "password123"})
    r1 = client.post("/auth/login", json={
        "email": "ana@test.cr", "password": "incorrecta123"})
    r2 = client.post("/auth/login", json={
        "email": "inexistente@test.cr", "password": "incorrecta123"})
    assert r1.status_code == r2.status_code == 401
    assert r1.json() == r2.json()       # mensaje idéntico: sin fuga de info