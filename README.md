# ☁️ CloudWatchtower – AWS Cloud Monitoring & Auto-Healing Infrastructure

![AWS](https://img.shields.io/badge/Cloud-AWS-orange?logo=amazonaws)
![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Framework-Flask-black?logo=flask)
![Docker](https://img.shields.io/badge/Container-Docker-blue?logo=docker)
![Prometheus](https://img.shields.io/badge/Monitoring-Prometheus-orange?logo=prometheus)
![Grafana](https://img.shields.io/badge/Visualization-Grafana-orange?logo=grafana)
![Linux](https://img.shields.io/badge/OS-Ubuntu-E95420?logo=ubuntu)

**CloudWatchtower** is an AWS-based infrastructure monitoring and auto-healing project designed to monitor EC2 resources, visualize system metrics, generate alerts, and automate recovery actions.

The project combines AWS monitoring services with open-source observability tools to demonstrate practical Cloud Engineering and DevOps concepts.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Architecture](#-aws-architecture)
- [Architecture Workflow](#-architecture-workflow)
- [Key Features](#-key-features)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Dashboard and Monitoring Screenshots](#-dashboard-and-monitoring-screenshots)
- [Application Endpoints](#-application-endpoints)
- [Deployment Overview](#-deployment-overview)
- [Security and Cost Management](#-security-and-cost-management)
- [Skills Demonstrated](#-skills-demonstrated)
- [Future Improvements](#-future-improvements)

---

## 🚀 Project Overview

CloudWatchtower provides a centralized view of infrastructure health and monitoring information.

The project runs a Flask-based dashboard on an Ubuntu EC2 instance and combines multiple monitoring technologies.

It uses:

- Amazon CloudWatch for AWS infrastructure metrics and alarms.
- CloudWatch Agent for collecting system-level metrics.
- Amazon SNS for alert notifications.
- AWS Lambda for automated EC2 recovery actions.
- Prometheus and Node Exporter for host-level monitoring.
- Grafana for metrics visualization.
- Docker Compose for running the monitoring stack.
- Nginx and Gunicorn for serving the Flask application.

**Project Goal:** Build a practical monitoring solution that helps identify infrastructure issues, visualize resource utilization, send alerts, and automate configured recovery operations.

---

## 🏗️ AWS Architecture

```mermaid
flowchart TB
    USER["User / Browser"]

    subgraph AWS["AWS Cloud - ap-south-1"]
        subgraph EC2["Amazon EC2 - Ubuntu Server"]
            NGINX["Nginx Reverse Proxy"]
            GUNICORN["Gunicorn"]
            FLASK["Flask Application"]
            AGENT["CloudWatch Agent"]

            subgraph DOCKER["Docker Monitoring Stack"]
                NODE["Node Exporter"]
                PROM["Prometheus"]
                GRAF["Grafana"]

                NODE --> PROM
                PROM --> GRAF
            end

            NGINX --> GUNICORN
            GUNICORN --> FLASK
        end

        CW["Amazon CloudWatch"]
        ALARM["CloudWatch Alarms"]
        SNS["Amazon SNS"]
        EMAIL["Email Notifications"]
        LAMBDA["AWS Lambda"]
    end

    USER -->|"HTTP Request"| NGINX

    AGENT -->|"System Metrics"| CW
    CW --> ALARM
    ALARM --> SNS
    SNS --> EMAIL
    SNS -->|"Configured Subscription"| LAMBDA
    LAMBDA -->|"EC2 Recovery Action"| EC2

    style AWS fill:#fff3e0,stroke:#e68a00,stroke-width:2px
    style EC2 fill:#e8f1ff,stroke:#3973ac,stroke-width:2px
    style DOCKER fill:#e8f7ed,stroke:#269653,stroke-width:2px
```

---

## 🔄 Architecture Workflow

### 1. Application Layer
- Users access the CloudWatchtower dashboard through a web browser.
- Nginx acts as the reverse proxy.
- Gunicorn runs the Flask application.

### 2. AWS Infrastructure Monitoring
- The CloudWatch Agent collects system-level metrics from EC2.
- Metrics are published to Amazon CloudWatch.
- CloudWatch alarms monitor configured thresholds.

### 3. Alerting System
- CloudWatch alarm notifications are sent to an SNS topic.
- SNS delivers email notifications to subscribed recipients.
- An SNS-to-Lambda subscription can trigger the automated recovery function.

### 4. Auto-Healing
- AWS Lambda executes the configured recovery logic.
- The function uses AWS permissions to perform the required EC2 recovery action.
- IAM permissions control which AWS operations the function can perform.

### 5. Prometheus Monitoring
- Node Exporter exposes host-level metrics.
- Prometheus scrapes the metrics from configured targets.
- Grafana uses Prometheus as a data source.

### 6. Visualization
- Grafana dashboards display infrastructure metrics.
- The Flask dashboard provides an application-level view of system health and resource utilization.

---

## ✨ Key Features

### Infrastructure Monitoring
- EC2 infrastructure monitoring.
- CPU utilization monitoring.
- Memory utilization monitoring.
- Disk utilization monitoring.
- Host-level metrics collection.
- CloudWatch Agent integration.

### Alerting and Automation
- CloudWatch metric alarms.
- SNS email notifications.
- Lambda-based EC2 recovery logic.
- IAM-based access control.
- Auto-healing test script.

### Observability
- Prometheus metrics collection.
- Node Exporter integration.
- Grafana dashboards.
- Docker Compose monitoring stack.

### Web Dashboard
- Flask-based infrastructure dashboard.
- CPU, memory and disk usage information.
- Host and operating system information.
- System uptime information.
- SQLite-based metric snapshot storage.
- Health-check endpoint.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Cloud Platform | AWS |
| Compute | Amazon EC2 |
| Operating System | Ubuntu Linux |
| Monitoring | Amazon CloudWatch |
| Metrics Collection | CloudWatch Agent, Node Exporter |
| Alerting | Amazon SNS |
| Automation | AWS Lambda |
| Access Management | AWS IAM |
| Application | Python, Flask |
| Application Server | Gunicorn |
| Web Server | Nginx |
| Database | SQLite |
| Containerization | Docker, Docker Compose |
| Metrics Monitoring | Prometheus |
| Visualization | Grafana |
| Scripting | Python, Shell |
| Version Control | Git, GitHub |

---

## 📁 Project Structure

```text
aws-cloud-monitoring-auto-healing/
│
├── app.py
├── requirements.txt
├── README.md
├── Procfile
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
│   ├── dashboard.html
│   └── dashboard.html.backup
│
├── screenshots/
│   ├── dashboard.png
│   ├── cloudwatch.png
│   ├── grafana-overview.png
│   ├── grafana-metrics.png
│   └── prometheus.png
│
├── instance/
│   └── cloudwatchtower.db
│
└── observability/
    ├── monitoring/
    │   ├── docker-compose.yml
    │   ├── prometheus.yml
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

---

## 📸 Dashboard and Monitoring Screenshots

### CloudWatchtower Application Dashboard

![CloudWatchtower Dashboard](screenshots/dashboard.png)

### Amazon CloudWatch

![CloudWatch Monitoring](screenshots/cloudwatch.png)

### Grafana Overview

![Grafana Overview](screenshots/grafana-overview.png)

### Grafana Metrics

![Grafana Metrics](screenshots/grafana-metrics.png)

### Prometheus Monitoring

![Prometheus Monitoring](screenshots/prometheus.png)

---

## 🔌 Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | CloudWatchtower application dashboard |
| `/health` | Application health check |

The health endpoint returns application status information for basic service verification.

---

## ⚙️ Deployment Overview

The project was deployed on an Ubuntu-based Amazon EC2 instance in the AWS Mumbai region (`ap-south-1`).

### Infrastructure Setup

1. Launch an Ubuntu EC2 instance.
2. Configure the required security group access.
3. Connect to the instance using SSH.
4. Install Python and application dependencies.
5. Configure the Flask application.
6. Configure Gunicorn and Nginx.
7. Install and configure the Amazon CloudWatch Agent.
8. Deploy Prometheus and Grafana using Docker Compose.
9. Configure Node Exporter as a metrics source.
10. Configure CloudWatch alarms, SNS notifications, Lambda and the required IAM permissions.

### Monitoring Stack

The monitoring configuration is maintained in:

`observability/monitoring/`

### Lambda Function

The auto-healing function is maintained in:

`observability/lambda/auto_heal.py`

The associated IAM policy and test script are maintained in the `observability/docs/` and `observability/scripts/` directories.

Refer to the project configuration files and runbook for deployment-specific commands and settings.

---

## 🔐 Security and Cost Management

- IAM roles are used to provide AWS service permissions.
- Security group rules should expose only the ports required by the application.
- Monitoring services should not be unnecessarily exposed to the public internet.
- SSH access should be restricted to trusted sources.
- Sensitive credentials and private keys must never be committed to GitHub.
- Environment variables are used for application configuration.
- Temporary EC2 resources can be stopped or terminated when they are no longer required.

**Note:** AWS services may incur charges depending on resource usage, storage, monitoring configuration and data transfer. Review the AWS billing dashboard when deploying this project.

---

## 💡 Skills Demonstrated

This project demonstrates practical experience with:

- AWS EC2 infrastructure management.
- CloudWatch metrics and alarms.
- CloudWatch Agent configuration.
- SNS notifications.
- AWS Lambda automation.
- IAM roles and permissions.
- Linux administration.
- Python and Flask application development.
- Nginx reverse proxy configuration.
- Gunicorn application serving.
- Docker and Docker Compose.
- Prometheus metrics collection.
- Grafana dashboards.
- Shell scripting.
- Git and GitHub version control.
- Infrastructure troubleshooting.

---

## 🚧 Future Improvements

- Infrastructure provisioning using Terraform.
- CI/CD pipeline integration.
- Expanded CloudWatch alarm coverage.
- Additional Prometheus dashboards.
- Automated deployment workflow.
- More comprehensive application health checks.
- Centralized logging and monitoring improvements.

---

## 👨‍💻 Author

**Shubham Prajapat**

B.Tech – Computer Science and Engineering

Interested in Cloud Computing, AWS, DevOps, Linux Administration and Infrastructure Automation.

**GitHub:** [ShubhPrajapat](https://github.com/ShubhPrajapat)

---

⭐ If you find this project useful, feel free to explore the repository and its implementation.
