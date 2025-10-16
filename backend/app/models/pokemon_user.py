from app import db

class PokemonUsuario(db.Model):
    __tablename__ = 'pokemon_usuario'
    
    id_pokemon_usuario = db.Column(db.Integer, primary_key=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuario.id_usuario'), nullable=False)
    id_tipo_pokemon = db.Column(db.Integer, db.ForeignKey('tipo_pokemon.id_tipo_pokemon'), nullable=False)
    codigo = db.Column(db.String(10), nullable=False)  
    imagem_url = db.Column(db.String(500))
    nome = db.Column(db.String(100), nullable=False)
    grupo_batalha = db.Column(db.Boolean, default=False)
    favorito = db.Column(db.Boolean, default=True)
    
    
    tipo_pokemon = db.relationship('TipoPokemon', backref='pokemon_usuarios')
    
    def to_dict(self):
        return {
            'id_pokemon_usuario': self.id_pokemon_usuario,
            'id_usuario': self.id_usuario,
            'id_tipo_pokemon': self.id_tipo_pokemon,
            'codigo': self.codigo,
            'imagem_url': self.imagem_url,
            'nome': self.nome,
            'grupo_batalha': self.grupo_batalha,
            'favorito': self.favorito,
            'tipo_pokemon': self.tipo_pokemon.to_dict() if self.tipo_pokemon else None
        }