def test_rota_inicial(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["mensagem"] == "API de Gestão Financeira funcionando!"


def test_criar_cliente(client):
    response = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Teste",
            "email": "teste@teste.com"
        }
    )

    assert response.status_code == 200
    assert response.json()["nome"] == "Cliente Teste"
    assert response.json()["email"] == "teste@teste.com"


def test_listar_clientes(client):
    response = client.get("/clientes/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_buscar_cliente_por_id(client):
    response_criacao = client.post(
        "/clientes/",
        json={
            "nome": "João Teste",
            "email": "joao@teste.com"
        }
    )

    cliente_criado = response_criacao.json()
    cliente_id = cliente_criado["id"]

    response_busca = client.get(
        f"/clientes/{cliente_id}"
    )

    assert response_busca.status_code == 200
    assert response_busca.json()["id"] == cliente_id
    assert response_busca.json()["nome"] == "João Teste"
    assert response_busca.json()["email"] == "joao@teste.com"


def test_buscar_cliente_inexistente(client):
    response = client.get("/clientes/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Cliente não encontrado"


def test_atualizar_cliente(client):
    response_criacao = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Antigo",
            "email": "antigo@teste.com"
        }
    )

    cliente_id = response_criacao.json()["id"]

    response_atualizacao = client.put(
        f"/clientes/{cliente_id}",
        json={
            "nome": "Cliente Atualizado",
            "email": "atualizado@teste.com"
        }
    )

    assert response_atualizacao.status_code == 200
    assert response_atualizacao.json()["id"] == cliente_id
    assert response_atualizacao.json()["nome"] == "Cliente Atualizado"
    assert response_atualizacao.json()["email"] == "atualizado@teste.com"


def test_excluir_cliente(client):
    response_criacao = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Excluir",
            "email": "excluir@teste.com"
        }
    )

    cliente_id = response_criacao.json()["id"]

    response_exclusao = client.delete(
        f"/clientes/{cliente_id}"
    )

    assert response_exclusao.status_code == 200
    assert (
        response_exclusao.json()["mensagem"]
        == "Cliente excluído com sucesso"
    )

    response_busca = client.get(
        f"/clientes/{cliente_id}"
    )

    assert response_busca.status_code == 404


def test_email_invalido(client):
    response = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Inválido",
            "email": "email-invalido"
        }
    )

    assert response.status_code == 422


def test_email_duplicado(client):
    cliente = {
        "nome": "Cliente Duplicado",
        "email": "duplicado@teste.com"
    }

    primeira_resposta = client.post(
        "/clientes/",
        json=cliente
    )

    segunda_resposta = client.post(
        "/clientes/",
        json=cliente
    )

    assert primeira_resposta.status_code == 200
    assert segunda_resposta.status_code == 400
    assert segunda_resposta.json()["detail"] == "Email já cadastrado"
    
        