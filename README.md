# World Happiness Explorer — Frontend

## Overview

An interactive Streamlit dashboard for exploratory data analysis of the World Happiness dataset, developed for the 3R course final project.

The frontend sends uploaded CSV files to the FastAPI backend and displays the returned statistical results. All statistical calculations are performed by the backend.

## Features

- CSV file upload
- Backend health monitoring
- Descriptive statistics
- Happiness score histograms
- Top and bottom country rankings
- Country-level happiness trends
- Yearly boxplots
- Interactive year and country selection
- JSON result download
- Invalid input and connection error handling

## Backend Repository

https://github.com/boda-0415/happiness-backend

## Data Source

Our World in Data — Self-reported life satisfaction

https://ourworldindata.org/grapher/happiness-cantril-ladder

## Local Installation

Requires Python 3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Local Execution

Start the FastAPI backend before running the frontend.

```bash
export BACKEND_URL=http://127.0.0.1:8000

python -m streamlit run app.py \
    --server.address 127.0.0.1 \
    --server.port 8501
```

Open http://127.0.0.1:8501 in a browser.

## Docker Build

```bash
docker build -t happiness-frontend:0.1.0 .
```

## Docker Compose

For the complete application, follow the instructions in the backend repository.

The frontend receives its backend address exclusively through the `BACKEND_URL` environment variable.

Within Docker Compose, this variable is set to:

```text
http://backend:8000
```

## Project Structure

```text
happiness-frontend/
├── app.py
├── api_client.py
├── dashboard.py
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## Statistical Interpretation

Happiness scores range from 0 to 10. Yearly means are calculated across available countries and regions with equal weights, rather than population weights.

The application provides descriptive exploratory analysis and does not establish causal relationships.

## Project Version

0.1.0