import allure
import requests

from test_api_qa.endpoints.endpoint import Endpoint


class GetObject(Endpoint):
    @allure.step("Get a object")
    def get_in_object(self, post_id):
        self.response = requests.get(f"{self.url}/{post_id}", headers=self.headers)
        self.json = self.response.json()
        return self.response

    @allure.step("Check that id is correct")
    def check_body_id(self, post_id):
        assert self.json["id"] == post_id, "ID is incorrect"
