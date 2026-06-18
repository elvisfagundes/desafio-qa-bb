from behave import given, then, when

from desafio_qa.api.account_client import AccountClient
from desafio_qa.api.bookstore_client import BookStoreClient
from desafio_qa.support.data_factory import DataFactory


@given("que crio um usuario valido pela API")
def step_create_user(context):
    context.account_client = AccountClient()
    context.bookstore_client = BookStoreClient()
    context.username, context.password = DataFactory.bookstore_user()

    user = context.account_client.create_user(context.username, context.password)
    context.api_user_id = user["userID"]


@when("gero um token de acesso para o usuario criado")
def step_generate_token(context):
    token_body = context.account_client.generate_token(context.username, context.password)
    context.api_token = token_body["token"]


@then("o usuario deve estar autorizado")
def step_user_authorized(context):
    assert context.account_client.is_authorized(
        context.username,
        context.password,
    ), "O usuario criado nao foi autorizado."


@when("consulto os livros disponiveis")
def step_list_books(context):
    context.available_books = context.bookstore_client.list_books()
    context.selected_isbns = [
        book["isbn"]
        for book in context.available_books[:2]
    ]
    assert len(context.selected_isbns) == 2, "A API deve possuir pelo menos dois livros."


@when("reservo dois livros para o usuario criado")
def step_reserve_books(context):
    context.bookstore_client.add_books_to_user(
        context.api_user_id,
        context.selected_isbns,
        context.api_token,
    )


@then("os detalhes do usuario devem exibir os livros reservados")
def step_user_details(context):
    user = context.account_client.get_user(context.api_user_id, context.api_token)
    returned_isbns = [book["isbn"] for book in user.get("books", [])]

    assert user["userId"] == context.api_user_id, (
        f"Usuario esperado={context.api_user_id}, "
        f"retornado={user.get('userId')}"
    )
    assert set(context.selected_isbns).issubset(set(returned_isbns)), (
        f"Livros esperados={context.selected_isbns}, retornados={returned_isbns}"
    )
