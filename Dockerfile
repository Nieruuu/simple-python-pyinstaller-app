FROM python:3.12-slim
WORKDIR /app
COPY sources/calc.py sources/app.py ./
USER nobody
EXPOSE 8000
CMD ["python", "app.py"]
