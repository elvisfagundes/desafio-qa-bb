from behave import given, then, when

from desafio_qa.pages.practice_form_page import PracticeFormPage
from desafio_qa.support.data_factory import DataFactory


@given("que acesso a pagina Practice Form")
def step_open_practice_form(context):
    context.practice_form_page = PracticeFormPage(context.driver)
    context.practice_form_page.open_practice_form()


@when("preencho todo o formulario com dados aleatorios validos")
def step_fill_form(context):
    context.student = DataFactory.student()
    context.upload_file = context.project_root / "files" / "upload-desafio.txt"
    context.practice_form_page.fill_form(context.student)


@when("envio um arquivo txt versionado no projeto")
def step_upload_file(context):
    context.practice_form_page.upload_picture(context.upload_file)


@when("submeto o formulario")
def step_submit_form(context):
    context.practice_form_page.submit()


@then("o popup de confirmacao deve ser exibido")
def step_modal_displayed(context):
    assert (
        context.practice_form_page.modal_title()
        == "Thanks for submitting the form"
    )


@then("os dados enviados devem aparecer no popup")
def step_modal_data(context):
    student = context.student
    values = context.practice_form_page.modal_values()
    expected = {
        "Student Name": f"{student.first_name} {student.last_name}",
        "Student Email": student.email,
        "Gender": student.gender,
        "Mobile": student.mobile,
        "Date of Birth": (
            f"{student.birth_day:02d} "
            f"{student.birth_month},{student.birth_year}"
        ),
        "Subjects": student.subject,
        "Hobbies": student.hobby,
        "Picture": context.upload_file.name,
        "Address": student.address,
        "State and City": f"{student.state} {student.city}",
    }

    for label, expected_value in expected.items():
        assert values.get(label) == expected_value, (
            f"Campo {label!r}: esperado={expected_value!r}, "
            f"atual={values.get(label)!r}"
        )


@when("fecho o popup")
def step_close_modal(context):
    context.practice_form_page.close_modal()


@then("devo permanecer na pagina Practice Form")
def step_stay_form(context):
    assert context.practice_form_page.is_form_displayed()
    assert "automation-practice-form" in context.driver.current_url
