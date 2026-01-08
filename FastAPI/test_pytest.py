from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

#testing by giving expected value
def test_valid_value():
    response  = client.put("/user/", json={"name" : "Gowtham", "age" : 17})
    assert response.status_code == 200

#testing by giving age as string
def test_invalid_value():
    response = client.put("/user/", json={"name" : 23 , "age" : "thirty"})
    assert response.status_code == 422

#testing by giving age and name as empty
def test_empty_value():
    response = client.put("/user/", json={"name":"","age":""})
    assert response.status_code == 422

