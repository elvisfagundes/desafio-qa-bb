# language: pt
Funcionalidade: Web Tables
  Como usuario do DemoQA
  Quero criar, editar e remover registros
  Para validar a manutencao da tabela web

  @front @table
  Cenário: Criar, editar e deletar um registro
    Dado que acesso a pagina Web Tables
    Quando crio um novo registro na tabela
    Então o registro criado deve aparecer na tabela
    Quando edito o registro criado
    Então a tabela deve exibir o registro alterado
    Quando deleto o registro criado
    Então o registro nao deve mais aparecer na tabela

  @front @table @bonus
  Cenário: Criar e remover 12 registros dinamicos
    Dado que acesso a pagina Web Tables
    Quando crio 12 novos registros de forma dinamica
    Então todos os registros criados devem aparecer na tabela
    Quando deleto todos os registros criados na execucao
    Então nenhum registro da execucao deve permanecer na tabela
