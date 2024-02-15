from airflow.providers.telegram.hooks.telegram import TelegramHook

def send_telegram_success_message(context):
    hook = TelegramHook(telegram_conn_id='test',
                        token='{6945362171:AAExOLCKY6w-Hb0xzgF38LBP77FvoTrmh5g}',
                        chat_id='{-4183938979}')
    
    dag = context['dag']
    run_id = context['run_id']

    message = f'Исполнение DAG {dag} с id={run_id} прошло успешно!'
    hook.send_message({'chat_id': '{-4183938979}', 'text': message})

def send_telegram_failure_message(context):
    hook = TelegramHook(telegram_conn_id='test',
                        token='{6945362171:AAExOLCKY6w-Hb0xzgF38LBP77FvoTrmh5g}',
                        chat_id='{-4183938979}')
    
    run_id = context['run_id']
    task_instance_key_str = context['task_instance_key_str']

    message = f'Исполнение DAG {task_instance_key_str} с id={run_id} вызвало ошибку!'
    hook.send_message({'chat_id': '{-4183938979}', 'text': message})
