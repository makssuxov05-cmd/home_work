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
