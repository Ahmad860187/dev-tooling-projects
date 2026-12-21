import os
import pytest
from flask import json
from app import app, users, create_db_table, insert_user, get_users, get_user_by_id, update_user, delete_user


@pytest.fixture
def empty_folder(tmp_path, monkeypatch):
    '''Runs the test inside an empty temp folder so the real database.db is not touched'''
    monkeypatch.chdir(tmp_path)
    return tmp_path


@pytest.fixture
def db(empty_folder):
    '''Creates the database the same way the app does when it runs for the first time'''
    create_db_table()


@pytest.fixture
def client(db):
    '''Returns a Flask test client working on the new database'''
    return app.test_client()


@pytest.fixture
def new_user():
    return {
        "name": "Ali Hassan",
        "email": "ali.hassan@example.com",
        "phone": "70987654",
        "address": "Mar Elias Street, Beirut",
        "country": "Lebanon"
    }


# 1. database is created with the users when the app first runs
def test_database_created_with_users_on_first_run(empty_folder):
    assert not os.path.exists('database.db')

    # this is what runs in __main__ before app.run()
    create_db_table()

    assert os.path.exists('database.db')
    db_users = get_users()
    assert len(db_users) == len(users)
    for i, user in enumerate(users):
        assert db_users[i] == {"user_id": i + 1, **user}


# 2. insert_user()
def test_insert_user(db, new_user):
    inserted = insert_user(new_user)

    assert inserted == {"user_id": 6, **new_user}
    assert get_user_by_id(6) == inserted
    assert len(get_users()) == 6


# 3. get_users()
def test_get_users(db):
    db_users = get_users()

    assert len(db_users) == 5
    assert [u["name"] for u in db_users] == [u["name"] for u in users]
    assert db_users[1] == {"user_id": 2, **users[1]}


# 4. get_user_by_id()
def test_get_user_by_id(db):
    assert get_user_by_id(3) == {"user_id": 3, **users[2]}
    # id that is not in the table
    assert get_user_by_id(50) == {}


# 5. update_user()
def test_update_user(db):
    user = get_user_by_id(1)
    user["phone"] = "70654321"
    user["address"] = "Clemenceau Street, Beirut"

    updated = update_user(user)

    assert updated == user
    assert get_user_by_id(1)["phone"] == "70654321"
    assert get_user_by_id(1)["address"] == "Clemenceau Street, Beirut"


# 6. delete_user()
def test_delete_user(db):
    message = delete_user(2)

    assert message == {"status": "User deleted successfully"}
    assert get_user_by_id(2) == {}
    assert len(get_users()) == 4


# 7. api_get_users() and api_get_user()
def test_api_get_users(client):
    response = client.get('/api/users')
    data = json.loads(response.get_data(as_text=True))

    assert response.status_code == 200
    assert len(data) == 5
    assert data[0] == {"user_id": 1, **users[0]}
    assert "Maya Nassar" in str(response.data)


def test_api_get_user(client):
    response = client.get('/api/users/2')
    data = json.loads(response.get_data(as_text=True))

    assert response.status_code == 200
    assert data == {"user_id": 2, **users[1]}


# 8. api_add_user()
def test_api_add_user(client, new_user):
    response = client.post(
        '/api/users/add',
        data=json.dumps(new_user),
        content_type='application/json',
    )
    data = json.loads(response.get_data(as_text=True))

    assert response.status_code == 200
    assert data == {"user_id": 6, **new_user}
    # make sure it was really saved in the database
    assert get_user_by_id(6) == data


# 9. api_update_user()
def test_api_update_user(client):
    user = {
        "user_id": 4,
        "name": "Maya Nassar",
        "email": "maya.nassar@example.com",
        "phone": "03987654",
        "address": "Abdel Aziz Street, Beirut",
        "country": "Lebanon"
    }
    response = client.put(
        '/api/users/update',
        data=json.dumps(user),
        content_type='application/json',
    )
    data = json.loads(response.get_data(as_text=True))

    assert response.status_code == 200
    assert data == user
    assert get_user_by_id(4) == user


# 10. api_delete_user()
def test_api_delete_user(client):
    response = client.delete('/api/users/delete/3')
    data = json.loads(response.get_data(as_text=True))

    assert response.status_code == 200
    assert data == {"status": "User deleted successfully"}
    assert get_user_by_id(3) == {}

    # the deleted user should not come back from the api anymore
    response = client.get('/api/users/3')
    assert json.loads(response.get_data(as_text=True)) == {}
