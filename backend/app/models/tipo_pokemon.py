from app import db

class TipoPokemon(db.Model):
    __tablename__ = 'tipo_pokemon'
    
    id_tipo_pokemon = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(50), nullable=False)
    
    def to_dict(self):
        return {
            'id_tipo_pokemon': self.id_tipo_pokemon,
            'descricao': self.descricao
        }