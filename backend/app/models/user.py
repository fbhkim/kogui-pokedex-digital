from datetime import datetime
import bcrypt
from app import db

class User(db.Model):
    __tablename__ = 'usuario'
    
    id_usuario = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    login = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha = db.Column(db.String(255), nullable=False)
    dt_inclusao = db.Column(db.DateTime, default=datetime.utcnow)
    dt_alteracao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    
    pokemon_favoritos = db.relationship('PokemonUsuario', backref='usuario', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash da senha usando bcrypt"""
        self.senha = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def check_password(self, password):
        """Verifica se a senha está correta"""
        return bcrypt.checkpw(password.encode('utf-8'), self.senha.encode('utf-8'))
    
    def to_dict(self):
        return {
            'id_usuario': self.id_usuario,
            'nome': self.nome,
            'login': self.login,
            'email': self.email,
            'dt_inclusao': self.dt_inclusao.isoformat() if self.dt_inclusao else None,
            'dt_alteracao': self.dt_alteracao.isoformat() if self.dt_alteracao else None
        }