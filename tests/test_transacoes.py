def test_criar_transacao(client):
    cliente_response = client.post(
        "/clientes/",
        json={
            "nome": "Cliente Transação",
            "email": "clientetransacao@teste.com"
        }
    )

    cliente_id = cliente_response.json()["id"]

    response = client.post(
        "/transacoes/",
        json={
            "descricao": "Salário",
            "valor": 3000.00,
            "tipo": "entrada",
            "cliente_id": cliente_id
        }
    )

    assert response.status_code == 200
    assert response.json()["descricao"] == "Salário"
    assert response.json()["valor"] == 3000.00
    assert response.json()["tipo"] == "entrada"
    assert response.json()["cliente_id"] == cliente_id


def test_listar_transacoes(client):
    response = client.get("/transacoes/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_transacao_inexistente(client):
    response = client.get("/transacoes/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Transação não encontrada"
    
    