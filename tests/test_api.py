import requests
def test_get_user_status_code():
    response = requests.get("https://reqres.in/api/users/2")
    assert response.status_code == 200
def test_get_user_correct_data():
    response = requests.get("https://reqres.in/api/users/2")
    data = response.json()
    assert data["data"]["id"] == 2