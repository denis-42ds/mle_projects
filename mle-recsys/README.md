# Название проекта: Создание рекомендательной системы

### Описание рабочих файлов и директорий

- [run_jupyter.sh](https://github.com/denis-42ds/mle_projects/blob/master/mle-recsys/run_jupyter.sh) - скрипт для запуска тетерадки
- [requirements.txt](https://github.com/denis-42ds/mle_projects/blob/master/mle-recsys/requirements.txt) - список зависимостей, необходимых для работы проекта, а также их версии
- [services](https://github.com/denis-42ds/mle_projects/tree/master/mle-recsys/services) - директория с приложением
- [recsys_for_goodreads.ipynb](https://github.com/denis-42ds/mle_projects/blob/master/mle-recsys/recsys_for_goodreads.ipynb) - рабочая тетерадка с исследованием

### Установка зависимостей и просмотр исследования

```bash
git clone https://github.com/denis-42ds/mle_projects.git
cd mle_projects/mle-recsys
pip install -r requirements.txt
jupyter lab
```

### Запуск микросервиса для получения рекомендаций

```bash
cd services
pip install -r requirements.txt
cd app
uvicorn recommendation_service:app
```

Для просмотра документации API и совершения тестовых запросов пройти по ссылке: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
<br>Для остановки приложения: `Press CTRL+C to quit`
