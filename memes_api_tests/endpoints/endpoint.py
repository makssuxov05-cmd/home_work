import allure


class Endpoint:
    url = "http://memesapi.course.qa-practice.com"
    response = None
    json = None

    def __init__(self, token=None):
        self.token = token
        self.headers = {}
        if token:
            self.headers["Authorization"] = token

    # Status code checks

    @allure.step("Check that status code is 200")
    def check_status_code(self):
        assert self.response.status_code == 200

    @allure.step("Check that status code is 401")
    def check_status_code_unauthorized(self):
        assert self.response.status_code == 401

    @allure.step("Check that status code is 404")
    def check_status_code_not_found(self):
        assert self.response.status_code == 404

    @allure.step("Check that status code is 405")
    def check_status_code_not_allowed(self):
        assert self.response.status_code == 405

    @allure.step("Check that status code is 400")
    def check_status_code_bad_request(self):
        assert self.response.status_code == 400

    # Response body checks

    @allure.step("Check that text is correct")
    def check_body_text(self, body):
        assert self.json["text"] == body["text"]

    @allure.step("Check that URL is correct")
    def check_body_url(self, body):
        assert self.json["url"] == body["url"]

    @allure.step("Check that tags are correct")
    def check_body_tags(self, body):
        assert self.json["tags"] == body["tags"]

    @allure.step("Check that info is correct")
    def check_body_info(self, body):
        assert self.json["info"] == body["info"]

    @allure.step("Check that id is correct")
    def check_body_id(self, meme_id):
        assert int(self.json["id"]) == meme_id, "ID is incorrect"

    @allure.step("Check that response is a list")
    def check_body_is_list(self):
        assert isinstance(self.json["data"], list), "Response data is not a list"

    @allure.step("Check that response is a dict")
    def check_body_in_dict(self):
        assert isinstance(self.json, dict)

    @allure.step("Check that response has id")
    def check_body_has_id(self):
        assert "id" in self.json
        assert isinstance(
            self.json["id"], int
        )  # для post отдельная, check_body_id мы ещё не знаем, каким будет ID
