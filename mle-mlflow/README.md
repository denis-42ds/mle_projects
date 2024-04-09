# Проект mle-mlflow - Контроль за экспериментами

## Статус проекта: в работе

**Содержание**
- Сценарии развёртывания MLflow
- Принципы логирования в Mlflow
- Логирование модели в Mlflow
- Методы версионирования моделей в MLflow
- Получение результатов экспериментов из базы данных и S3
- Проведение EDA
- Кодирование признаков различных типов
- Автогенерация признаков
- Методы отбора признаков
- Подбор гиперпараметров модели:
  - Grid Search
  - Random Search
  - Optuna

## Описание рабочих файлов:
- `fit_model.py` - скрипт для обучения модели
- `mlf_experiments.ipynb` - рабочая тетрадка с исследованиями
- `requirements.txt` - библиотеки Python, необходимые для работы проекта, а также их версии
- `run_mlf_srvr_loc_psql_s3.sh` - скрипт для запуска MLflow локально с БД PostgreSQL, хранилищем S3
- `run_mlflow_server_locally.sh` - скрипт для запуска MLflow локально
- `run_mlflow_server_locally_psql_s3.sh` - скрипт для запуска MLflow локально с БД PostgreSQL, хранилищем S3
- `run_mlflow_server_locally_sqlite.sh` - скрипт для запуска MLflow локально с БД SQLite
- `assets` - директория, в которой хранятся артефакты, полученные в ходе EDA
- `fs_assets` - директория, в которой хранятся артефакты после отбора признаков

## Используемые инструменты:
- Python: joblib, mlflow, numpy, pandas, seaborn, psycopg2, matplotlib, dotenv, sklearn, catboost, autofeat, category_encoders, mlxtend, optuna
- PostgreSQL
- Jupyter lab
