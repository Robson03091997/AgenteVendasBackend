import os
import google.generativeai as genai
from colorama import Fore, Style, init
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env (se existir)
load_dotenv()

# Configurações Iniciais
init(autoreset=True)
CHAVE_API = os.getenv("GEMINI_API_KEY", "AIzaSyBSkxN7uxPvJTLn0rL9TeHNHUsngPWZxP8")  # Pega da variável de ambiente ou usa fallback
genai.configure(api_key=CHAVE_API)

# Configuração dos Modelos
# Usaremos o 'flash' para tudo pois é rápido e gratuito no tier de dev
configuracao_modelo = {
    "temperature": 0.7,  # Criatividade para falar
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 8192,
}

# Lista de modelos para tentar (em ordem de preferência)
# Baseado nos modelos disponíveis na API
MODELOS_DISPONIVEIS = [
    "gemini-flash-latest",      # Alias para o Flash mais recente
    "gemini-2.5-flash",         # Versão mais recente do Flash
    "gemini-2.0-flash",         # Versão estável do Flash
    "gemini-pro-latest",        # Alias para o Pro mais recente
    "gemini-2.5-pro",           # Versão mais recente do Pro
    "gemini-pro",               # Fallback
]

# Função para obter modelo disponível
def obter_modelo_disponivel():
    """Lista modelos disponíveis e retorna o primeiro que funciona"""
    try:
        modelos = genai.list_models()
        modelos_nomes = [m.name.replace("models/", "") for m in modelos if "generateContent" in m.supported_generation_methods]
        
        # Tenta encontrar um modelo da nossa lista de preferência
        for preferido in MODELOS_DISPONIVEIS:
            if preferido in modelos_nomes:
                return preferido
        
        # Se não encontrar, usa o primeiro disponível
        if modelos_nomes:
            return modelos_nomes[0]
    except Exception as e:
        print(f"Aviso ao listar modelos: {e}")
    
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
    """
)

model_orquestrador = genai.GenerativeModel(
    model_name=MODELO_NOME,
    generation_config={"temperature": 0}  # Zero criatividade para análise fria
)


class AgenteOrquestradorGemini:
    def __init__(self):
        # O Gemini gerencia o histórico automaticamente com o objeto 'chat'
        self.chat_session = model_vendedor.start_chat(history=[])
        
        self.temperatura = "FRIO"
        self.motivo_temperatura = "Início da conversa"

    def analisar_temperatura(self, ultima_mensagem_usuario):
        """
        O Orquestrador analisa o sentimento.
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

    def gerar_resposta(self, mensagem_usuario):
        # 1. Analisa a temperatura (Processo paralelo/invisível ao cliente)
        self.analisar_temperatura(mensagem_usuario)
        
        # 2. Envia mensagem para o chat (O SDK gerencia o histórico)
        response = self.chat_session.send_message(mensagem_usuario)
        return response.text


# --- LOOP DO TERMINAL ---
def main():
    # Verifica se a chave da API está configurada
    if not CHAVE_API or CHAVE_API == "SUA_CHAVE_GEMINI_AQUI":
        print(f"{Fore.RED}⚠️  ATENÇÃO: Configure sua chave da API Gemini!")
        print(f"{Fore.YELLOW}Opções:")
        print(f"  1. Crie um arquivo .env com: GEMINI_API_KEY=sua_chave_aqui")
        print(f"  2. Ou exporte a variável: export GEMINI_API_KEY=sua_chave_aqui")
        print(f"  3. Ou edite diretamente o arquivo agente_vendas_gemini.py")
        print(f"\n{Fore.CYAN}Obtenha sua chave em: https://aistudio.google.com/\n")
        return
    
    try:
        agente = AgenteOrquestradorGemini()
    except Exception as e:
        print(f"{Fore.RED}Erro ao inicializar o agente: {e}")
        print(f"{Fore.YELLOW}Tentando usar modelo alternativo...")
        # Tenta com gemini-pro que é mais estável
        global MODELO_NOME, model_vendedor, model_orquestrador
        MODELO_NOME = "gemini-pro"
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
            """
        )
        model_orquestrador = genai.GenerativeModel(
            model_name=MODELO_NOME,
            generation_config={"temperature": 0}
        )
        agente = AgenteOrquestradorGemini()
    
    print(Fore.GREEN + "=== Simulador de Vendas (Backend: Google Gemini Flash) ===")
    print(f"{Fore.CYAN}Modelo em uso: {MODELO_NOME}")
    print(f"{Fore.CYAN}Sistema pronto. Digite 'sair' para encerrar.\n")
    
    # Gatilho inicial simulado
    print(f"{Fore.YELLOW}Lead: Olá, vi o anúncio no Instagram.")
    
    # Envia a primeira mensagem do lead diretamente
    mensagem_inicial = "Olá, vi o anúncio no Instagram."
    try:
        resposta_inicial = agente.gerar_resposta(mensagem_inicial)
        print(f"{Fore.GREEN}Agente IA: {resposta_inicial}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao gerar resposta inicial: {e}")
        print(f"{Fore.YELLOW}Verifique sua chave da API e tente novamente.")
        return
    print("-" * 50)

    while True:
        try:
            user_input = input(f"{Fore.YELLOW}Você (Lead): ")
            if user_input.lower() in ["sair", "exit"]:
                break
            
            # Agente responde
            resposta = agente.gerar_resposta(user_input)
            
            # Interface
            print(f"{Fore.GREEN}Agente IA: {resposta}")
            
            # Painel de Controle (Orquestrador)
            cor_temp = Fore.BLUE
            if "QUENTE" in agente.temperatura.upper(): 
                cor_temp = Fore.RED
            elif "MORNO" in agente.temperatura.upper(): 
                cor_temp = Fore.MAGENTA
            
            print(f"\n{Style.DIM}--- ANÁLISE EM TEMPO REAL ---")
            print(f"{Style.DIM}Status: {cor_temp}{agente.temperatura}")
            print(f"{Style.DIM}Motivo: {agente.motivo_temperatura}")
            print(f"{Style.DIM}-----------------------------")
            
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}Encerrando...")
            break
        except Exception as e:
            print(f"{Fore.RED}Erro: {e}")
            print(f"{Fore.YELLOW}Continuando...")


if __name__ == "__main__":
    main()

