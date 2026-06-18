from behave import given, then, when

from desafio_qa.pages.sortable_page import SortablePage


@given("que acesso a pagina Sortable")
def step_open_sortable(context):
    context.sortable_page = SortablePage(context.driver)
    context.sortable_page.open_sortable()
    context.expected_order = ["One", "Two", "Three", "Four", "Five", "Six"]


@when("reorganizo os elementos usando drag and drop")
def step_sort_items(context):
    context.sortable_page.sort_items(context.expected_order)


@then("os elementos devem estar na ordem crescente")
def step_validate_order(context):
    actual_order = context.sortable_page.items()
    assert actual_order == context.expected_order, (
        f"Ordem esperada={context.expected_order}, atual={actual_order}"
    )
