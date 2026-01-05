"""
Módulo do Agente de Vendas usando Google Gemini
"""
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

# Configurações Iniciais
CHAVE_API = os.getenv("GEMINI_API_KEY", "AIzaSyBSkxN7uxPvJTLn0rL9TeHNHUsngPWZxP8")
genai.configure(api_key=CHAVE_API)

# Configuração dos Modelos
configuracao_modelo = {
    "temperature": 0.7,
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 8192,
}

# Lista de modelos para tentar (em ordem de preferência)
MODELOS_DISPONIVEIS = [
    "gemini-flash-latest",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-pro-latest",
    "gemini-2.5-pro",
    "gemini-pro",
]


def obter_modelo_disponivel():
    """Lista modelos disponíveis e retorna o primeiro que funciona"""
    try:
        modelos = genai.list_models()
        modelos_nomes = [
            m.name.replace("models/", "")
            for m in modelos
            if "generateContent" in m.supported_generation_methods
        ]

        # Tenta encontrar um modelo da nossa lista de preferência
        for preferido in MODELOS_DISPONIVEIS:
            if preferido in modelos_nomes:
                return preferido

        # Se não encontrar, usa o primeiro disponível
        if modelos_nomes:
            return modelos_nomes[0]
    except Exception:
        pass

    # Fallback para o modelo mais comum
    return "gemini-pro"


MODELO_NOME = obter_modelo_disponivel()

model_vendedor = genai.GenerativeModel(
    model_name=MODELO_NOME,
    generation_config=configuracao_modelo,
    system_instruction="""
    Você é o assistente virtual de vendas da 'Future English'.
    Seu objetivo é agendar uma aula experimental.
    Seja curto, simpático e use emojis.
    1. Pergunte nome e objetivo (trabalho/viagem).
    2. Ofereça metodologia de conversação.
    3. Tente agendar a visita.
    """,
)

model_orquestrador = genai.GenerativeModel(
    model_name=MODELO_NOME,
    generation_config={"temperature": 0}  # Zero criatividade para análise fria
)


class AgenteOrquestradorGemini:
    """Classe que gerencia o agente de vendas"""

    def __init__(self, session_id: str = None, contexto_inicial: str = None):
        """
        Inicializa o agente
        
        Args:
            session_id: ID único da sessão de conversa
            contexto_inicial: Contexto inicial com informações do banco de dados
        """
        self.session_id = session_id or "default"
        self.contexto_atualizado = contexto_inicial
        self.chat_session = self._criar_chat_com_contexto(contexto_inicial)
        self.temperatura = "FRIO"
        self.motivo_temperatura = "Início da conversa"
        self.historico = []
    
    def _criar_chat_com_contexto(self, contexto: str = None):
        """Cria uma sessão de chat com contexto"""
        system_instruction_base = """
        Você é o assistente virtual de vendas da 'Future English'.
        Seu objetivo é agendar uma aula experimental.
        Seja curto, simpático e use emojis.
        1. Pergunte nome e objetivo (trabalho/viagem).
        2. Ofereça metodologia de conversação.
        3. Tente agendar a visita.
        """
        
        if contexto:
            system_instruction = system_instruction_base + "\n\n" + contexto
        else:
            system_instruction = system_instruction_base
        
        # Cria modelo com instrução atualizada
        modelo_atualizado = genai.GenerativeModel(
            model_name=MODELO_NOME,
            generation_config=configuracao_modelo,
            system_instruction=system_instruction
        )
        
        return modelo_atualizado.start_chat(history=[])

    def analisar_temperatura(self, ultima_mensagem_usuario: str):
        """
        Analisa o sentimento da mensagem do cliente
        
        Args:
            ultima_mensagem_usuario: Mensagem do cliente para análise
        """
        prompt_analise = f"""
        Analise esta mensagem de um cliente interessado em curso de inglês.
        Classifique como: QUENTE, MORNO ou FRIO.
        Responda APENAS no formato: CLASSIFICAÇÃO | MOTIVO CURTO
        
        Mensagem: "{ultima_mensagem_usuario}"
        """

        try:
            resposta = model_orquestrador.generate_content(prompt_analise)
            dados = resposta.text.split("|")

            if len(dados) >= 2:
                self.temperatura = dados[0].strip()
                self.motivo_temperatura = dados[1].strip()
            else:
                self.temperatura = "DESCONHECIDO"
                self.motivo_temperatura = resposta.text
        except Exception as e:
            print(f"Erro na análise: {e}")
            self.temperatura = "ERRO"
            self.motivo_temperatura = str(e)

    def atualizar_contexto(self, novo_contexto: str):
        """Atualiza o contexto do agente com novas informações"""
        if novo_contexto and novo_contexto != self.contexto_atualizado:
            self.contexto_atualizado = novo_contexto
            # Reinicia o chat com novo contexto, mas preserva histórico
            historico_anterior = self.chat_session.history
            self.chat_session = self._criar_chat_com_contexto(novo_contexto)
            # Restaura histórico se possível
            try:
                for msg in historico_anterior:
                    if hasattr(msg, 'role') and hasattr(msg, 'parts'):
                        if msg.role == 'user':
                            self.chat_session.send_message(msg.parts[0].text)
            except:
                pass  # Se não conseguir restaurar, continua sem histórico
    
    def gerar_resposta(self, mensagem_usuario: str) -> str:
        """
        Gera resposta do agente baseada na mensagem do usuário
        
        Args:
            mensagem_usuario: Mensagem do cliente
            
        Returns:
            Resposta do agente
        """
        # 1. Analisa a temperatura
        self.analisar_temperatura(mensagem_usuario)

        # 2. Adiciona ao histórico
        self.historico.append({"role": "user", "content": mensagem_usuario})

        # 3. Envia mensagem para o chat
        try:
            response = self.chat_session.send_message(mensagem_usuario)
            resposta_texto = response.text
        except Exception as e:
            print(f"Erro ao gerar resposta: {e}")
            resposta_texto = "Desculpe, ocorreu um erro ao processar sua mensagem. Por favor, tente novamente."

        # 4. Adiciona resposta ao histórico
        self.historico.append({"role": "assistant", "content": resposta_texto})

        return resposta_texto

    def obter_status(self) -> dict:
        """
        Retorna o status atual da conversa
        
        Returns:
            Dicionário com status da conversa
        """
        return {
            "session_id": self.session_id,
            "temperatura": self.temperatura,
            "motivo_temperatura": self.motivo_temperatura,
            "total_mensagens": len(self.historico),
        }


# Gerenciador de sessões (em produção, usar Redis ou banco de dados)
_sessoes: dict[str, AgenteOrquestradorGemini] = {}


def obter_ou_criar_agente(session_id: str) -> AgenteOrquestradorGemini:
    """
    Obtém ou cria um agente para uma sessão
    
    Args:
        session_id: ID da sessão
        
    Returns:
        Instância do agente
    """
    if session_id not in _sessoes:
        _sessoes[session_id] = AgenteOrquestradorGemini(session_id=session_id)
    return _sessoes[session_id]

