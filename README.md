# API de Gestão Financeira

API REST desenvolvida em Python com FastAPI para gerenciamento de clientes, contas e transações financeiras.

O projeto foi desenvolvido com foco no aprendizado e aplicação de conceitos de desenvolvimento backend, incluindo arquitetura em camadas, banco de dados relacional, validação de dados, tratamento de erros, testes automatizados e documentação de API.

## Funcionalidades

- Cadastro, consulta, atualização e exclusão de clientes
- Cadastro, consulta, atualização e exclusão de contas
- Cadastro, consulta, atualização e exclusão de transações
- Controle de entradas e saídas financeiras
- Consulta de saldo por cliente
- Validação de dados com Pydantic
- Tratamento de erros HTTP
- Testes automatizados com Pytest
- Documentação automática com Swagger

## Tecnologias utilizadas

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- Uvicorn

## Estrutura do projeto

```text
api-gestao-financeira/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── clientes.py
│   │   ├── contas.py
│   │   └── transacoes.py
│   │
│   └── services/
│       ├── __init__.py
│       ├── clientes_service.py
│       ├── contas_service.py
│       └── transacoes_service.py
│
├── tests/
│   ├── conftest.py
│   ├── test_clientes.py
│   ├── test_contas.py
│   └── test_transacoes.py
│
├── financeiro.db
├── pytest.ini
├── README.md
└── requirements.txt
```

## Organização da aplicação

O projeto foi organizado em camadas para separar responsabilidades e facilitar a manutenção do código.

- `main.py`: inicializa a aplicação FastAPI e registra os routers.
- `database.py`: configura a conexão com o banco de dados.
- `models.py`: define as tabelas e relacionamentos do banco com SQLAlchemy.
- `schemas.py`: define os dados de entrada e saída e as validações com Pydantic.
- `routers/`: contém as rotas HTTP da API.
- `services/`: concentra regras de negócio e operações com o banco de dados.
- `tests/`: contém os testes automatizados executados com Pytest.

## Endpoints da API

### Clientes

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/clientes/` | Cadastrar um novo cliente |
| GET | `/clientes/` | Listar todos os clientes |
| GET | `/clientes/{cliente_id}` | Buscar cliente por ID |
| PUT | `/clientes/{cliente_id}` | Atualizar cliente |
| DELETE | `/clientes/{cliente_id}` | Excluir cliente |

### Contas

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/contas/` | Cadastrar uma nova conta |
| GET | `/contas/` | Listar todas as contas |
| GET | `/contas/{conta_id}` | Buscar conta por ID |
| PUT | `/contas/{conta_id}` | Atualizar conta |
| DELETE | `/contas/{conta_id}` | Excluir conta |

### Transações

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/transacoes/` | Cadastrar uma nova transação |
| GET | `/transacoes/` | Listar todas as transações |
| GET | `/transacoes/{transacao_id}` | Buscar transação por ID |
| PUT | `/transacoes/{transacao_id}` | Atualizar transação |
| DELETE | `/transacoes/{transacao_id}` | Excluir transação |
| GET | `/transacoes/saldo/{cliente_id}` | Consultar saldo financeiro do cliente |

## Regras de negócio

A API implementa validações e regras de negócio para garantir a consistência dos dados financeiros.

- O tipo de uma transação deve ser `entrada` ou `saida`.
- O valor de uma transação deve ser maior que zero.
- O tipo de uma conta deve ser `receita` ou `despesa`.
- O valor de uma conta deve ser maior que zero.
- Descrições vazias ou contendo apenas espaços não são permitidas.
- Clientes, contas e transações inexistentes retornam erro `404`.
- E-mails duplicados não são permitidos no cadastro de clientes.
- Um cliente com registros financeiros vinculados não pode ser excluído.
- O saldo do cliente é calculado considerando o total de entradas menos o total de saídas.

## Documentação da API

Com a aplicação em execução, a documentação interativa gerada pelo FastAPI pode ser acessada pelo Swagger UI:

```text
http://127.0.0.1:8000/docs
```

A documentação permite visualizar e testar os endpoints diretamente pelo navegador.

## Como instalar e executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/Paulo-prog1978/api-gestao-financeira.git
```

> O endereço do repositório será atualizado após a publicação do projeto no GitHub.

Depois acesse a pasta:

```bash
cd api-gestao-financeira
```

### 2. Crie o ambiente virtual

```bash
python -m venv venv
```

### 3. Ative o ambiente virtual

No PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute a aplicação

```bash
uvicorn app.main:app --reload
```

A API ficará disponível em:

```text
http://127.0.0.1:8000
```

A documentação Swagger poderá ser acessada em:

```text
http://127.0.0.1:8000/docs
```

## Testes automatizados

O projeto utiliza Pytest para validar o comportamento dos principais endpoints e regras da aplicação.

Atualmente, a suíte possui **20 testes automatizados**, cobrindo funcionalidades relacionadas a clientes, contas e transações.

Para executar os testes:

```bash
python -m pytest
```

Resultado atual da suíte:

```text
20 passed
```

## Tratamento de erros

A aplicação possui tratamento para diferentes situações, incluindo:

- `400 Bad Request` para violações de regras de negócio, como e-mail duplicado
- `404 Not Found` quando um recurso não é encontrado
- `422 Unprocessable Content` para dados que não atendem às validações
- `500 Internal Server Error` para falhas inesperadas relacionadas ao banco de dados
- Uso de `rollback()` para preservar a consistência da sessão em caso de falha

## Melhorias futuras

Algumas evoluções planejadas para o projeto:

- Migração do SQLite para PostgreSQL
- Containerização da aplicação com Docker
- Autenticação e autorização de usuários
- Implementação de filtros por período
- Relatórios financeiros
- Paginação das consultas
- Deploy da API em ambiente de produção
- Integração contínua para execução automática dos testes

## Autor

**Paulo Henrique de Oliveira**

Projeto desenvolvido como parte do meu portfólio de desenvolvimento backend, com foco na aplicação prática de Python, FastAPI, APIs REST, banco de dados e testes automatizados.

