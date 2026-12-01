import allure
import requests
from homework22.test_api_qwertyqa.endpoints.endpoint import Endpoint


class DeleteObject(Endpoint):
    @allure.step("Delete a post")
    def delete_object(self, post_id):
        self.response = requests.delete(f"{self.url}/{post_id}")
        return self.response
