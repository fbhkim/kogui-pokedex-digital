import { Component, Input, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatChipsModule } from '@angular/material/chips';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { MatTooltipModule } from '@angular/material/tooltip';
import { Pokemon, PokemonService } from '../../../core/services/pokemon.service';

@Component({
  selector: 'app-pokemon-card',
  standalone: true,
  imports: [
    CommonModule,
    MatCardModule,
    MatButtonModule,
    MatIconModule,
    MatChipsModule,
    MatSnackBarModule,
    MatTooltipModule
  ],
  templateUrl: './pokemon-card.component.html',
  styleUrl: './pokemon-card.component.scss'
})
export class PokemonCardComponent {
  @Input() pokemon!: Pokemon;
  @Input() isFavorite = false;
  @Input() isInBattleTeam = false;

  private pokemonService = inject(PokemonService);
  private snackBar = inject(MatSnackBar);

  getTypeColor(type: string): string {
    const typeColors: { [key: string]: string } = {
      normal: '#A8A878',
      fire: '#F08030',
      water: '#6890F0',
      electric: '#F8D030',
      grass: '#78C850',
      ice: '#98D8D8',
      fighting: '#C03028',
      poison: '#A040A0',
      ground: '#E0C068',
      flying: '#A890F0',
      psychic: '#F85888',
      bug: '#A8B820',
      rock: '#B8A038',
      ghost: '#705898',
      dragon: '#7038F8',
      dark: '#705848',
      steel: '#B8B8D0',
      fairy: '#EE99AC'
    };
    return typeColors[type] || '#68A090';
  }

  toggleFavorite(): void {
    if (this.isFavorite) {
      this.pokemonService.removeFromFavorites(this.pokemon.id.toString()).subscribe({
        next: () => {
          this.isFavorite = false;
          this.snackBar.open('Pokémon removido dos favoritos', 'Fechar', {
            duration: 2000
          });
        },
        error: (error: any) => {
          console.error('Erro ao remover favorito:', error);
          this.snackBar.open('Erro ao remover dos favoritos', 'Fechar', {
            duration: 3000
          });
        }
      });
    } else {
      this.pokemonService.addToFavorites(this.pokemon.id.toString()).subscribe({
        next: () => {
          this.isFavorite = true;
          this.snackBar.open('Pokémon adicionado aos favoritos', 'Fechar', {
            duration: 2000
          });
        },
        error: (error: any) => {
          console.error('Erro ao adicionar favorito:', error);
          this.snackBar.open('Erro ao adicionar aos favoritos', 'Fechar', {
            duration: 3000
          });
        }
      });
    }
  }

  toggleBattleTeam(): void {
    if (this.isInBattleTeam) {
      this.pokemonService.removeFromBattleTeam(this.pokemon.id.toString()).subscribe({
        next: () => {
          this.isInBattleTeam = false;
          this.snackBar.open('Pokémon removido da equipe de batalha', 'Fechar', {
            duration: 2000
          });
        },
        error: (error: any) => {
          console.error('Erro ao remover da equipe:', error);
          this.snackBar.open('Erro ao remover da equipe de batalha', 'Fechar', {
            duration: 3000
          });
        }
      });
    } else {
      this.pokemonService.addToBattleTeam(this.pokemon.id.toString()).subscribe({
        next: () => {
          this.isInBattleTeam = true;
          this.snackBar.open('Pokémon adicionado à equipe de batalha', 'Fechar', {
            duration: 2000
          });
        },
        error: (error: any) => {
          console.error('Erro ao adicionar à equipe:', error);
          this.snackBar.open(error.error?.message || 'Erro ao adicionar à equipe de batalha', 'Fechar', {
            duration: 3000
          });
        }
      });
    }
  }

  formatPokemonName(name: string): string {
    return name.charAt(0).toUpperCase() + name.slice(1);
  }

  getPokemonNumber(): string {
    return `#${this.pokemon.id.toString().padStart(3, '0')}`;
  }
}