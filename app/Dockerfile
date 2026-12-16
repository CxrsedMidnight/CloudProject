FROM python:3.11-slim

WORKDIR "/Cloud Project"

COPY ./app/requirements_app.txt .

RUN pip install -r requirements_app.txt

COPY *.py .

CMD ["python", "app.py"]