import requests
from typing import Dict, List, Optional

class PokeAPIService:
    BASE_URL = 'https://pokeapi.co/api/v2'
    
    @classmethod
    def get_pokemon_list(cls, limit: int = 20, offset: int = 0) -> Dict:
        """Busca lista de Pokémon da PokéAPI"""
        try:
            response = requests.get(f'{cls.BASE_URL}/pokemon', params={
                'limit': limit,
                'offset': offset
            })
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise Exception(f'Erro ao buscar lista de Pokémon: {str(e)}')
    
    @classmethod
    def get_pokemon_details(cls, pokemon_id: str) -> Dict:
        """Busca detalhes de um Pokémon específico"""
        try:
            response = requests.get(f'{cls.BASE_URL}/pokemon/{pokemon_id}')
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise Exception(f'Erro ao buscar detalhes do Pokémon: {str(e)}')
    
    @classmethod
    def get_pokemon_species(cls, pokemon_id: str) -> Dict:
        """Busca informações da espécie do Pokémon"""
        try:
            response = requests.get(f'{cls.BASE_URL}/pokemon-species/{pokemon_id}')
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise Exception(f'Erro ao buscar espécie do Pokémon: {str(e)}')
    
    @classmethod
    def get_generation_pokemon(cls, generation_id: int) -> Dict:
        """Busca Pokémon de uma geração específica"""
        try:
            response = requests.get(f'{cls.BASE_URL}/generation/{generation_id}')
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise Exception(f'Erro ao buscar Pokémon da geração: {str(e)}')
    
    @classmethod
    def search_pokemon_by_name(cls, name: str) -> Dict:
        """Busca Pokémon por nome"""
        try:
            response = requests.get(f'{cls.BASE_URL}/pokemon/{name.lower()}')
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise Exception(f'Pokémon não encontrado: {str(e)}')