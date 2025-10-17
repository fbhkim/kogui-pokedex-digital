import { Routes } from '@angular/router';

export const routes: Routes = [
  { path: '', redirectTo: '/pokemon', pathMatch: 'full' },
  { path: 'login', loadComponent: () => import('./features/auth/login/login.component').then(m => m.LoginComponent) },
  { path: 'pokemon', loadComponent: () => import('./features/pokemon/pokemon-list/pokemon-list.component').then(m => m.PokemonListComponent) },
  { path: 'favorites', loadComponent: () => import('./features/pokemon/favorites/favorites.component').then(m => m.FavoritesComponent) },
  { path: 'battle-team', loadComponent: () => import('./features/pokemon/battle-team/battle-team.component').then(m => m.BattleTeamComponent) }
];
