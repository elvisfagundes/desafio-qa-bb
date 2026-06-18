from behave import given, then, when

from desafio_qa.pages.browser_windows_page import BrowserWindowsPage


@given("que acesso a pagina Browser Windows")
def step_open_browser_windows(context):
    context.browser_windows_page = BrowserWindowsPage(context.driver)
    context.browser_windows_page.open_browser_windows()
    context.original_handle = context.driver.current_window_handle


@when("clico no botao New Window")
def step_click_new_window(context):
    context.return_handle = context.browser_windows_page.open_new_window()


@then('uma nova janela deve ser aberta com a mensagem "{message}"')
def step_validate_new_window(context, message):
    assert context.driver.current_window_handle != context.original_handle, (
        "O WebDriver permaneceu na janela original."
    )
    assert context.browser_windows_page.sample_message() == message, (
        f"Mensagem esperada: {message!r}"
    )


@when("fecho a nova janela")
def step_close_window(context):
    context.browser_windows_page.close_current_and_return(context.return_handle)


@then("devo retornar para a janela original")
def step_return_original(context):
    assert context.driver.current_window_handle == context.original_handle, (
        "O WebDriver nao retornou para a janela original."
    )
