from pathlib import Path
import re
from datetime import datetime, timezone

from behave.model_core import Status
from desafio_qa.api.account_client import AccountClient
from desafio_qa.support.driver_factory import DriverFactory


def before_all(context) -> None:
    context.project_root = Path(__file__).resolve().parents[1]


def before_scenario(context, scenario) -> None:
    context.driver = None
    context.api_user_id = None
    context.api_token = None
    context.account_client = None
    context.bookstore_client = None

    if "front" in scenario.effective_tags:
        context.driver = DriverFactory.create()


def _screenshot_name(scenario_name: str) -> str:
    safe_name = re.sub(r"[^a-z0-9]+", "_", scenario_name.lower()).strip("_")
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return f"{safe_name}_{timestamp}.png"


def after_scenario(context, scenario) -> None:
    cleanup_error: Exception | None = None

    try:
        if context.api_user_id:
            client = context.account_client or AccountClient()
            token = context.api_token
            if not token:
                username = getattr(context, "username", None)
                password = getattr(context, "password", None)
                if username and password:
                    token = client.generate_token(
                        username,
                        password,
                    )["token"]
            if token:
                client.delete_user(context.api_user_id, token)
    except Exception as error:
        cleanup_error = error
    finally:
        for client_name in ("account_client", "bookstore_client"):
            client = getattr(context, client_name, None)
            if client:
                client.close()

        if context.driver:
            try:
                if scenario.status == Status.failed:
                    screenshots = context.project_root / "screenshots"
                    screenshots.mkdir(exist_ok=True)
                    context.driver.save_screenshot(
                        str(screenshots / _screenshot_name(scenario.name))
                    )
            finally:
                context.driver.quit()

    if cleanup_error:
        raise cleanup_error
