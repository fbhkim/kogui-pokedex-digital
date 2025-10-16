from app.models.pokemon_user import PokemonUsuario
from app.models.tipo_pokemon import TipoPokemon
from app.models import db
from app.services.pokeapi_service import PokeAPIService
from typing import List, Dict, Optional

class PokemonService:
    
    @staticmethod
    def add_to_favorites(user_id: int, pokemon_data: Dict) -> PokemonUsuario:
        """Adiciona um Pokémon aos favoritos do usuário"""
        
        
        existing = PokemonUsuario.query.filter_by(
            id_usuario=user_id,
            codigo=str(pokemon_data['id'])
        ).first()
        
        if existing:
            existing.favorito = True
            db.session.commit()
            return existing
        
        
        pokemon_type = pokemon_data['types'][0]['type']['name'] if pokemon_data['types'] else 'unknown'
        tipo_pokemon = TipoPokemon.query.filter_by(descricao=pokemon_type).first()
        
        if not tipo_pokemon:
            tipo_pokemon = TipoPokemon(descricao=pokemon_type)
            db.session.add(tipo_pokemon)
            db.session.flush()
        
        
        pokemon_usuario = PokemonUsuario(
            id_usuario=user_id,
            id_tipo_pokemon=tipo_pokemon.id_tipo_pokemon,
            codigo=str(pokemon_data['id']),
            nome=pokemon_data['name'],
            imagem_url=pokemon_data['sprites']['front_default'],
            favorito=True,
            grupo_batalha=False
        )
        
        db.session.add(pokemon_usuario)
        db.session.commit()
        return pokemon_usuario
    
    @staticmethod
    def remove_from_favorites(user_id: int, pokemon_id: str) -> bool:
        """Remove um Pokémon dos favoritos"""
        pokemon = PokemonUsuario.query.filter_by(
            id_usuario=user_id,
            codigo=pokemon_id
        ).first()
        
        if pokemon:
            if pokemon.grupo_batalha:
                
                pokemon.favorito = False
            else:
                
                db.session.delete(pokemon)
            
            db.session.commit()
            return True
        return False
    
    @staticmethod
    def add_to_battle_team(user_id: int, pokemon_id: str) -> bool:
        """Adiciona um Pokémon ao grupo de batalha"""
        
        
        battle_count = PokemonUsuario.query.filter_by(
            id_usuario=user_id,
            grupo_batalha=True
        ).count()
        
        if battle_count >= 6:
            raise Exception('Máximo de 6 Pokémon permitidos no grupo de batalha')
        
        pokemon = PokemonUsuario.query.filter_by(
            id_usuario=user_id,
            codigo=pokemon_id
        ).first()
        
        if pokemon:
            pokemon.grupo_batalha = True
            db.session.commit()
            return True
        return False
    
    @staticmethod
    def remove_from_battle_team(user_id: int, pokemon_id: str) -> bool:
        """Remove um Pokémon do grupo de batalha"""
        pokemon = PokemonUsuario.query.filter_by(
            id_usuario=user_id,
            codigo=pokemon_id
        ).first()
        
        if pokemon:
            pokemon.grupo_batalha = False
            if not pokemon.favorito:
                db.session.delete(pokemon)
            db.session.commit()
            return True
        return False
    
    @staticmethod
    def get_user_favorites(user_id: int) -> List[PokemonUsuario]:
        """Busca todos os favoritos do usuário"""
        return PokemonUsuario.query.filter_by(
            id_usuario=user_id,
            favorito=True
        ).all()
    
    @staticmethod
    def get_user_battle_team(user_id: int) -> List[PokemonUsuario]:
        """Busca o grupo de batalha do usuário"""
        return PokemonUsuario.query.filter_by(
            id_usuario=user_id,
            grupo_batalha=True
        ).all()