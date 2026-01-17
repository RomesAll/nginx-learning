FROM python:3.12-alpine
WORKDIR /app
COPY main.py .
RUN pip install fastapi uvicorn
EXPOSE 8000
CMD ["python", "main.py"]