import pytest
from data import (
    updated_meme_body,
    updated_meme_info,
    updated_meme_tags,
    updated_meme_text,
    updated_meme_url,
)


def test_update_meme(new_meme, update_meme):
    update_meme.put_meme(updated_meme_body, new_meme)

    update_meme.check_status_code()
    update_meme.check_body_id(new_meme)
    update_meme.check_body_text(updated_meme_body)
    update_meme.check_body_url(updated_meme_body)
    update_meme.check_body_tags(updated_meme_body)
    update_meme.check_body_info(updated_meme_body)


@pytest.mark.parametrize(
    "body",
    [
        updated_meme_text,
        updated_meme_url,
        updated_meme_tags,
        updated_meme_info,
    ],
)
def test_update_meme_one_field(new_meme, update_meme, body):
    update_meme.put_meme(body, new_meme)

    update_meme.check_status_code()
    update_meme.check_body_id(new_meme)
    update_meme.check_body_text(body)
    update_meme.check_body_url(body)
    update_meme.check_body_tags(body)
    update_meme.check_body_info(body)


def test_update_meme_without_token(update_meme_without_token, new_meme):
    update_meme_without_token.put_meme(updated_meme_body, new_meme)
    update_meme_without_token.check_status_code_unauthorized()


def test_update_meme_not_found(update_meme):
    update_meme.put_meme(updated_meme_body, 999999999)
    update_meme.check_status_code_not_found()
