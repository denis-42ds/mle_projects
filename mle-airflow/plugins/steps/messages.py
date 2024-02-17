import os
from tg_env import TG_CONNECTION, TG_BOT_TOKEN, TG_CHAT_ID
from airflow.providers.telegram.hooks.telegram import TelegramHook

def send_telegram_success_message(context):
    hook = TelegramHook(telegram_conn_id=TG_CONNECTION,
                        token=TG_BOT_TOKEN,
                        chat_id=TG_CHAT_ID)
    
    dag = context['dag']
    run_id = context['run_id']

    message = f'Исполнение DAG {dag} с id={run_id} прошло успешно!'
    hook.send_message({'chat_id': TG_CHAT_ID, 'text': message})

def send_telegram_failure_message(context):
    hook = TelegramHook(telegram_conn_id=TG_CONNECTION,
                        token=TG_BOT_TOKEN,
                        chat_id=TG_CHAT_ID)
    
    run_id = context['run_id']
    task_instance_key_str = context['task_instance_key_str']

    message = f'Исполнение DAG {task_instance_key_str} с id={run_id} вызвало ошибку!'
    hook.send_message({'chat_id': TG_CHAT_ID, 'text': message})
