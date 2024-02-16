import os
from dotenv import load_dotenv
from airflow.providers.telegram.hooks.telegram import TelegramHook

def send_telegram_success_message(context):
    hook = TelegramHook(telegram_conn_id='test',
                        token=os.getenv('BOT_TOKEN'),
                        chat_id=os.getenv('CHAT_ID'))
    
    dag = context['dag']
    run_id = context['run_id']

    message = f'Исполнение DAG {dag} с id={run_id} прошло успешно!'
    hook.send_message({'chat_id': os.getenv('CHAT_ID'), 'text': message})

def send_telegram_failure_message(context):
    hook = TelegramHook(telegram_conn_id='test',
                        token=os.getenv('BOT_TOKEN'),
                        chat_id=os.getenv('CHAT_ID'))
    
    run_id = context['run_id']
    task_instance_key_str = context['task_instance_key_str']

    message = f'Исполнение DAG {task_instance_key_str} с id={run_id} вызвало ошибку!'
    hook.send_message({'chat_id': os.getenv('CHAT_ID'), 'text': message})
