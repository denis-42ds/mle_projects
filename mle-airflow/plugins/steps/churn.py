import pandas as pd
from airflow.providers.postgres.hooks.postgres import PostgresHook

def extract(**kwargs):
    """
    Extract task
    """
    ti = kwargs['ti']
    hook = PostgresHook('source_db')
    conn = hook.get_conn()
    sql = f"""
        select
            c.customer_id, c.begin_date, c.end_date, c.type, c.paperless_billing, c.payment_method, c.monthly_charges, c.total_charges,
            i.internet_service, i.online_security, i.online_backup, i.device_protection, i.tech_support, i.streaming_tv, i.streaming_movies,
            p.gender, p.senior_citizen, p.partner, p.dependents,
            ph.multiple_lines
        from contracts as c
        left join internet as i on i.customer_id = c.customer_id
        left join personal as p on p.customer_id = c.customer_id
        left join phone as ph on ph.customer_id = c.customer_id
        """
    data = pd.read_sql(sql, conn)
    conn.close()
    ti.xcom_push('extracted_data', data)

def load(**kwargs):
    """
    Load task
    """
    ti = kwargs['ti']
    hook = PostgresHook('destination_db')
    data = ti.xcom_pull(task_ids='transform', keys='transformed_data')
    hook.insert_rows(
        table="alt_users_churn",
        replace=True,
        target_fields=data.columns.tolist(),
        replace_index=['customer_id'],
        rows=data.values.tolist()
    )

def transform(**kwargs):
    """
    Transform task
    """
    ti = kwargs['ti']
    data = ti.xcom_pull(task_ids='extract', keys='extracted_data')
        data['target'] = (data['end_date'] != 'No').astype(int)
    ti.xcom_push('transformed_data', data)
