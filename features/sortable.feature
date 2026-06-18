# language: pt
Funcionalidade: Sortable
  Como usuario do DemoQA
  Quero reorganizar os elementos via drag and drop
  Para validar a ordenacao crescente da lista

  @front @sortable
  Cenário: Ordenar elementos em ordem crescente
    Dado que acesso a pagina Sortable
    Quando reorganizo os elementos usando drag and drop
    Então os elementos devem estar na ordem crescente
