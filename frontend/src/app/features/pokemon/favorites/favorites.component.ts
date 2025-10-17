import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card';
import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { PokemonService, UserPokemon } from '../../../core/services/pokemon.service';

@Component({
  selector: 'app-favorites',
  standalone: true,
  imports: [
    CommonModule,
    MatCardModule,
    MatIconModule,
    MatButtonModule,
    MatSnackBarModule
  ],
  templateUrl: './favorites.component.html',
  styleUrl: './favorites.component.scss'
})
export class FavoritesComponent implements OnInit {
  favorites: UserPokemon[] = [];
  loading = false;

  constructor(
    private pokemonService: PokemonService,
    private snackBar: MatSnackBar
  ) { }

  ngOnInit(): void {
    this.loadFavorites();
  }

  loadFavorites(): void {
    this.loading = true;
    this.pokemonService.getFavorites().subscribe({
      next: (response) => {
        this.favorites = response.favorites;
        this.loading = false;
      },
      error: (error) => {
        console.error('Erro ao carregar favoritos:', error);
        this.snackBar.open('Erro ao carregar favoritos', 'Fechar', {
          duration: 3000
        });
        this.loading = false;
      }
    });
  }

  removeFavorite(pokemonId: number): void {
    this.pokemonService.removeFromFavorites(pokemonId.toString()).subscribe({
      next: () => {
        this.favorites = this.favorites.filter(fav => fav.codigo !== pokemonId.toString());
        this.snackBar.open('Pokémon removido dos favoritos', 'Fechar', {
          duration: 3000
        });
      },
      error: (error: any) => {
        console.error('Erro ao remover favorito:', error);
        this.snackBar.open('Erro ao remover favorito', 'Fechar', {
          duration: 3000
        });
      }
    });
  }

  addToBattleTeam(pokemonId: number): void {
    this.pokemonService.addToBattleTeam(pokemonId.toString()).subscribe({
      next: () => {
        this.snackBar.open('Pokémon adicionado à equipe de batalha', 'Fechar', {
          duration: 3000
        });
      },
      error: (error: any) => {
        console.error('Erro ao adicionar à equipe:', error);
        this.snackBar.open('Erro ao adicionar à equipe de batalha', 'Fechar', {
          duration: 3000
        });
      }
    });
  }
}