# AI Cloud Infrastructure Monitor

An AI-powered infrastructure monitoring and incident
analysis platform built with Python, FastAPI, Docker,
Prometheus, Grafana, PostgreSQL, and Gemini AI.

## Features

- Real-time CPU, memory, disk, and network monitoring
- Docker container monitoring
- Interactive web dashboard
- Prometheus metrics collection
- Grafana visualization
- Threshold-based anomaly detection
- Automated alert collection
- PostgreSQL incident history
- AI-powered troubleshooting recommendations
- Cached AI incident analysis
- Automated testing with Pytest
- Continuous Integration with GitHub Actions
- Terraform configuration and state management practice

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend development |
| FastAPI | REST API |
| Docker | Container management |
| Prometheus | Metrics and alert rules |
| Grafana | Infrastructure visualization |
| PostgreSQL | Incident storage |
| Gemini AI | Incident analysis |
| JavaScript | Interactive dashboard |
| Pytest | Automated testing |
| GitHub Actions | Continuous Integration |
| Terraform | Infrastructure as Code practice |

## Architecture

```mermaid
flowchart TD
    A[Windows Host] --> C[FastAPI]
    B[Docker Containers] --> C
    C --> D[Prometheus]
    D --> E[Grafana]
    D --> F[Alert Worker]
    F --> G[(PostgreSQL)]
    G <--> C
    C <--> H[Gemini AI]
    C <--> I[Web Dashboard]
```

## Getting Started

### Prerequisites

- Python 3.13
- Docker Desktop
- Git
- Gemini API key

### Installation

Clone the repository:

```powershell
git clone https://github.com/James-boot-debug/ai-cloud-monitor.git
cd ai-cloud-monitor
```

Create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Configure environment variables:

```powershell
$env:GEMINI_API_KEY = Read-Host "Enter Gemini API key" -MaskInput
$env:MONITOR_DB_PASSWORD = Read-Host "Enter database password" -MaskInput
```

Start infrastructure:

```powershell
docker compose up -d
```

Start the FastAPI application:

```powershell
python -m uvicorn app.main:app --port 8002
```

In a separate PowerShell terminal, activate the virtual
environment, configure the same MONITOR_DB_PASSWORD,
and start the alert worker:

```powershell
python -m app.alert_worker
```

The container anomaly detector expects the three
AI Document Assistant containers to be running.
Adjust the monitored container names if necessary.

## Application URLs

| Service | URL |
|---------|-----|
| Monitoring Dashboard | http://localhost:8002/dashboard |
| FastAPI Swagger UI | http://localhost:8002/docs |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

## Automated Testing

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

GitHub Actions automatically runs the test suite
on pushes and pull requests targeting main.

## Terraform

The terraform directory contains a Docker provisioning
example and built-in Terraform resource exercises.

The exercises demonstrate planning, state management,
variables, outputs, updates, and resource destruction.

Docker provider execution was blocked by a local
Windows Application Control policy.

## Current Limitations

- Designed for local Windows development
- Infrastructure monitoring uses fixed thresholds
- Alert collection uses periodic polling
- AI recommendations require human verification
- External AWS deployment has not been implemented
- No production authentication or authorization

## Future Improvements

- AWS deployment
- Kubernetes integration
- Alert notifications
- Statistical anomaly detection
- Authentication and authorization
- Advanced infrastructure monitoring

## Application Screenshots

### Infrastructure Monitoring Dashboard

![Dashboard](docs/dashboard.png)

### Grafana Visualization

![Grafana](docs/grafana.png)

### AI Incident Analysis

![AI Analysis](docs/ai-analysis.png)

### Prometheus Alert Monitoring

![Prometheus](docs/prometheus.png)

### GitHub Actions CI

![CI Pipeline](docs/ci-pipeline.png)

## Author

James

GitHub: https://github.com/James-boot-debug