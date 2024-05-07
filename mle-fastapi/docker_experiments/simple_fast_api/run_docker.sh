# docker image build . --tag simple_fast_api:with_volume
docker image build . --tag simple_fast_api:with_env
# создание образа


# docker container run --publish 4600:1702 --volume=./speeches:/simple_fast_api/speeches simple_fast_api:with_volume
# docker container run --publish 4600:1702 --env-file .env --volume=./speeches:/simple_fast_api/speeches simple_fast_api:with_env
docker container run \
--publish 4600:1702 \
-d \
--env-file .env \
--volume=./speeches:/simple_fast_api/speeches \
simple_fast_api:with_env

# запуск контейнера с перенаправлением портов, указанием тома (speeches) и указанием файла с переменными окружения
