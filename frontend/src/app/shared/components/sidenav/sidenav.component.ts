import { Component, Output, EventEmitter } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, RouterModule } from '@angular/router';
import { MatListModule } from '@angular/material/list';
import { MatIconModule } from '@angular/material/icon';
import { MatDividerModule } from '@angular/material/divider';
import { AuthService, User } from '../../../core/services/auth.service';

interface MenuItem {
  route: string;
  icon: string;
  label: string;
}

@Component({
  selector: 'app-sidenav',
  standalone: true,
  imports: [
    CommonModule,
    RouterModule,
    MatListModule,
    MatIconModule,
    MatDividerModule
  ],
  templateUrl: './sidenav.component.html',
  styleUrl: './sidenav.component.scss'
})
export class SidenavComponent {
  @Output() closeSidenav = new EventEmitter<void>();
  
  currentUser: User | null = null;
  
  menuItems: MenuItem[] = [
    { route: '/pokemon', icon: 'catching_pokemon', label: 'Pokédex' },
    { route: '/favorites', icon: 'favorite', label: 'Favoritos' },
    { route: '/battle-team', icon: 'group', label: 'Equipe de Batalha' },
    { route: '/profile', icon: 'person', label: 'Perfil' }
  ];

  constructor(
    private authService: AuthService,
    private router: Router
  ) {
    this.authService.currentUser$.subscribe(user => {
      this.currentUser = user;
    });
  }

  navigateTo(route: string): void {
    this.router.navigate([route]);
    this.closeSidenav.emit();
  }

  onNavigate(): void {
    this.closeSidenav.emit();
  }

  logout(): void {
    this.authService.logout();
    this.closeSidenav.emit();
  }
}