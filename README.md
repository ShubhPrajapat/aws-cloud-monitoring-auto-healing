# CloudWatchtower – AWS Cloud Monitoring & Auto-Healing Infrastructure

An end-to-end cloud monitoring and automated recovery project built using AWS, Python, Flask, Prometheus, Grafana and Docker.

CloudWatchtower provides infrastructure visibility through a web dashboard, cloud monitoring, alert notifications and automated EC2 recovery.

## Project Overview

CloudWatchtower demonstrates how cloud infrastructure can be monitored and maintained using AWS services and open-source monitoring tools.

The project combines AWS CloudWatch monitoring with Prometheus and Grafana to provide infrastructure metrics, while AWS Lambda enables automated recovery actions.

## Architecture


## 🏗️ AWS Architecture

```mermaid
flowchart TB
    USER([User / Browser])

    subgraph AWS["AWS Cloud — ap-south-1"]
        subgraph EC2["Amazon EC2 — Ubuntu"]
            NGINX["Nginx Reverse Proxy"]
            GUNICORN["Gunicorn"]
            FLASK["Flask Application<br/>CloudWatchtower Dashboard"]

            NGINX --> GUNICORN
            GUNICORN --> FLASK

            subgraph MON["Docker Monitoring Stack"]
                NODE["Node Exporter"]
                PROM["Prometheus"]
                GRAF["Grafana Dashboards"]

                NODE -->|"Host metrics"| PROM
                PROM -->|"Metrics queries"| GRAF
            end

            CWAGENT["Amazon CloudWatch Agent"]
        end

        CW["Amazon CloudWatch<br/>Metrics & Alarms"]
        SNS["Amazon SNS"]
        EMAIL["Email Notifications"]
        LAMBDA["AWS Lambda<br/>Auto-Healing Function"]
    end

    USER -->|"HTTP"| NGINX

    CWAGENT -->|"EC2 system metrics"| CW
    CW -->|"Alarm notification"| SNS
    SNS --> EMAIL
    SNS -->|"Alarm event"| LAMBDA
    LAMBDA -->|"Recovery action"| EC2

    style AWS fill:#fff3e0,stroke:#e68a00,stroke-width:2px
    style EC2 fill:#e8f1ff,stroke:#3973ac,stroke-width:2px
    style MON fill:#e8f7ed,stroke:#269653,stroke-width:1px
</mermaid>
```
```

## Key Features

- Real-time infrastructure monitoring dashboard.
- CPU, memory and disk utilization monitoring.
- Hostname, operating system and uptime information.
- AWS CloudWatch metrics integration.
- CloudWatch alarms for infrastructure monitoring.
- SNS email notifications.
- AWS Lambda-based EC2 recovery automation.
- Prometheus metrics collection.
- Grafana monitoring dashboards.
- Node Exporter for system-level metrics.
- Docker Compose-based monitoring stack.
- Nginx and Gunicorn application deployment.
- Flask health and metrics APIs.

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud Platform | AWS |
| Compute | Amazon EC2 |
| Monitoring | CloudWatch, Prometheus |
| Visualization | Grafana |
| Automation | AWS Lambda, Python |
| Notifications | Amazon SNS |
| Backend | Python, Flask |
| System Monitoring | Node Exporter, psutil |
| Containers | Docker, Docker Compose |
| Web Server | Nginx, Gunicorn |
| Operating System | Ubuntu Linux |
| Version Control | Git, GitHub |

## Project Structure

```text
aws-cloud-monitoring-auto-healing/
│
├── app.py
├── requirements.txt
├── Procfile
├── README.md
├── .env.example
├── .gitignore
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── dashboard.js
│
├── templates/
│   └── dashboard.html
│
└── observability/
    ├── monitoring/
    │   ├── prometheus.yml
    │   ├── docker-compose.yml
    │   └── cloudwatch-agent-config.json
    │
    ├── lambda/
    │   └── auto_heal.py
    │
    ├── scripts/
    │   ├── install_node_exporter.sh
    │   └── test_auto_heal.sh
    │
    └── docs/
        ├── runbook.md
        └── lambda-iam-policy.json
```

## Monitoring and Automation Workflow

### 1. Infrastructure Monitoring

Amazon EC2 hosts the Flask application and monitoring components.

The CloudWatch Agent collects system-level metrics, while Node Exporter exposes host metrics for Prometheus.

### 2. Metrics Visualization

Prometheus collects metrics and Grafana provides dashboards for infrastructure monitoring and analysis.

### 3. Alert Notifications

CloudWatch alarms monitor configured infrastructure metrics and trigger SNS notifications when alarm conditions are met.

### 4. Automated Recovery

AWS Lambda performs configured EC2 recovery actions when triggered by the monitoring workflow.

This reduces the need for manual intervention during supported failure scenarios.

## Flask Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Infrastructure dashboard |
| `/health` | Application health check |
| `/api/metrics` | Current system metrics |
| `/api/history` | Historical metric snapshots |

## Run Locally

### Prerequisites

- Python 3.10+
- Git
- pip

### Installation

Clone the repository:

```bash
git clone https://github.com/ShubhPrajapat/aws-cloud-monitoring-auto-healing.git
cd aws-cloud-monitoring-auto-healing
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables:

```bash
cp .env.example .env
```

Start the application:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Monitoring Stack

The monitoring configuration is available under:

```text
observability/monitoring/
```

Start the Docker Compose monitoring stack from that directory:

```bash
cd observability/monitoring
docker compose up -d
```

Check running containers:

```bash
docker ps
```

Prometheus and Grafana are configured through the monitoring stack. Access them using the configured server endpoints and network permissions.

## Security Considerations

- AWS IAM roles are used for EC2 permissions.
- AWS credentials and private keys must never be committed.
- Environment files are excluded through `.gitignore`.
- Flask debug mode should remain disabled in production.
- Restrict access to monitoring dashboards and operational endpoints.
- Use appropriate security group rules.
- Monitor AWS resource usage and billing.

## Learning Outcomes

Through this project, I gained practical experience with:

- AWS EC2 deployment and administration.
- CloudWatch metrics and alarms.
- IAM roles and permissions.
- Python-based automation using AWS Lambda.
- SNS alerting workflows.
- Docker and Docker Compose.
- Prometheus metrics collection.
- Grafana dashboard configuration.
- Linux system administration.
- Nginx and Gunicorn deployment.
- Git and GitHub version control.

## 📸 Project Screenshots

### CloudWatch Monitoring
![CloudWatch Monitoring](screenshots/cloudwatch.png)

### CloudWatchtower Dashboard
![Application Dashboard](screenshots/dashboard.png)

### Grafana Monitoring
![Grafana Overview](screenshots/grafana-overview.png)

![Grafana Metrics](screenshots/grafana-metrics.png)

### Prometheus Monitoring
![Prometheus Dashboard](screenshots/prometheus.png)

## Author

**Shubham Prajapat**

GitHub: https://github.com/ShubhPrajapat

---

**Project:** CloudWatchtower – AWS Cloud Monitoring & Auto-Healing Infrastructure

**Purpose:** Hands-on cloud computing, monitoring, automation and DevOps portfolio project.
