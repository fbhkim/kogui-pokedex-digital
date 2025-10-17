import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card';
import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { PokemonService, UserPokemon } from '../../../core/services/pokemon.service';

@Component({
  selector: 'app-battle-team',
  standalone: true,
  imports: [
    CommonModule,
    MatCardModule,
    MatIconModule,
    MatButtonModule,
    MatSnackBarModule
  ],
  templateUrl: './battle-team.component.html',
  styleUrl: './battle-team.component.scss'
})
export class BattleTeamComponent implements OnInit {
  battleTeam: UserPokemon[] = [];
  loading = false;
  maxTeamSize = 6;

  constructor(
    private pokemonService: PokemonService,
    private snackBar: MatSnackBar
  ) { }

  ngOnInit(): void {
    this.loadBattleTeam();
  }

  loadBattleTeam(): void {
    this.loading = true;
    this.pokemonService.getBattleTeam().subscribe({
      next: (response) => {
        this.battleTeam = response.battle_team;
        this.loading = false;
      },
      error: (error) => {
        console.error('Erro ao carregar equipe de batalha:', error);
        this.snackBar.open('Erro ao carregar equipe de batalha', 'Fechar', {
          duration: 3000
        });
        this.loading = false;
      }
    });
  }

  removeFromBattleTeam(pokemonId: string): void {
    this.pokemonService.removeFromBattleTeam(pokemonId).subscribe({
      next: () => {
        this.snackBar.open('Pokémon removido da equipe', 'Fechar', {
          duration: 2000
        });
        this.loadBattleTeam();
      },
      error: (error) => {
        this.snackBar.open('Erro ao remover da equipe', 'Fechar', {
          duration: 3000
        });
      }
    });
  }

  getEmptySlots(): number[] {
    const emptyCount = this.maxTeamSize - this.battleTeam.length;
    return Array(emptyCount).fill(0).map((_, i) => i);
  }
}