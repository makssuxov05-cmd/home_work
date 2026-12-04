import json
from pathlib import Path

import pytest
from data import meme_body
from endpoints.authorize import Authorize
from endpoints.create_meme import CreateMeme
from endpoints.delete_meme import DeleteMeme
from endpoints.get_meme import GetMeme
from endpoints.update_meme import UpdateMeme


@pytest.fixture(scope="session")
def token():
    authorize = Authorize()
    token_file = Path(__file__).parent / "token.json"
    token = None

    if token_file.exists():
        token = json.loads(token_file.read_text())

    if token:
        authorize.check_token(token)

    if not token or authorize.response.status_code != 200:
        response = authorize.create_token("Ivan")
        assert response.status_code == 200

        token = response.json()["token"]
        token_file.write_text(json.dumps(token))

        authorize.check_token(token)
        assert authorize.response.status_code == 200

    return token


@pytest.fixture()
def create_meme(token):
    return CreateMeme(token)


@pytest.fixture()
def get_meme(token):
    return GetMeme(token)


@pytest.fixture()
def delete_meme(token):
    return DeleteMeme(token)


@pytest.fixture()
def update_meme(token):
    return UpdateMeme(token)


@pytest.fixture()
def new_meme(create_meme, delete_meme, get_meme):

    response = create_meme.create_meme(meme_body)
    create_meme.check_status_code()

    id_meme = response.json()["id"]

    yield id_meme

    response = get_meme.get_meme_by_id(id_meme)
    if response.status_code == 200:
        delete_meme.delete_meme(id_meme)


@pytest.fixture()
def get_meme_without_token():
    return GetMeme()


@pytest.fixture()
def create_meme_without_token():
    return CreateMeme()


@pytest.fixture()
def delete_meme_without_token():
    return DeleteMeme()


@pytest.fixture()
def update_meme_without_token():
    return UpdateMeme()


@pytest.fixture()
def delete_created_meme(delete_meme):
    meme_ids = []

    def register(meme_id):
        meme_ids.append(meme_id)

    yield register

    for meme_id in meme_ids:
        delete_meme.delete_meme(meme_id)
