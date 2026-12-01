import pytest
from homework22.test_api_qwertyqa.endpoints.create_object import CreateObject
from homework22.test_api_qwertyqa.endpoints.delete_object import DeleteObject
from homework22.test_api_qwertyqa.endpoints.get_object import GetObject
from homework22.test_api_qwertyqa.endpoints.update_object import UpdateObject


@pytest.fixture()
def create_object():
    return CreateObject()


@pytest.fixture()
def update_object():
    return UpdateObject()


@pytest.fixture()
def delete_objects():
    return DeleteObject()


@pytest.fixture()
def get_object():
    return GetObject()


@pytest.fixture()
def new_object(create_object, delete_object, get_object):
    body = {
        "name": "Test Object",
        "data": {"color": "black", "size": "big"}
    }

    response = create_object.new_post(body)
    create_object.check_status_code()
    object_id = response.json()["id"]

    yield object_id

    get_object.get_in_object(object_id)

    if get_object.response.status_code == 200:
        delete_object.delete_object(object_id)


@pytest.fixture(autouse=True)
def all_start():
    print("before test")
    yield
    print("after test")


@pytest.fixture(scope="session", autouse=True)
def start():
    print("Start testing")
    yield
    print("Testing completed")


