from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.pokeapi_service import PokeAPIService
from app.services.pokemon_service import PokemonService

pokemon_bp = Blueprint('pokemon', __name__)

@pokemon_bp.route('/list', methods=['GET'])
def get_pokemon_list():
    """Lista Pokémon com filtros"""
    try:
        limit = request.args.get('limit', 20, type=int)
        offset = request.args.get('offset', 0, type=int)
        generation = request.args.get('generation', type=int)
        name = request.args.get('name')
        
        if name:
            
            pokemon_data = PokeAPIService.search_pokemon_by_name(name)
            return jsonify({'results': [pokemon_data], 'count': 1}), 200
        
        if generation:
            
            generation_data = PokeAPIService.get_generation_pokemon(generation)
            pokemon_list = generation_data.get('pokemon_species', [])
            
            
            detailed_pokemon = []
            for pokemon in pokemon_list[offset:offset+limit]:
                try:
                    details = PokeAPIService.get_pokemon_details(pokemon['name'])
                    detailed_pokemon.append(details)
                except:
                    continue
            
            return jsonify({
                'results': detailed_pokemon,
                'count': len(pokemon_list)
            }), 200
        
        
        pokemon_list = PokeAPIService.get_pokemon_list(limit, offset)
        
        
        detailed_pokemon = []
        for pokemon in pokemon_list['results']:
            try:
                pokemon_id = pokemon['url'].split('/')[-2]
                details = PokeAPIService.get_pokemon_details(pokemon_id)
                detailed_pokemon.append(details)
            except:
                continue
        
        return jsonify({
            'results': detailed_pokemon,
            'count': pokemon_list['count'],
            'next': pokemon_list.get('next'),
            'previous': pokemon_list.get('previous')
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Erro ao buscar Pokémon: {str(e)}'}), 500

@pokemon_bp.route('/details/<pokemon_id>', methods=['GET'])
@jwt_required()
def get_pokemon_details(pokemon_id):
    """Busca detalhes de um Pokémon específico"""
    try:
        pokemon_data = PokeAPIService.get_pokemon_details(pokemon_id)
        species_data = PokeAPIService.get_pokemon_species(pokemon_id)
        
        return jsonify({
            'pokemon': pokemon_data,
            'species': species_data
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Erro ao buscar detalhes: {str(e)}'}), 500

@pokemon_bp.route('/favorites', methods=['GET'])
@jwt_required()
def get_favorites():
    """Lista favoritos do usuário"""
    try:
        user_id = get_jwt_identity()
        favorites = PokemonService.get_user_favorites(user_id)
        
        return jsonify({
            'favorites': [fav.to_dict() for fav in favorites]
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Erro ao buscar favoritos: {str(e)}'}), 500

@pokemon_bp.route('/favorites/<pokemon_id>', methods=['POST'])
@jwt_required()
def add_to_favorites(pokemon_id):
    """Adiciona Pokémon aos favoritos"""
    try:
        user_id = get_jwt_identity()
        
        
        pokemon_data = PokeAPIService.get_pokemon_details(pokemon_id)
        
        
        pokemon_usuario = PokemonService.add_to_favorites(user_id, pokemon_data)
        
        return jsonify({
            'message': 'Pokémon adicionado aos favoritos',
            'pokemon': pokemon_usuario.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Erro ao adicionar favorito: {str(e)}'}), 500

@pokemon_bp.route('/favorites/<pokemon_id>', methods=['DELETE'])
@jwt_required()
def remove_from_favorites(pokemon_id):
    """Remove Pokémon dos favoritos"""
    try:
        user_id = get_jwt_identity()
        
        if PokemonService.remove_from_favorites(user_id, pokemon_id):
            return jsonify({'message': 'Pokémon removido dos favoritos'}), 200
        
        return jsonify({'message': 'Pokémon não encontrado nos favoritos'}), 404
        
    except Exception as e:
        return jsonify({'message': f'Erro ao remover favorito: {str(e)}'}), 500

@pokemon_bp.route('/battle-team', methods=['GET'])
@jwt_required()
def get_battle_team():
    """Lista equipe de batalha do usuário"""
    try:
        user_id = get_jwt_identity()
        battle_team = PokemonService.get_user_battle_team(user_id)
        
        return jsonify({
            'battle_team': [pokemon.to_dict() for pokemon in battle_team]
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Erro ao buscar equipe de batalha: {str(e)}'}), 500

@pokemon_bp.route('/battle-team/<pokemon_id>', methods=['POST'])
@jwt_required()
def add_to_battle_team(pokemon_id):
    """Adiciona Pokémon à equipe de batalha"""
    try:
        user_id = get_jwt_identity()
        
        if PokemonService.add_to_battle_team(user_id, pokemon_id):
            return jsonify({'message': 'Pokémon adicionado à equipe de batalha'}), 200
        
        return jsonify({'message': 'Pokémon não encontrado nos favoritos'}), 404
        
    except Exception as e:
        return jsonify({'message': f'Erro ao adicionar à equipe: {str(e)}'}), 500

@pokemon_bp.route('/battle-team/<pokemon_id>', methods=['DELETE'])
@jwt_required()
def remove_from_battle_team(pokemon_id):
    """Remove Pokémon da equipe de batalha"""
    try:
        user_id = get_jwt_identity()
        
        if PokemonService.remove_from_battle_team(user_id, pokemon_id):
            return jsonify({'message': 'Pokémon removido da equipe de batalha'}), 200
        
        return jsonify({'message': 'Pokémon não encontrado na equipe'}), 404
        
    except Exception as e:
        return jsonify({'message': f'Erro ao remover da equipe: {str(e)}'}), 500