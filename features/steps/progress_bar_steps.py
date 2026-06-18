from behave import given, then, when

from desafio_qa.pages.progress_bar_page import ProgressBarPage


@given("que acesso a pagina Progress Bar")
def step_open_progress_bar(context):
    context.progress_bar_page = ProgressBarPage(context.driver)
    context.progress_bar_page.open_progress_bar()


@when("inicio e paro a progress bar antes de ultrapassar 25 por cento")
def step_stop_progress(context):
    context.progress_value = context.progress_bar_page.stop_before_or_at(25)


@then("o valor da progress bar deve ser menor ou igual a 25 por cento")
def step_validate_progress(context):
    assert context.progress_value <= 25, f"Valor atual: {context.progress_value}"


@when("inicio novamente e aguardo chegar a 100 por cento")
def step_complete_progress(context):
    context.progress_bar_page.complete_and_reset()


@then("a progress bar deve ser resetada")
def step_validate_reset(context):
    assert context.progress_bar_page.current_value() == 0
