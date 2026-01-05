#!/usr/bin/env python
"""
Script para iniciar o servidor backend e servir o chat HTML
"""
import os
import sys
import webbrowser
import threading
import time
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler
import subprocess

# Portas
BACKEND_PORT = 8000
FRONTEND_PORT = 8080

class ChatHandler(SimpleHTTPRequestHandler):
    """Handler customizado para servir o chat HTML"""
    
    def end_headers(self):
        # Adiciona headers CORS
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        super().end_headers()
    
    def do_GET(self):
        # Se for a raiz, serve o chat_whatsapp.html
        if self.path == '/' or self.path == '/index.html':
            self.path = '/chat_whatsapp.html'
        return super().do_GET()

def iniciar_servidor_frontend():
    """Inicia servidor HTTP para servir o HTML"""
    os.chdir(Path(__file__).parent)
    server = HTTPServer(('localhost', FRONTEND_PORT), ChatHandler)
    print(f"✅ Servidor frontend rodando em: http://localhost:{FRONTEND_PORT}")
    server.serve_forever()

def iniciar_servidor_backend():
    """Inicia o servidor FastAPI backend"""
    print("🚀 Iniciando servidor backend...")
    try:
        import uvicorn
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0",
            port=BACKEND_PORT,
            reload=False,
            log_level="info"
        )
    except Exception as e:
        print(f"❌ Erro ao iniciar backend: {e}")
        sys.exit(1)

def verificar_backend():
    """Verifica se o backend está respondendo"""
    import urllib.request
    import urllib.error
    
    for i in range(30):  # Tenta por 30 segundos
        try:
            urllib.request.urlopen(f'http://localhost:{BACKEND_PORT}/health', timeout=2)
            return True
        except:
            time.sleep(1)
    return False

def main():
    print("=" * 60)
    print("💬 Iniciando Chat WhatsApp - Future English")
    print("=" * 60)
    print()
    
    # Inicia servidor backend em thread separada
    backend_thread = threading.Thread(target=iniciar_servidor_backend, daemon=True)
    backend_thread.start()
    
    # Aguarda backend estar pronto
    print("⏳ Aguardando backend iniciar...")
    if verificar_backend():
        print(f"✅ Backend rodando em: http://localhost:{BACKEND_PORT}")
    else:
        print("⚠️  Backend pode não estar pronto ainda, mas continuando...")
    
    print()
    
    # Inicia servidor frontend em thread separada
    frontend_thread = threading.Thread(target=iniciar_servidor_frontend, daemon=True)
    frontend_thread.start()
    
    # Aguarda um pouco para o servidor iniciar
    time.sleep(2)
    
    # Abre o navegador
    url = f'http://localhost:{FRONTEND_PORT}'
    print(f"🌐 Abrindo navegador em: {url}")
    print()
    print("=" * 60)
    print("✅ Chat está pronto!")
    print("=" * 60)
    print()
    print("📝 Instruções:")
    print("   - O chat abrirá automaticamente no navegador")
    print("   - Digite suas mensagens como se fosse um cliente")
    print("   - Pressione Ctrl+C para encerrar")
    print()
    
    webbrowser.open(url)
    
    try:
        # Mantém o script rodando
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n👋 Encerrando servidores...")
        sys.exit(0)

if __name__ == "__main__":
    main()

