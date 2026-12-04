## for creating a method

meme_body = {
    "text": "Test meme",
    "url": "https://i.pinimg.com/736x/ed/55/0e/ed550e67d93755d22bca9cae2f202113.jpg",
    "tags": ["meme", "test"],
    "info": {"description": "Test meme description"},
}

meme_body_without_url = {
    "text": meme_body["text"],
    "tags": meme_body["tags"],
    "info": meme_body["info"],
}

meme_body_without_tags = {
    "text": meme_body["text"],
    "url": meme_body["url"],
    "info": meme_body["info"],
}

meme_body_without_info = {
    "text": meme_body["text"],
    "url": meme_body["url"],
    "tags": meme_body["tags"],
}
meme_body_without_text = {
    "url": meme_body["url"],
    "tags": meme_body["tags"],
    "info": meme_body["info"],
}
meme_body_with_invalid_url = {
    "text": meme_body["text"],
    "url": "https://i.pinimg.com/736x/cae2113.jpg",
    "tags": meme_body["tags"],
    "info": meme_body["info"],
}
meme_body_without = {}
user_name = "Ivan"

long_meme_body = {
    "text": "Test meme " * 1000,
    "url": meme_body["url"],
    "tags": ["test"] * 500,
    "info": {"description": "Long test data " * 500},
}

sql_injection_body = {
    "text": "SELECT * FROM memes WHERE text = 'test'",
    "url": meme_body["url"],
    "tags": ["sql", "test"],
    "info": {"description": "SQL injection test"},
}


## for updated a method
updated_meme_body = {
    "text": "Updated test meme",
    "url": "https://i.pinimg.com/736x/ed/55/0e/ed550e67d93755d22bca9cae2f202113.jpg",
    "tags": ["updated", "test"],
    "info": {"description": "Updated test description"},
}

updated_meme_text = {
    **meme_body,
    "text": "Updated only text",
}

updated_meme_url = {
    **meme_body,
    "url": "https://example.com/new-image.jpg",
}

updated_meme_tags = {
    **meme_body,
    "tags": ["updated", "only_tags"],
}

updated_meme_info = {
    **meme_body,
    "info": {"description": "Updated only info"},
}
