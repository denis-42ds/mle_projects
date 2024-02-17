import os
from airflow.providers.telegram.hooks.telegram import TelegramHook

def send_telegram_success_message(context):
    hook = TelegramHook(telegram_conn_id="status_bot",
                        chat_id="-1001841798624")
    
    #  dag = context['dag']
    run_id = context['run_id']
    task_instance_key_str = context['task_instance_key_str']

    message = f'Исполнение DAG {task_instance_key_str} с id={run_id} прошло успешно!'
    hook.send_message({'chat_id': "-1001841798624", 'text': message})

def send_telegram_failure_message(context):
    hook = TelegramHook(telegram_conn_id="status_bot",
                        chat_id="-1001841798624")
    
    run_id = context['run_id']
    task_instance_key_str = context['task_instance_key_str']

    message = f'Исполнение DAG {task_instance_key_str} с id={run_id} вызвало ошибку!'
    hook.send_message({'chat_id': "-1001841798624", 'text': message})
