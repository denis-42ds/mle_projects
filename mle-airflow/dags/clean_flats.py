# dags/clean_flats.py

import pendulum
from airflow.models import Variable
from airflow.decorators import dag, task
from airflow.providers.telegram.hooks.telegram import TelegramHook

def send_telegram_success_message(context):
    hook = TelegramHook(telegram_conn_id=Variable.get('telegram_conn_id'),
                        chat_id=Variable.get('chat_id'))

    run_id = context['run_id']
    task_instance_key_str = context['task_instance_key_str']

    message = f'Исполнение DAG по очистке датасета {task_instance_key_str} с id={run_id} прошло успешно!'
    hook.send_message({'chat_id': Variable.get('chat_id'), 'text': message})

def send_telegram_failure_message(context):
    hook = TelegramHook(telegram_conn_id=Variable.get('telegram_conn_id'),
                        chat_id=Variable.get('chat_id'))

    run_id = context['run_id']
    task_instance_key_str = context['task_instance_key_str']

    message = f'Исполнение DAG по очистке датасета {task_instance_key_str} с id={run_id} вызвало ошибку!'
    hook.send_message({'chat_id': Variable.get('chat_id'), 'text': message})

@dag(
    schedule='@once',
    start_date=pendulum.datetime(2024, 3, 8, tz="UTC"),
    tags=["ETL"],
    on_success_callback=send_telegram_success_message,
    on_failure_callback=send_telegram_failure_message
)

def clean_flats_dataset():
    import pandas as pd
    import numpy as np
    from airflow.providers.postgres.hooks.postgres import PostgresHook

    @task()
    def create_table():
        import sqlalchemy
        from sqlalchemy import Table, Column, Integer, BigInteger, Float, Boolean, UniqueConstraint
        hook = PostgresHook('destination_db')
        db_conn = hook.get_sqlalchemy_engine()
        metadata = sqlalchemy.MetaData()

        clean_flats = Table('clean_flats', metadata,
                            Column('flat_id', Integer, primary_key=True),
                            Column('floor', Integer),
                            Column('is_apartment', Boolean),
                            Column('kitchen_area', Float),
                            Column('living_area', Float),
                            Column('rooms', Integer),
                            Column('studio', Boolean),
                            Column('total_area', Float),
                            Column('price', BigInteger),
                            Column('build_year', Integer),
                            Column('building_type_int', Integer),
                            Column('latitude', Float),
                            Column('longitude', Float),
                            Column('ceiling_height', Float),
                            Column('flats_count', Integer),
                            Column('floors_total', Integer),
                            Column('has_elevator', Boolean),
                            UniqueConstraint('flat_id', name='uq_clean_flat_id')
                           )

        if not sqlalchemy.inspect(db_conn).has_table(clean_flats.name):
            metadata.create_all(db_conn)

    @task()
    def extract():
        hook = PostgresHook('destination_db')
        conn = hook.get_conn()
        sql = f"""select * from flats_description"""
        data = pd.read_sql(sql, conn).drop(columns=['flat_id'])
        conn.close()
        return data

    @task()
    def transform(data: pd.DataFrame):
        # обработка дубликатов
        feature_cols = data.columns.tolist()
        is_duplicated_features = data.duplicated(subset=feature_cols, keep=False)
        data = data[~is_duplicated_features].reset_index(drop=True)

        # обработка пропусков
        cols_with_nans = data.isnull().sum()
        cols_with_nans = cols_with_nans[cols_with_nans > 0].index
        for col in cols_with_nans:
            if data[col].dtype in [float, int]:
                fill_value = data[col].median()
            elif data[col].dtype == 'bool':
                fill_value = data[col].mode().iloc[0]
            data[col] = data[col].fillna(fill_value)

        # обработка выбросов
        num_cols = data.select_dtypes(['float']).columns
        threshold = 1.5
        potential_outliers = pd.DataFrame()

        for col in num_cols:
            Q1 = data[col].quantile(0.25)
            Q3 = data[col].quantile(0.75)
            IQR = Q3 - Q1
            margin = threshold * IQR
            lower = Q1 - margin
            upper = Q3 + margin
            potential_outliers[col] = ~data[col].between(lower, upper)
        outliers = potential_outliers.any(axis=1)
        data = data[~outliers]
        return data

    @task()
    def load(data: pd.DataFrame):
        hook = PostgresHook('destination_db')
        hook.insert_rows(
            table= 'clean_flats',
            replace=True,
            target_fields=data.columns.tolist(),
            replace_index=['flat_id'],
            rows=data.values.tolist()
        )

    create_table()
    data = extract()
    transformed_data = transform(data)
    load(transformed_data)

clean_flats_dataset()
