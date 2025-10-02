FROM python:3.11-slim
WORKDIR /app
COPY Script.py . 
CMD ["python", "Script.py"]S
