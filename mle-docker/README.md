Микросервис для запуска ML-модели 

Пример запуска:

```bash
docker container run --publish 4601:8081 --volume=./models:/churn_app/models   --env-file .env churn_app:first_run
```
Для просмотра документации API и совершения тестовых запросов зайти на  http://127.0.0.1:8081/docs

