def test_criar_conta(client):
    cliente_response = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Conta",
            "email": "clienteconta@teste.com"
        }
    )

    cliente_id = cliente_response.json()["id"]

    response = client.post(
        "/contas/",
        json={
            "descricao": "Conta de energia",
            "valor": 189.90,
            "tipo": "despesa",
            "paga": False,
            "cliente_id": cliente_id
        }
    )

    assert response.status_code == 200
    assert response.json()["descricao"] == "Conta de energia"
    assert response.json()["valor"] == 189.90
    assert response.json()["tipo"] == "despesa"
    assert response.json()["paga"] is False
    assert response.json()["cliente_id"] == cliente_id


def test_listar_contas(client):
    cliente_response = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Lista",
            "email": "clientelista@teste.com"
        }
    )

    cliente_id = cliente_response.json()["id"]

    client.post(
        "/contas/",
        json={
            "descricao": "Internet",
            "valor": 120.00,
            "tipo": "despesa",
            "paga": False,
            "cliente_id": cliente_id
        }
    )

    response = client.get("/contas/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1
    
def test_buscar_conta_por_id(client):
    cliente_response = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Busca",
            "email": "clientebusca@teste.com"
        }
    )

    cliente_id = cliente_response.json()["id"]

    conta_response = client.post(
        "/contas/",
        json={
            "descricao": "Aluguel",
            "valor": 1500.00,
            "tipo": "despesa",
            "paga": False,
            "cliente_id": cliente_id
        }
    )

    conta_id = conta_response.json()["id"]

    response = client.get(
        f"/contas/{conta_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == conta_id
    assert response.json()["descricao"] == "Aluguel"
    assert response.json()["valor"] == 1500.00
    assert response.json()["tipo"] == "despesa"
    assert response.json()["paga"] is False
    assert response.json()["cliente_id"] == cliente_id

def test_buscar_conta_inexistente(client):
    response = client.get("/contas/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Conta não encontrada"
    
def test_atualizar_conta(client):
    cliente_response = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Atualização",
            "email": "clienteatualizacao@teste.com"
        }
    )

    cliente_id = cliente_response.json()["id"]

    conta_response = client.post(
        "/contas/",
        json={
            "descricao": "Conta Antiga",
            "valor": 100.00,
            "tipo": "despesa",
            "paga": False,
            "cliente_id": cliente_id
        }
    )

    conta_id = conta_response.json()["id"]

    response = client.put(
        f"/contas/{conta_id}",
        json={
            "descricao": "Conta Atualizada",
            "valor": 250.00,
            "tipo": "despesa",
            "paga": True,
            "cliente_id": cliente_id
        }
    )

    assert response.status_code == 200
    assert response.json()["id"] == conta_id
    assert response.json()["descricao"] == "Conta Atualizada"
    assert response.json()["valor"] == 250.00
    assert response.json()["tipo"] == "despesa"
    assert response.json()["paga"] is True
    assert response.json()["cliente_id"] == cliente_id

def test_excluir_conta(client):
    cliente_response = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Exclusão",
            "email": "clienteexclusao@teste.com"
        }
    )

    cliente_id = cliente_response.json()["id"]

    conta_response = client.post(
        "/contas/",
        json={
            "descricao": "Conta para excluir",
            "valor": 300.00,
            "tipo": "despesa",
            "paga": False,
            "cliente_id": cliente_id
        }
    )

    conta_id = conta_response.json()["id"]

    response_exclusao = client.delete(
        f"/contas/{conta_id}"
    )

    assert response_exclusao.status_code == 200
    assert (
        response_exclusao.json()["mensagem"]
        == "Conta excluída com sucesso"
    )

    response_busca = client.get(
        f"/contas/{conta_id}"
    )

    assert response_busca.status_code == 404
    assert response_busca.json()["detail"] == "Conta não encontrada"

def test_criar_conta_cliente_inexistente(client):
    response = client.post(
        "/contas/",
        json={
            "descricao": "Conta inválida",
            "valor": 100.00,
            "tipo": "despesa",
            "paga": False,
            "cliente_id": 9999
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Cliente não encontrado"


def test_atualizar_conta_cliente_inexistente(client):
    cliente_response = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Conta",
            "email": "clientecontaregra@teste.com"
        }
    )

    cliente_id = cliente_response.json()["id"]

    conta_response = client.post(
        "/contas/",
        json={
            "descricao": "Conta válida",
            "valor": 150.00,
            "tipo": "despesa",
            "paga": False,
            "cliente_id": cliente_id
        }
    )

    conta_id = conta_response.json()["id"]

    response = client.put(
        f"/contas/{conta_id}",
        json={
            "descricao": "Conta Atualizada",
            "valor": 200.00,
            "tipo": "despesa",
            "paga": True,
            "cliente_id": 9999
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Cliente não encontrado"

                
           