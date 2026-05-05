# Запуск тестов

1. Установить pytest:

```
pip install pytest
```

или (если используешь uv):

```
uv add pytest --dev
```

2. Запустить тесты:

```
pytest
```

При ошибке импорта:

```
PYTHONPATH=. pytest
```
