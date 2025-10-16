from .auth_routes import auth_bp
from .pokemon_routes import pokemon_bp

def register_blueprints(app):
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(pokemon_bp, url_prefix='/api/pokemon')