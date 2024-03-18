import pendulum
from airflow.models import Variable
from airflow.decorators import dag, task
from airflow.providers.telegram.hooks.telegram import TelegramHook

def send_telegram_success_message(context):
    hook = TelegramHook(telegram_conn_id=Variable.get('telegram_conn_id'),
                        chat_id=Variable.get('chat_id'))

    run_id = context['run_id']
    task_instance_key_str = context['task_instance_key_str']

    message = f'Исполнение DAG {task_instance_key_str} с id={run_id} прошло успешно!'
    hook.send_message({'chat_id': Variable.get('chat_id'), 'text': message})

def send_telegram_failure_message(context):
    hook = TelegramHook(telegram_conn_id=Variable.get('telegram_conn_id'),
                        chat_id=Variable.get('chat_id'))

    run_id = context['run_id']
    task_instance_key_str = context['task_instance_key_str']

    message = f'Исполнение DAG {task_instance_key_str} с id={run_id} вызвало ошибку!'
    hook.send_message({'chat_id': Variable.get('chat_id'), 'text': message})

@dag(
    schedule='@once',
    start_date=pendulum.datetime(2024, 3, 8, tz="UTC"),
    catchup=False,
    tags=["ETL"],
    on_success_callback=send_telegram_success_message,
    on_failure_callback=send_telegram_failure_message
)

def prepare_flats_dataset():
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

        flats_description = Table('flats_description', metadata,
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
                                  UniqueConstraint('flat_id', name='uq_flat_id')
                                 )

        if not sqlalchemy.inspect(db_conn).has_table(flats_description.name):
            metadata.create_all(db_conn)

    @task()
    def extract(**kwargs):
        hook = PostgresHook('destination_db')
        conn = hook.get_conn()
        sql = f"""
                     SELECT
                         flats.id AS flat_id, floor, is_apartment, kitchen_area, living_area, rooms, studio, total_area, price,
                         build_year, building_type_int, latitude, longitude, ceiling_height, flats_count, floors_total, has_elevator
                     FROM flats
                     LEFT JOIN buildings ON buildings.id = flats.building_id
        """
        data = pd.read_sql(sql, conn)
        conn.close()
        return data

    @task()
    def transform(data: pd.DataFrame):
        data_types = {
            'flat_id': 'Int64',
            'floor': 'Int64',
            'is_apartment': 'boolean',
            'kitchen_area': 'float64',
            'living_area': 'float64',
            'rooms': 'Int64',
            'studio': 'boolean',
            'total_area': 'float64',
            'price': 'Int64',
            'build_year': 'Int64',
            'building_type_int': 'Int64',
            'latitude': 'float64',
            'longitude': 'float64',
            'ceiling_height': 'float64',
            'flats_count': 'Int64',
            'floors_total': 'Int64',
            'has_elevator': 'boolean'
        }

        for column, dtype in data_types.items():
            if column in data.columns:
                data[column] = data[column].astype(dtype)

        return data

    @task()
    def load(data: pd.DataFrame):
        hook = PostgresHook('destination_db')
        hook.insert_rows(
            table="flats_description",
            replace=True,
            target_fields=data.columns.tolist(),
            replace_index=['flat_id'],
            rows=data.values.tolist()
        )

    create_table_task = create_table()
    data = extract()
    transformed_data = transform(data)
    load(transformed_data)
prepare_flats_dataset()
