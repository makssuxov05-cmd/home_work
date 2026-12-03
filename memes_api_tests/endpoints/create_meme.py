import allure
import requests

from endpoints.endpoint import Endpoint


class CreateMeme(Endpoint):
    @allure.step("Create Meme")
    def create_meme(self, body):
        self.response = requests.post(
            f"{self.url}/meme", json=body, headers=self.headers
        )
        if self.response.status_code == 200:
            self.json = self.response.json()
        return self.response

    @allure.step("Check that body has id")
    def check_body_id(self):
        assert "id" in self.json
        assert isinstance(self.json["id"], int)
