from data import user_name
from endpoints.authorize import Authorize


def test_create_token():
    authorize = Authorize()

    authorize.create_token(user_name)
    authorize.check_status_code()
    token = authorize.get_token()
    authorize.check_token(token)
    authorize.check_status_code()
