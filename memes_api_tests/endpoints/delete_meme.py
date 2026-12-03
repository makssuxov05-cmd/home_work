import allure
import requests

from endpoints.endpoint import Endpoint


class DeleteMeme(Endpoint):
    @allure.step("Delete Meme")
    def delete_meme(self, id_meme):
        self.response = requests.delete(
            f"{self.url}/meme/{id_meme}", headers=self.headers
        )

        return self.response
