from test_api_qa.endpoints.endpoint import Endpoint
import requests
import allure


class GetPost(Endpoint):
    @allure.step('Get a post')
    def get_in_post(self, post_id):
        self.response = requests.get(
            f'{self.url}/{post_id}',
            headers=self.headers
        )
        self.json = self.response.json()
        return self.response

    @allure.step('Check that id is correct')
    def check_body_id(self, post_id):
        assert self.json['id'] == post_id, 'ID is incorrect'


