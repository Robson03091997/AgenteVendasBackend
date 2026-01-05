"""
Script de teste para a API GraphQL
"""
import requests
import json

URL = "http://localhost:8000/graphql"


def test_health():
    """Testa o endpoint de health check"""
    print("🔍 Testando health check...")
    response = requests.get("http://localhost:8000/health")
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.json()}\n")


def test_iniciar_conversa():
    """Testa iniciar uma conversa"""
    print("🚀 Testando iniciar conversa...")
    
    query = """
    mutation {
      iniciarConversa(
        sessionId: "teste-123"
        mensagemInicial: "Olá, vi o anúncio no Instagram"
      ) {
        resposta
        status {
          sessionId
          temperatura
          motivoTemperatura
          totalMensagens
        }
      }
    }
    """
    
    response = requests.post(URL, json={"query": query})
    data = response.json()
    
    if "errors" in data:
        print(f"❌ Erro: {data['errors']}")
    else:
        print("✅ Sucesso!")
        print(f"Resposta: {data['data']['iniciarConversa']['resposta']}")
        print(f"Temperatura: {data['data']['iniciarConversa']['status']['temperatura']}")
        print(f"Motivo: {data['data']['iniciarConversa']['status']['motivoTemperatura']}\n")
    
    return data


def test_enviar_mensagem():
    """Testa enviar uma mensagem"""
    print("💬 Testando enviar mensagem...")
    
    query = """
    mutation {
      enviarMensagem(
        input: {
          sessionId: "teste-123"
          mensagem: "Quero aprender inglês para viajar"
        }
      ) {
        resposta
        status {
          temperatura
          motivoTemperatura
          totalMensagens
        }
      }
    }
    """
    
    response = requests.post(URL, json={"query": query})
    data = response.json()
    
    if "errors" in data:
        print(f"❌ Erro: {data['errors']}")
    else:
        print("✅ Sucesso!")
        print(f"Resposta: {data['data']['enviarMensagem']['resposta']}")
        print(f"Temperatura: {data['data']['enviarMensagem']['status']['temperatura']}\n")
    
    return data


def test_status():
    """Testa verificar status"""
    print("📊 Testando verificar status...")
    
    query = """
    query {
      status(sessionId: "teste-123") {
        sessionId
        temperatura
        motivoTemperatura
        totalMensagens
      }
    }
    """
    
    response = requests.post(URL, json={"query": query})
    data = response.json()
    
    if "errors" in data:
        print(f"❌ Erro: {data['errors']}")
    else:
        print("✅ Sucesso!")
        print(json.dumps(data['data']['status'], indent=2))
        print()


def test_historico():
    """Testa obter histórico"""
    print("📜 Testando obter histórico...")
    
    query = """
    query {
      historico(sessionId: "teste-123") {
        sessionId
        mensagens {
          role
          content
          timestamp
        }
        status {
          temperatura
          totalMensagens
        }
      }
    }
    """
    
    response = requests.post(URL, json={"query": query})
    data = response.json()
    
    if "errors" in data:
        print(f"❌ Erro: {data['errors']}")
    else:
        print("✅ Sucesso!")
        historico = data['data']['historico']
        print(f"Total de mensagens: {historico['status']['totalMensagens']}")
        print(f"Temperatura: {historico['status']['temperatura']}")
        print("\nMensagens:")
        for msg in historico['mensagens']:
            print(f"  [{msg['role']}]: {msg['content'][:50]}...")
        print()


if __name__ == "__main__":
    print("=" * 60)
    print("🧪 Testes da API GraphQL - Agente de Vendas")
    print("=" * 60)
    print()
    
    try:
        test_health()
        test_iniciar_conversa()
        test_enviar_mensagem()
        test_status()
        test_historico()
        
        print("=" * 60)
        print("✅ Todos os testes concluídos!")
        print("=" * 60)
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar à API.")
        print("Certifique-se de que o servidor está rodando:")
        print("  docker-compose up")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")

