# PyCobra

**PyCobra** is a modern Python web framework inspired by **ASP.NET Core MVC / Blazor** and **Laravel**, featuring a clean MVC architecture, an expressive CLI, **CobraEntity** (EF Core-style ORM powered by `py-linq`), and **Quasar** (`.loom.py` SSR + CSR frontend engine).

## Key Features

- **MVC & Routing**: Expressive routes (`routes/web.py`), controllers, middleware pipeline, static asset serving, and clean request/response handling.
- **Quasar Frontend Engine (`.loom.py` — SSR + CSR)**:
  - **SSR (`QuasarEngine`)**: Blazor/Razor-style `@code { ... }`, Blade-style `@python ... @endpython`, `@foreach`, `@if ... @else ... @endif`, `@include`, `{{ ... }}`, and `{!! ... !!}` directives.
  - **CSR (`quasar.js`)**: Auto-injected lightweight client runtime for SPA-style navigation (`data-q-link`), async form submission (`data-q-form`), and reactive two-way data binding (`data-q-bind`, `data-q-text`).
- **Cobra CLI**:
  - Server: `cobra serve` and `cobra dev` (auto-reload on file save).
  - Code Generation: `cobra make:model`, `cobra make:controller`, `cobra make:view`, `cobra make:migration`, `cobra make:middleware`, `cobra make:service`, `cobra make:test`, and more.
  - Migrations: `cobra migrate` (with `migrations` table tracking and MySQL auto-database prompt) and `cobra migrate:fresh [Model]`.
- **CobraEntity (EF Core-style ORM)**:
  - `DbContext` & `DbSet[T]` with `py-linq` querying (`where`, `select`, `order_by`, `first_or_default`, etc.).
  - Full Python data type support (`str`, `int`, `float`, `bool`, `bytes`, `datetime`, `date`, `time`, `Decimal`, `UUID`, `dict`, `list`, `T | None`).
  - Automatic UUID (`uuid.uuid4()`) primary keys and `timestamps()` (`created_at`, `updated_at`).
  - `Field` validation (`required`, `min_length`, `max_length`, `min_value`, `max_value`, `unique`) with `ValidationError`.
  - Navigation properties (`ForeignKey`, `HasMany`, `ManyToMany`) and eager loading via `.include()`.
- **Database Drivers**: Switchable **SQLite** and **MySQL** support configured in `config/database.py`.

## Technologies Used

- **Language & Runtime**: Python 3.10+ (`wsgiref.simple_server`)
- **ORM & Querying**: `py-linq`, `sqlite3` (SQLite), `pymysql` (MySQL)
- **Frontend**: Custom `QuasarEngine` (`.loom.py`), `quasar.js` (Vanilla JS), Tailwind CSS (CDN)
- **CLI & Packaging**: `argparse`, `setuptools` (`pyproject.toml`)
- **Testing**: Python `unittest`

## Quick Start

```powershell
# Install dependencies
pip install -e .

# Run database migrations
python cobra.py migrate

# Start development server with auto-reload
python cobra.py dev
```

Open `http://127.0.0.1:8000` in your browser.

## Run Tests

```powershell
python -m unittest tests/feature/test_cobra_entity.py tests/feature/test_mvc.py
```
