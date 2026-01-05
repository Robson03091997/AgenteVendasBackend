"""
Serviço de Autenticação
JWT simplificado para MVP (será melhorado em produção)
"""
from typing import Optional
from datetime import datetime, timedelta
from app.models import Usuario
import hashlib
import secrets


class AuthService:
    """Serviço de autenticação"""
    
    def __init__(self):
        self._usuarios: dict[str, Usuario] = {}
        self._tokens: dict[str, str] = {}  # token -> user_id
        self._secret = secrets.token_hex(32)
        self._criar_usuario_admin()
    
    def _criar_usuario_admin(self):
        """Cria usuário admin padrão"""
        admin = Usuario.criar(
            email="admin@teste.com",
            nome="Administrador",
            senha="123456",
        )
        self._usuarios[admin.id] = admin
    
    def _gerar_token(self, user_id: str) -> str:
        """Gera um token JWT simplificado"""
        # Em produção, usar PyJWT ou similar
        timestamp = datetime.now().isoformat()
        data = f"{user_id}:{timestamp}:{self._secret}"
        token = hashlib.sha256(data.encode()).hexdigest()
        self._tokens[token] = user_id
        return token
    
    def login(self, email: str, senha: str) -> Optional[tuple[str, Usuario]]:
        """
        Realiza login e retorna (token, usuario) ou None
        """
        for usuario in self._usuarios.values():
            if usuario.email == email and usuario.verificar_senha(senha):
                token = self._gerar_token(usuario.id)
                return (token, usuario)
        return None
    
    def logout(self, token: str) -> bool:
        """Remove o token (logout)"""
        if token in self._tokens:
            del self._tokens[token]
            return True
        return False
    
    def verificar_token(self, token: str) -> Optional[Usuario]:
        """Verifica se o token é válido e retorna o usuário"""
        user_id = self._tokens.get(token)
        if user_id:
            return self._usuarios.get(user_id)
        return None
    
    def obter_usuario(self, user_id: str) -> Optional[Usuario]:
        """Obtém um usuário pelo ID"""
        return self._usuarios.get(user_id)
    
    def criar_usuario(self, email: str, nome: str, senha: str) -> Usuario:
        """Cria um novo usuário"""
        # Verificar se email já existe
        for u in self._usuarios.values():
            if u.email == email:
                raise ValueError("Email já cadastrado")
        
        usuario = Usuario.criar(email=email, nome=nome, senha=senha)
        self._usuarios[usuario.id] = usuario
        return usuario


# Instância global
auth_service = AuthService()

