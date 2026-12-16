FROM python:3.11-slim

WORKDIR "/Cloud Project"

RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    libxcb1 \
    libsm6 \
    libxext6 \
    libxrender1 \
    && rm -rf /var/lib/apt/lists/*

COPY ./model/requirements_model.txt .

RUN pip install -r requirements_model.txt

COPY *.py .

CMD ["python", "communication.py"]