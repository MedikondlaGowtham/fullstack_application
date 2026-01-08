from fastapi.testclient import TestClient
from main import app
import unittest

client = TestClient(app)

class TestApi(unittest.TestCase):

#testing by giving valid age and name
    def test_valid_data(self):
        response = client.put("/user/", json={'name' : "Gowtham", "age": 23})
        assert response.status_code == 200

#testing by giving age invalid
    def test_invalid_data(self):
        response = client.put("/user/", json={'name' : 23, "age": "gowtham"})
        assert response.status_code == 422

#testing by giving empty values
    def test_empty_values(self):
        response = client.put("/user/", json = {"name" : "", "ahr" :""})
        assert response.status_code == 422

#default initiater to run class in python
if __name__ == '__main__':
    unittest.main()