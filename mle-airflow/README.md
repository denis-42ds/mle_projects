# Проект mle-airflow - Подготовка данных с помощью Airflow
- Поднятие Docker контейнера с Apache Airflow
- Создание DAG "prepare_churn_dataset" с использованием декораторов;
- Создание DAG "alt_churn" с telegram ботом:
  - с использованием менеджера контекста `with`;
  - с использованием `PythonOperator`;
  - с использованием plugins;
- Создание DAG "clean_churn_dataset" с очисткой данных от дубликатов, пропусков и выбросов

