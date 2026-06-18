# Desafio QA - BB

Automação do desafio técnico DemoQA, implementada em Python com Behave,
Selenium WebDriver e Requests.

## Cobertura

### API

O cenário `features/api_bookstore.feature` executa o fluxo completo em uma
única execução:

1. Cria um usuário.
2. Gera o token.
3. Confirma a autorização.
4. Lista os livros disponíveis.
5. Reserva dois livros.
6. Consulta o usuário e valida os livros reservados.
7. Remove o usuário criado no teardown.

### Frontend

- Practice Form: massa dinâmica, upload do `.txt`, submit, validação completa
  do modal e fechamento.
- Browser Windows: nova janela, mensagem, fechamento e retorno à janela
  original.
- Web Tables: criação, consulta, edição e exclusão.
- Web Tables bônus: criação dinâmica e exclusão dos 12 registros.
- Progress Bar: parada em valor menor ou igual a 25%, conclusão e reset.
- Sortable: drag and drop para a ordem `One` até `Six`.

## Arquitetura

```text
desafio_qa/
  api/                  # Clientes HTTP
  pages/                # Page Objects Selenium
  support/              # Configuração, driver e massa
features/
  steps/                # Implementações dos steps
  environment.py        # Hooks e ciclo de vida
  *.feature             # Cenários BDD
files/
  upload-desafio.txt
.github/workflows/
  qa.yml
behave.ini
requirements.txt
```

`features/environment.py` permanece na raiz de `features` por ser o local
convencional em que o Behave descobre automaticamente os hooks.

## Requisitos

- Python 3.10 ou superior. Python 3.12 é a versão utilizada no CI.
- Google Chrome instalado.
- Acesso a `https://demoqa.com`.
- Git, apenas para clonar e versionar.

O Selenium Manager, incluído no Selenium, resolve o ChromeDriver
automaticamente. Não é necessário instalar ou versionar o driver.

## Instalação

### Windows

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Execução

Suíte completa:

```bash
behave
```

Por grupo:

```bash
behave --tags=@api
behave --tags=@front
behave --tags=@form
behave --tags=@windows
behave --tags=@table
behave --tags=@progress
behave --tags=@sortable
```

Execução headless:

Windows PowerShell:

```powershell
$env:HEADLESS="true"
behave --tags=@front
```

Linux/macOS:

```bash
HEADLESS=true behave --tags=@front
```

## Evidências e relatórios

O Behave gera JUnit XML em:

```text
reports/junit/
```

Quando um cenário frontend falha, uma screenshot com timestamp UTC é salva em:

```text
screenshots/
```

## Decisões técnicas

- Page Objects concentram locators, interação e sincronização.
- Steps mantêm as asserções e a linguagem de negócio.
- Não há espera implícita nem `sleep` fixo.
- Chamadas HTTP possuem timeout de conexão e leitura.
- Cada cenário frontend recebe uma nova sessão de navegador.
- Dados recebem identificadores únicos para evitar colisões.
- Registros e usuários criados são removidos durante o próprio fluxo.
- Selenium Manager substitui dependência externa de gerenciamento de driver.

## Troubleshooting

### Chrome/driver não encontrado

Confirme que o Chrome está instalado e acessível ao usuário. O Selenium Manager
tentará obter um driver compatível na primeira execução e pode precisar de
acesso à internet.


### Logs `PHONE_REGISTRATION_ERROR`, GCM ou TensorFlow

São mensagens internas do Chrome e não representam falha do cenário. O status
do Behave e os relatórios JUnit são a fonte do resultado do teste.

## Defesa técnica

Python foi escolhido por ser a linguagem de maior domínio prático. A solução
mantém os diferenciais pedidos no desafio: BDD, execução contínua do fluxo de
API, Selenium WebDriver, Page Objects, massa dinâmica, limpeza de dados,
evidências e CI.
