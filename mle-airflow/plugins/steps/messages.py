import os
from airflow.models import Variable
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
