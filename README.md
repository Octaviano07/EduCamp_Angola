# EduCamp Angola

**EduCamp Angola** é uma plataforma web em Flask que ajuda estudantes angolanos a encontrar instituições de ensino e cursos disponíveis em Angola. Esta primeira versão concentra-se em Luanda.

## Funcionalidades

- Pesquisa de instituições de ensino.
- Consulta de cursos por instituição, campus e província.
- Organização por província, município e bairro.
- Informações sobre duração e área dos cursos.
- Sugestões enviadas por utilizadores.
- Área administrativa para gerir instituições e dados.
- Diferenciação entre instituições públicas e privadas.

## Tecnologias

- Python 3
- Flask
- Jinja2
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- python-dotenv
- SQLite

## Estrutura do projeto

```text
EduCamp_Angola/
├── app/
│   ├── admin/
│   ├── courses/
│   ├── institutions/
│   ├── models/
│   ├── public/
│   ├── static/
│   ├── suggestions/
│   └── templates/
├── .env.example
├── config.py
├── create_admin.py
├── run.py
├── seed.py
└── seed_data.py
```

## Pré-requisitos

- Python 3.10 ou superior
- `pip`
- Ambiente virtual recomendado

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/Octaviano07/EduCamp_Angola.git
cd EduCamp_Angola
```

### 2. Criar o ambiente virtual

```bash
python -m venv venv
```

Ativar no Windows:

```bash
venv\Scripts\activate
```

Ativar no Linux ou macOS:

```bash
source venv/bin/activate
```

### 3. Instalar as dependências

O repositório ainda não possui um ficheiro `requirements.txt`. Instale inicialmente:

```bash
pip install Flask Flask-SQLAlchemy Flask-Login Flask-WTF python-dotenv
```

Recomenda-se criar posteriormente:

```bash
pip freeze > requirements.txt
```

### 4. Configurar o ambiente

```bash
cp .env.example .env
```

No Windows:

```bash
copy .env.example .env
```

Edite o ficheiro `.env`:

```dotenv
SECRET_KEY=uma-chave-secreta-forte
DATABASE_URL=sqlite:///educamp.db
```

## Executar a aplicação

```bash
python run.py
```

A aplicação estará disponível em:

```text
http://127.0.0.1:5000
```

> Desative o modo de depuração antes de colocar a aplicação em produção.

## Popular os dados iniciais

```bash
python seed.py
```

Este comando cria as tabelas e insere províncias, instituições, campus e cursos definidos em `seed_data.py`.

## Criar um administrador

```bash
python create_admin.py
```

Introduza o utilizador e a palavra-passe quando solicitado.

## Principais áreas

| Área | Prefixo |
|---|---|
| Páginas públicas | `/` |
| Instituições | `/instituicoes` |
| Cursos | `/cursos` |
| Sugestões | `/sugestoes` |
| Administração | `/admin` |

## Variáveis de ambiente

| Variável | Descrição | Valor padrão |
|---|---|---|
| `SECRET_KEY` | Chave de segurança do Flask | `dev-secret-key-change-in-production` |
| `DATABASE_URL` | URL da base de dados SQLAlchemy | `sqlite:///educamp.db` |

## Segurança

- Não publique o ficheiro `.env`.
- Não coloque palavras-passe ou chaves diretamente no código.
- Use uma chave forte em produção.
- Desative o modo de depuração em ambientes públicos.

## Próximos passos

- Criar `requirements.txt` ou `pyproject.toml`.
- Adicionar testes automatizados.
- Implementar migrações com Alembic/Flask-Migrate.
- Expandir a cobertura para todas as províncias.
- Melhorar filtros de pesquisa e geolocalização.
- Adicionar CI/CD e instruções de implantação.

## Como contribuir

1. Faça um fork do projeto.
2. Crie uma branch:

```bash
git checkout -b feature/minha-funcionalidade
```

3. Faça o commit das alterações:

```bash
git commit -m "Adiciona minha funcionalidade"
```

4. Envie a branch:

```bash
git push origin feature/minha-funcionalidade
```

5. Abra um Pull Request.

## Licença

Nenhuma licença foi definida no repositório. Consulte o proprietário antes de reutilizar ou distribuir o projeto comercialmente.

## Autor

[Octaviano07](https://github.com/Octaviano07)

## Repositório

<https://github.com/Octaviano07/EduCamp_Angola>