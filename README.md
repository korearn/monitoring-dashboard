# Monitoring Dashboard - Kubernetes & Prometheus

A production-ready monitoring solution with Python, Docker, Kubernetes, and Prometheus metrics.

## 🚀 Features

- **Python Flask API** with custom Prometheus metrics
- **Docker containerized** with health checks
- **Kubernetes deployment** with 2 replicas
- **Prometheus metrics** exposure and scraping
- **Health checks** and readiness probes
- **Resource management** with limits and requests

## 📊 Architecture
[Python App] → [Docker] → [Kubernetes] → [Prometheus Metrics]
↓
[Health Checks] → [Auto-scaling]


## 🛠️ Tech Stack

- **Backend:** Python, Flask, Prometheus Client
- **Container:** Docker
- **Orchestration:** Kubernetes, Deployments, Services
- **Monitoring:** Prometheus Metrics, ServiceMonitor
- **Infrastructure:** YAML manifests, Health Checks

## 🚀 Quick Start

### Local Development
```bash
cd app
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py