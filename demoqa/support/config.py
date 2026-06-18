import os


def _env_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name, str(default)).strip().lower()
    if value in {"1", "true", "yes", "on"}:
        return True
    if value in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"Valor booleano invalido para {name}: {value!r}")


class Config:
    FRONT_BASE_URL = os.getenv("DEMOQA_FRONT_URL", "https://demoqa.com")
    API_BASE_URL = os.getenv("DEMOQA_API_URL", "https://demoqa.com")
    BROWSER = os.getenv("BROWSER", "chrome").lower()
    HEADLESS = _env_bool("HEADLESS")
    DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "15"))
    API_CONNECT_TIMEOUT = float(os.getenv("API_CONNECT_TIMEOUT", "5"))
    API_READ_TIMEOUT = float(os.getenv("API_READ_TIMEOUT", "30"))
    WINDOW_SIZE = os.getenv("WINDOW_SIZE", "1920,1080")
