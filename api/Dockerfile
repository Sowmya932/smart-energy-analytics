FROM python:3.11-slim
WORKDIR /app
COPY ../src ./src
COPY main.py ./main.py
COPY config.yaml ./config.yaml
RUN pip install --upgrade pip
RUN pip install fastapi uvicorn joblib boto3 pandas scikit-learn pyyaml
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
