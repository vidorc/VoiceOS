FROM python:3.12-slim
WORKDIR /app
RUN pip install fastapi uvicorn requests
COPY . /app
CMD ["uvicorn","main:app","--host","0.0.0.0","--port","3001"]
