Smart Dairy Farm Management — Core & App Infrastructure

This repository contains the initial infrastructure for a modular Flask application.

Files added in this step:

- app/__init__.py: Minimal Flask application factory that loads configuration and initializes extensions. Blueprints will be registered by each module when implemented.
- config.py: Central configuration class (`Config`) and defaults, including a safe default SQLite `SQLALCHEMY_DATABASE_URI` pointed at `instance/app.sqlite`.
- app/extensions.py: Instances of Flask extensions (`db`, `migrate`, `login_manager`) to be initialized by the app factory.
- requirements.txt: Minimal dependency list for development.
- README.md: This file — contains high-level notes and next steps.

Next steps

- Implement the `Core & App Infrastructure` module further if you want additional config environments (development/testing/production).
- After you confirm, proceed module-by-module to add blueprints and business logic (starting with Authentication & Authorization).

How to set up locally (quick)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

You will later run the app via an entrypoint (e.g. a small `run.py` or `flask` CLI) once the factory and first blueprints are in place.
