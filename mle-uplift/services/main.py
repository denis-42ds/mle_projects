# uvicorn main:app --host 0.0.0.0 --port 8000
import time
import joblib
import numpy as np
from statsd import StatsClient
from fastapi import FastAPI, Request, HTTPException

# загружаем модель
uplift_model = joblib.load('uplift.model')

# создаём приложение FastAPI
app = FastAPI(title='uplift')

stats_client = StatsClient(host="localhost", port=8125, prefix="uplift")

@app.post('/predict')
async def predict(request: Request):

    # время начала обработки запроса
    start_time = time.time()

    stats_client.incr("requests")

    try:
        data = await request.json()
    except Exception as e:
        stats_client.incr("errors.invalid_json")
        raise HTTPException(status_code=400, detail="Invalid JSON format")

    # извлекаем и преобразуем признаки
    try:
        features = data["features"]
        features = np.array(features).reshape(1, -1)
    except Exception as e:
        stats_client.incr("errors.invalid_features")
        raise HTTPException(status_code=400, detail="Invalid features format")

    # получаем предсказания
    try:
        prediction = uplift_model.predict(features)[0][0]
    except Exception as e:
        stats_client.incr("errors.model_prediction")
        raise HTTPException(status_code=500, detail="Model prediction error")

    # посчитайте время обработки запроса в секундах как разницу между текущим временем и start_time
    response_time = time.time() - start_time

    stats_client.timing("response_time", response_time)
    stats_client.incr("response_code.200")
    stats_client.gauge("predictions", prediction)

    return {'predict': prediction.tolist()}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

