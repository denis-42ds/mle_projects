# Название проекта: Создание рекомендательной системы

### Описание рабочих файлов и директорий

- [requirements.txt](https://github.com/denis-42ds/mle_projects/blob/master/mle-recsys/requirements.txt) - список зависимостей, необходимых для работы проекта, а также их версии
- [recsys_for_goodreads.ipynb](https://github.com/denis-42ds/mle_projects/blob/master/mle-recsys/recsys_for_goodreads.ipynb) - рабочая тетерадка с исследованием
- [run_jupyter.sh](https://github.com/denis-42ds/mle_projects/blob/master/mle-recsys/run_jupyter.sh) - скрипт для запуска тетерадки
- [services](https://github.com/denis-42ds/mle_projects/tree/master/mle-recsys/services) - директория с приложением

### Установка зависимостей и просмотр исследования

```bash
git clone https://github.com/denis-42ds/mle_projects.git
cd mle_projects/mle-recsys
pip install -r requirements.txt
jupyter lab
```

## Для получения рекомендаций необходимо одновременно запустить три сервиса:

### Запуск микросервиса для поиска схожих объектов

```bash
cd services
pip install -r requirements.txt
cd app
uvicorn features_service:app --port 8010
```

Для просмотра документации API и совершения тестовых запросов пройти по ссылке: [http://127.0.0.1:8010/docs](http://127.0.0.1:8010/docs)
<br>Для остановки приложения: `Press CTRL+C to quit`

### Запуск микросервиса для поиска k событий

```bash
cd services
pip install -r requirements.txt
cd app
uvicorn features_service:app --port 8020
```

Для просмотра документации API и совершения тестовых запросов пройти по ссылке: [http://127.0.0.1:8020/docs](http://127.0.0.1:8020/docs)
<br>Для остановки приложения: `Press CTRL+C to quit`

### Запуск микросервиса для получения рекомендаций (основной микросервис)

```bash
cd services
pip install -r requirements.txt
cd app
uvicorn recommendation_service:app
```

Для просмотра документации API и совершения тестовых запросов пройти по ссылке: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
<br>Для остановки приложения: `Press CTRL+C to quit`
