import allure
from data import user_name
from endpoints.authorize import Authorize


def test_create_token():
    authorize = Authorize()

    authorize.create_token(user_name)
    authorize.check_status_code()
    authorize.check_token_is_not_empty()


def test_check_token():
    authorize = Authorize()

    authorize.create_token(user_name)
    authorize.check_status_code()

    token = authorize.get_token()
    authorize.check_token(token)
    authorize.check_status_code()


def test_check_invalid_token():
    authorize = Authorize()

    authorize.check_invalid_token()
    authorize.check_status_code_not_found()


@allure.description(
    "Bug : API returns 200 and generates a token when creating it without a username."
)
def test_create_token_without_name():
    authorize = Authorize()

    authorize.create_token_without_name()
    authorize.check_status_code()

    authorize.check_token_is_not_empty()


def test_create_token_not_name():
    authorize = Authorize()

    authorize.create_token_not_name()
    authorize.check_status_code_bad_request()
