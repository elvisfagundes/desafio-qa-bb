# language: pt
Funcionalidade: Practice Form
  Como usuario do DemoQA
  Quero preencher e submeter o formulario de pratica
  Para validar o envio dos dados e o popup de confirmacao

  @front @form
  Cenário: Submeter formulario com dados validos e arquivo txt
    Dado que acesso a pagina Practice Form
    Quando preencho todo o formulario com dados aleatorios validos
    E envio um arquivo txt versionado no projeto
    E submeto o formulario
    Então o popup de confirmacao deve ser exibido
    E os dados enviados devem aparecer no popup
    Quando fecho o popup
    Então devo permanecer na pagina Practice Form
