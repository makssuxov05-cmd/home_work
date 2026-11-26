import pytest
import requests

url = "http://objapi.course.qa-practice.com/object"

@pytest.fixture()
def new_object():
    body = {
        "name": "Test Object",
        "data": {
            "color": "black",
            "size": "big"
        }
    }

    response = requests.post(url, json=body)
    assert response.status_code == 200, 'Status code is incorrect'
    post_id = response.json()['id']
    yield post_id
    requests.delete(f'{url}/{post_id}')
