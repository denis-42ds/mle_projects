# docker build -t uplift-app .
# docker run -p 8000:8000 --link graphite:graphite uplift-app
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y libgomp1

COPY requirements_app.txt .
RUN pip3 install -r requirements_app.txt

COPY main.py .
COPY uplift.model .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
