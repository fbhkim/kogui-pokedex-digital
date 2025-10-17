import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReactiveFormsModule, FormControl } from '@angular/forms';
import { MatCardModule } from '@angular/material/card';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { MatOptionModule } from '@angular/material/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatPaginatorModule, PageEvent } from '@angular/material/paginator';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { debounceTime, distinctUntilChanged } from 'rxjs/operators';

import { PokemonService, Pokemon, PokemonListResponse } from '../../../core/services/pokemon.service';
import { PokemonCardComponent } from '../pokemon-card/pokemon-card.component';

@Component({
  selector: 'app-pokemon-list',
  standalone: true,
  imports: [
    CommonModule,
    ReactiveFormsModule,
    MatCardModule,
    MatFormFieldModule,
    MatInputModule,
    MatSelectModule,
    MatOptionModule,
    MatButtonModule,
    MatIconModule,
    MatProgressSpinnerModule,
    MatPaginatorModule,
    MatSnackBarModule,
    PokemonCardComponent
  ],
  templateUrl: './pokemon-list.component.html',
  styleUrl: './pokemon-list.component.scss'
})
export class PokemonListComponent implements OnInit {
  pokemonList: Pokemon[] = [];
  loading = false;
  totalCount = 0;
  pageSize = 20;
  currentPage = 0;

  searchControl = new FormControl('');
  generationControl = new FormControl('');

  generations = [
    { value: 1, name: 'Geração I (Kanto)' },
    { value: 2, name: 'Geração II (Johto)' },
    { value: 3, name: 'Geração III (Hoenn)' },
    { value: 4, name: 'Geração IV (Sinnoh)' },
    { value: 5, name: 'Geração V (Unova)' },
    { value: 6, name: 'Geração VI (Kalos)' },
    { value: 7, name: 'Geração VII (Alola)' },
    { value: 8, name: 'Geração VIII (Galar)' }
  ];

  constructor(
    private pokemonService: PokemonService,
    private snackBar: MatSnackBar
  ) { }

  ngOnInit(): void {
    this.loadPokemon();
    this.setupSearch();
  }

  setupSearch(): void {
    this.searchControl.valueChanges.pipe(
      debounceTime(500),
      distinctUntilChanged()
    ).subscribe(() => {
      this.currentPage = 0;
      this.loadPokemon();
    });

    this.generationControl.valueChanges.subscribe(() => {
      this.currentPage = 0;
      this.loadPokemon();
    });
  }

  loadPokemon(): void {
    this.loading = true;
    const offset = this.currentPage * this.pageSize;
    const searchTerm = this.searchControl.value?.trim();
    const generation = this.generationControl.value;

    this.pokemonService.getPokemonList(
      this.pageSize,
      offset,
      generation ? +generation : undefined,
      searchTerm || undefined
    ).subscribe({
      next: (response: PokemonListResponse) => {
        this.pokemonList = response.results;
        this.totalCount = response.count;
        this.loading = false;
      },
      error: (error) => {
        console.error('Erro ao carregar Pokémon:', error);
        this.snackBar.open('Erro ao carregar Pokémon', 'Fechar', {
          duration: 3000
        });
        this.loading = false;
      }
    });
  }

  onPageChange(event: PageEvent): void {
    this.currentPage = event.pageIndex;
    this.pageSize = event.pageSize;
    this.loadPokemon();
  }

  clearFilters(): void {
    this.searchControl.setValue('');
    this.generationControl.setValue('');
    this.currentPage = 0;
    this.loadPokemon();
  }
}
