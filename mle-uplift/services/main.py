# uvicorn main:app --host 0.0.0.0 --port 5000
import joblib
import uvicorn
import numpy as np
from fastapi import FastAPI, Request

# загрузите модель из файла выше
uplift_model = joblib.load('uplift.model')

# создаём приложение FastAPI
app = FastAPI(title='uplift')

@app.post('/predict')
async def predict(request: Request):
    data = await request.json()

    features = data.get("features")

    if features is None or len(features) != len(feature_cols):
        return {"error": "Invalid input data"}

    # получаем предсказания
    prediction = uplift_model.predict(np.array(features).reshape(1, -1))[:,1]

    return {'predict': prediction.tolist()}

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=5000)
