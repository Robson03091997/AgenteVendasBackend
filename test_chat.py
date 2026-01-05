"""
Script para testar as mutations do chat
"""
import requests
import json

GRAPHQL_ENDPOINT = 'http://localhost:8000/graphql'

def test_iniciar_conversa():
    """Testa a mutation iniciarConversa"""
    query = """
    mutation {
        iniciarConversa(
            sessionId: "test-123",
            mensagemInicial: "Olá, quero aprender inglês"
        ) {
            resposta
            status {
                temperatura
                motivoTemperatura
            }
        }
    }
    """
    
    response = requests.post(
        GRAPHQL_ENDPOINT,
        json={'query': query},
        headers={'Content-Type': 'application/json'}
    )
    
    print("Status Code:", response.status_code)
    print("Response:", json.dumps(response.json(), indent=2, ensure_ascii=False))
    
    return response.json()

def test_enviar_mensagem():
    """Testa a mutation enviarMensagem"""
    query = """
    mutation {
        enviarMensagem(
            input: {
                sessionId: "test-123",
                mensagem: "Quanto custa?"
            }
        ) {
            resposta
            status {
                temperatura
                motivoTemperatura
            }
        }
    }
    """
    
    response = requests.post(
        GRAPHQL_ENDPOINT,
        json={'query': query},
        headers={'Content-Type': 'application/json'}
    )
    
    print("Status Code:", response.status_code)
    print("Response:", json.dumps(response.json(), indent=2, ensure_ascii=False))
    
    return response.json()

if __name__ == "__main__":
    print("=" * 60)
    print("Testando iniciarConversa...")
    print("=" * 60)
    test_iniciar_conversa()
    
    print("\n" + "=" * 60)
    print("Testando enviarMensagem...")
    print("=" * 60)
    test_enviar_mensagem()

