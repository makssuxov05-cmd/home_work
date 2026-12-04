import requests

from endpoints.endpoint import Endpoint


class Authorize(Endpoint):
    def create_token(self, name):
        self.response = requests.post(self.url + "/authorize", json={"name": name})
        self.json = self.response.json()
        return self.response

    def check_token(self, token):
        self.response = requests.get(self.url + f"/authorize/{token}")

        return self.response

    def get_token(self):
        return self.json["token"]

    def check_token_is_not_empty(self):
        assert self.json["token"]

    def check_invalid_token(self):
        self.response = requests.get(self.url + "/authorize/invalid_token")
        return self.response

    def create_token_without_name(self):
        self.response = requests.post(self.url + "/authorize", json={"name": ""})
        self.json = self.response.json()
        return self.response

    def create_token_not_name(self):
        self.response = requests.post(self.url + "/authorize", json={})
