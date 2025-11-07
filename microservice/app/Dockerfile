FROM python:3.12-alpine

RUN adduser --disabled-password --gecos '' litestaruser

WORKDIR /opt/microservice

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chown -R litestaruser:litestaruser /opt/microservice

USER litestaruser

CMD ["granian", "--interface", "asgi", "app.application:application", "--host", "0.0.0.0", "--port", "5000"]
