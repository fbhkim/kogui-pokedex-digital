# Pokédex Digital

Aplicação web para exploração e gerenciamento de Pokémon com integração à PokéAPI.

## Funcionalidades

- ✅ Autenticação JWT
- ✅ Listagem de Pokémon com filtros por geração e nome
- ✅ Sistema de favoritos
- ✅ Equipe de batalha (máximo 6 Pokémon)
- ✅ Interface responsiva com Angular Material
- ✅ Backend em Flask com SQLAlchemy
- ✅ Integração com PokéAPI

## Tecnologias

### Backend
- Python 3.9+
- Flask
- SQLAlchemy
- SQLite
- JWT Authentication
- PokéAPI Integration

### Frontend
- Angular 15+
- Angular Material
- TypeScript
- SCSS

## Instalação

### Usando Docker (Recomendado)

```bash
# Clone o repositório
git clone <repository-url>
cd pokedex-digital

# Execute com Docker Compose
docker-compose up --build
```

### Instalação Manual

#### Backend
```bash
cd backend
pip install -r requirements.txt
python run.py
```

#### Frontend
```bash
cd frontend
npm install
ng serve
```

## Uso

1. Acesse http://localhost:4200
2. Faça login ou registre-se
3. Explore os Pokémon disponíveis
4. Adicione favoritos e monte sua equipe de batalha

## Estrutura do Projeto