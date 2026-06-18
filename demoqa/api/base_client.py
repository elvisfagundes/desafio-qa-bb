import requests
from requests import Response

from desafio_qa.support.config import Config


class BaseClient:
    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = (base_url or Config.API_BASE_URL).rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
        self.timeout = (
            Config.API_CONNECT_TIMEOUT,
            Config.API_READ_TIMEOUT,
        )

    @staticmethod
    def auth_headers(token: str) -> dict[str, str]:
        return {"Authorization": f"Bearer {token}"}

    def request(self, method: str, path: str, **kwargs) -> Response:
        kwargs.setdefault("timeout", self.timeout)
        return self.session.request(
            method,
            f"{self.base_url}/{path.lstrip('/')}",
            **kwargs,
        )

    @staticmethod
    def assert_status(response: Response, expected: int) -> None:
        assert response.status_code == expected, (
            f"Status inesperado. Esperado={expected}, "
            f"Atual={response.status_code}, Body={response.text}"
        )

    def close(self) -> None:
        self.session.close()
