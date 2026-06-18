from behave import given, then, when

from desafio_qa.pages.web_tables_page import WebTablesPage
from desafio_qa.support.data_factory import DataFactory, Employee


@given("que acesso a pagina Web Tables")
def step_open_web_tables(context):
    context.web_tables_page = WebTablesPage(context.driver)
    context.web_tables_page.open_web_tables()


@when("crio um novo registro na tabela")
def step_create_employee(context):
    context.employee = DataFactory.employee()
    context.web_tables_page.add_employee(context.employee)


@then("o registro criado deve aparecer na tabela")
def step_employee_visible(context):
    assert context.web_tables_page.filtered_table_contains(
        context.employee.email
    ), f"Registro nao encontrado: {context.employee.email}"


@when("edito o registro criado")
def step_edit_employee(context):
    context.updated_employee = Employee(
        first_name=context.employee.first_name,
        last_name=context.employee.last_name,
        email=context.employee.email,
        age="35",
        salary="9200",
        department="Quality Engineering",
    )
    context.web_tables_page.edit_employee(
        context.employee.email,
        context.updated_employee,
    )


@then("a tabela deve exibir o registro alterado")
def step_updated_employee_visible(context):
    assert context.web_tables_page.row_contains(
        context.updated_employee.email,
        context.updated_employee.salary,
        context.updated_employee.department,
    ), f"Registro editado nao encontrado: {context.updated_employee.email}"


@when("deleto o registro criado")
def step_delete_employee(context):
    context.web_tables_page.delete_employee(context.employee.email)


@then("o registro nao deve mais aparecer na tabela")
def step_employee_not_visible(context):
    assert context.web_tables_page.filtered_table_absent(
        context.employee.email
    ), f"Registro ainda presente: {context.employee.email}"


@when("crio 12 novos registros de forma dinamica")
def step_create_twelve_employees(context):
    context.bulk_prefix = (
        f"Elvis{DataFactory.unique_suffix()[-4:]}"
    )

    context.bulk_employees = DataFactory.employees(
        12,
        context.bulk_prefix,
    )

    for employee in context.bulk_employees:
        context.web_tables_page.add_employee(employee)


@then("todos os registros criados devem aparecer na tabela")
def step_all_bulk_visible(context):
    for employee in context.bulk_employees:
        assert context.web_tables_page.filtered_table_contains(
            employee.email
        ), f"Registro nao encontrado: {employee.email}"

@when("deleto todos os registros criados na execucao")
def step_delete_bulk(context):
    context.bulk_deleted = context.web_tables_page.delete_employees_by_prefix(
        context.bulk_prefix
    )

@then("nenhum registro da execucao deve permanecer na tabela")
def step_no_bulk_records(context):
    assert context.bulk_deleted, (
        f"Falha ao remover registros com prefixo {context.bulk_prefix!r}"
    )
    assert context.web_tables_page.filtered_table_absent(
        context.bulk_prefix
    ), "Ainda existem registros da execucao na tabela"
