# language: pt
Funcionalidade: Browser Windows
  Como usuario do DemoQA
  Quero abrir uma nova janela
  Para validar a mensagem exibida e retornar para a janela original

  @front @windows
  Cenário: Abrir nova janela, validar mensagem e fechar
    Dado que acesso a pagina Browser Windows
    Quando clico no botao New Window
    Então uma nova janela deve ser aberta com a mensagem "This is a sample page"
    Quando fecho a nova janela
    Então devo retornar para a janela original
