import allure
import requests

from test_api_qa.endpoints.endpoint import Endpoint


class DeleteObject(Endpoint):
    @allure.step("Delete a object")
    def delete_object(self, post_id):
        self.response = requests.delete(f"{self.url}/{post_id}")
        return self.response
