# PyCobra

**PyCobra** is a modern Python web framework built with a clean MVC architecture, an expressive CLI, and **CobraEntity**—an EF Core-style ORM powered by `py-linq`.

## Key Features

- **MVC & Routing**: Expressive routes, controllers, middleware pipeline, static asset serving, and a lightweight `view()` template engine.
- **Cobra CLI**: Start the server with `python cobra.py serve` or run `python cobra.py dev` for automatic reload on file save.
- **CobraEntity (EF Core-style ORM)**:
  - `DbContext` & `DbSet[T]` with `py-linq` querying (`where`, `select`, `order_by`, `first_or_default`, etc.).
  - Automatic UUID (`uuid.uuid4()`) primary keys.
  - `Field` validation (`required`, `min_length`, `max_length`, `min_value`, `max_value`) with `ValidationError`.
  - Navigation properties (`ForeignKey`, `HasMany`, `ManyToMany`) and eager loading via `.include()`.
- **Database Drivers**: Switchable **SQLite** and **MySQL** support configured in `config/database.py` and `bootstrap/app.py`.

## Quick Start

```powershell
# Install dependencies
pip install -e .

# Start development server with auto-reload
python cobra.py dev
```

Open `http://127.0.0.1:8000` in your browser.

## Run Tests

```powershell
python -m unittest tests/feature/test_cobra_entity.py tests/feature/test_mvc.py
```
