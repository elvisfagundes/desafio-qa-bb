# language: pt
Funcionalidade: Progress Bar
  Como usuario do DemoQA
  Quero controlar a progress bar
  Para validar parada antes de 25 por cento e reset ao final

  @front @progress
  Cenário: Parar antes de 25 por cento e resetar depois de 100 por cento
    Dado que acesso a pagina Progress Bar
    Quando inicio e paro a progress bar antes de ultrapassar 25 por cento
    Então o valor da progress bar deve ser menor ou igual a 25 por cento
    Quando inicio novamente e aguardo chegar a 100 por cento
    Então a progress bar deve ser resetada
