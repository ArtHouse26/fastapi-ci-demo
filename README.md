# fastapi-ci-demo

[![CI](https://github.com/ArtHouse26/fastapi-ci-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/ArtHouse26/fastapi-ci-demo/actions/workflows/ci.yml)

Простой сервер на FastAPI с автоматической проверкой кода в GitHub Actions.

## Запуск

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Документация API: http://127.0.0.1:8000/docs

## Проверки

```bash
flake8 .
pytest -v
```
