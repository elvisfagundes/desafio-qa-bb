from desafio_qa.api.base_client import BaseClient


class AccountClient(BaseClient):
    def create_user(self, username: str, password: str) -> dict:
        response = self.request(
            "POST",
            "/Account/v1/User",
            json={"userName": username, "password": password},
        )
        self.assert_status(response, 201)
        body = response.json()
        assert body.get("userID"), f"userID nao retornado: {body}"
        return body

    def generate_token(self, username: str, password: str) -> dict:
        response = self.request(
            "POST",
            "/Account/v1/GenerateToken",
            json={"userName": username, "password": password},
        )
        self.assert_status(response, 200)
        body = response.json()
        assert body.get("token"), f"Token nao retornado: {body}"
        assert body.get("status") == "Success", f"Token sem sucesso: {body}"
        return body

    def is_authorized(self, username: str, password: str) -> bool:
        response = self.request(
            "POST",
            "/Account/v1/Authorized",
            json={"userName": username, "password": password},
        )
        self.assert_status(response, 200)
        return response.json() is True

    def get_user(self, user_id: str, token: str) -> dict:
        response = self.request(
            "GET",
            f"/Account/v1/User/{user_id}",
            headers=self.auth_headers(token),
        )
        self.assert_status(response, 200)
        return response.json()

    def delete_user(self, user_id: str, token: str) -> None:
        response = self.request(
            "DELETE",
            f"/Account/v1/User/{user_id}",
            headers=self.auth_headers(token),
        )
        self.assert_status(response, 204)
