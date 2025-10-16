from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_migrate import Migrate
from config import config

db = SQLAlchemy()
jwt = JWTManager()
migrate = Migrate()

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    
    db.init_app(app)
    jwt.init_app(app)
    CORS(app)
    migrate.init_app(app, db)
    
    
    from app.models import User, PokemonUsuario, TipoPokemon
    
    
    from app.routes import register_blueprints
    register_blueprints(app)
    
    
    with app.app_context():
        db.create_all()
        
        
        tipos_basicos = [
            'normal', 'fire', 'water', 'electric', 'grass', 'ice',
            'fighting', 'poison', 'ground', 'flying', 'psychic',
            'bug', 'rock', 'ghost', 'dragon', 'dark', 'steel', 'fairy'
        ]
        
        for tipo in tipos_basicos:
            if not TipoPokemon.query.filter_by(descricao=tipo).first():
                novo_tipo = TipoPokemon(descricao=tipo)
                db.session.add(novo_tipo)
        
        db.session.commit()
    
    return app