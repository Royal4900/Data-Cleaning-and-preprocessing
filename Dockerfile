FROM python:3.11-slim

WORKDIR /app

# Copy project files
COPY . /app

# Install system deps for statsmodels (lightweight)
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential libatlas-base-dev gfortran \
    && rm -rf /var/lib/apt/lists/*

# Install Python deps
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Default command: generate data and run analysis (shell form to allow && chaining)
CMD ["sh", "-c", "python \"generate_dataset (1).py\" && python \"data_analysis (1).py\""]
