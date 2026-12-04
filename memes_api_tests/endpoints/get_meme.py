import allure
import requests

from endpoints.endpoint import Endpoint


class GetMeme(Endpoint):
    @allure.step("Get all memes")
    def get_all_meme(self):
        self.response = requests.get(f"{self.url}/meme", headers=self.headers)
        if self.response.status_code == 200:
            self.json = self.response.json()

        return self.response

    @allure.step("Get meme by id")
    def get_meme_by_id(self, meme_id):
        self.response = requests.get(f"{self.url}/meme/{meme_id}", headers=self.headers)

        if self.response.status_code == 200:
            self.json = self.response.json()

        return self.response
