# language: pt
Funcionalidade: Fluxo de reserva de livros via API
  Como avaliador do desafio
  Quero validar o fluxo completo da Book Store pelo Swagger
  Para garantir que usuario, token, autorizacao e reserva de livros funcionem em conjunto

  @api
  Cenário: Criar usuario, autorizar, reservar dois livros e consultar detalhes
    Dado que crio um usuario valido pela API
    Quando gero um token de acesso para o usuario criado
    Então o usuario deve estar autorizado
    Quando consulto os livros disponiveis
    E reservo dois livros para o usuario criado
    Então os detalhes do usuario devem exibir os livros reservados
