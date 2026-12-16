FROM python:3.11-slim

WORKDIR "/Cloud Project"

COPY ./app/requirements_app.txt .
RUN pip install --no-cache-dir -r requirements_app.txt

COPY ./app/app.py .

CMD ["python", "app.py"]