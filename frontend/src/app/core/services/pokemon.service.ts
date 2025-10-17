import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface Pokemon {
  id: number;
  name: string;
  sprites: {
    front_default: string;
    front_shiny?: string;
  };
  types: Array<{
    type: {
      name: string;
    };
  }>;
  stats: Array<{
    base_stat: number;
    stat: {
      name: string;
    };
  }>;
}

export interface PokemonListResponse {
  results: Pokemon[];
  count: number;
  next?: string;
  previous?: string;
}

export interface UserPokemon {
  id_pokemon_usuario: number;
  codigo: string;
  nome: string;
  imagem_url: string;
  favorito: boolean;
  grupo_batalha: boolean;
  tipo_pokemon: {
    descricao: string;
  };
}

@Injectable({
  providedIn: 'root'
})
export class PokemonService {
  private apiUrl = 'http://localhost:5000/api/pokemon';

  constructor(private http: HttpClient) { }

  getPokemonList(limit: number = 20, offset: number = 0, generation?: number, name?: string): Observable<PokemonListResponse> {
    let params = new HttpParams()
      .set('limit', limit.toString())
      .set('offset', offset.toString());

    if (generation) {
      params = params.set('generation', generation.toString());
    }

    if (name) {
      params = params.set('name', name);
    }

    return this.http.get<PokemonListResponse>(`${this.apiUrl}/list`, { params });
  }

  getPokemonDetails(pokemonId: string): Observable<any> {
    return this.http.get(`${this.apiUrl}/details/${pokemonId}`);
  }

  getFavorites(): Observable<{ favorites: UserPokemon[] }> {
    return this.http.get<{ favorites: UserPokemon[] }>(`${this.apiUrl}/favorites`);
  }

  addToFavorites(pokemonId: string): Observable<any> {
    return this.http.post(`${this.apiUrl}/favorites/${pokemonId}`, {});
  }

  removeFromFavorites(pokemonId: string): Observable<any> {
    return this.http.delete(`${this.apiUrl}/favorites/${pokemonId}`);
  }

  getBattleTeam(): Observable<{ battle_team: UserPokemon[] }> {
    return this.http.get<{ battle_team: UserPokemon[] }>(`${this.apiUrl}/battle-team`);
  }

  addToBattleTeam(pokemonId: string): Observable<any> {
    return this.http.post(`${this.apiUrl}/battle-team/${pokemonId}`, {});
  }

  removeFromBattleTeam(pokemonId: string): Observable<any> {
    return this.http.delete(`${this.apiUrl}/battle-team/${pokemonId}`);
  }
}