import allure
import pytest
from data import (
    long_meme_body,
    meme_body,
    meme_body_with_invalid_url,
    meme_body_without,
    meme_body_without_info,
    meme_body_without_tags,
    meme_body_without_text,
    meme_body_without_url,
    sql_injection_body,
)


def test_create_meme(create_meme, delete_created_meme):
    response = create_meme.create_meme(meme_body)
    delete_created_meme(response.json()["id"])

    create_meme.check_status_code()
    create_meme.check_body_has_id()
    create_meme.check_body_info(meme_body)
    create_meme.check_body_tags(meme_body)
    create_meme.check_body_text(meme_body)
    create_meme.check_body_url(meme_body)


def test_create_meme_without_token(create_meme_without_token):
    create_meme_without_token.create_meme(meme_body)
    create_meme_without_token.check_status_code_unauthorized()


@pytest.mark.parametrize(
    "body",
    [
        meme_body_without_text,
        meme_body_without_url,
        meme_body_without_tags,
        meme_body_without_info,
        meme_body_without,
    ],
)
def test_create_meme_without_required_field(create_meme, body):
    create_meme.create_meme(body)
    create_meme.check_status_code_bad_request()


@allure.title("Bug :Create meme with invalid image URL")
def test_create_meme_with_invalid_url(create_meme, delete_created_meme):
    response = create_meme.create_meme(meme_body_with_invalid_url)
    delete_created_meme(response.json()["id"])

    create_meme.check_status_code()
    create_meme.check_body_has_id()


def test_create_meme_with_long_data(create_meme, delete_created_meme):
    response = create_meme.create_meme(long_meme_body)
    delete_created_meme(response.json()["id"])

    create_meme.check_status_code()
    create_meme.check_body_has_id()
    create_meme.check_body_text(long_meme_body)
    create_meme.check_body_tags(long_meme_body)


def test_create_meme_with_sql_injection(create_meme, delete_created_meme):
    response = create_meme.create_meme(sql_injection_body)
    delete_created_meme(response.json()["id"])

    create_meme.check_status_code()
    create_meme.check_body_has_id()
    create_meme.check_body_text(sql_injection_body)
