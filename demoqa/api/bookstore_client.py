from desafio_qa.api.base_client import BaseClient


class BookStoreClient(BaseClient):
    def list_books(self) -> list[dict]:
        response = self.request("GET", "/BookStore/v1/Books")
        self.assert_status(response, 200)
        books = response.json().get("books", [])
        assert books, "A API nao retornou livros disponiveis."
        return books

    def add_books_to_user(
        self,
        user_id: str,
        isbns: list[str],
        token: str,
    ) -> dict:
        response = self.request(
            "POST",
            "/BookStore/v1/Books",
            headers=self.auth_headers(token),
            json={
                "userId": user_id,
                "collectionOfIsbns": [{"isbn": isbn} for isbn in isbns],
            },
        )
        self.assert_status(response, 201)
        return response.json()
