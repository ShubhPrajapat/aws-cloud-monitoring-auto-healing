
import os
import platform
import socket
import time
import json
import urllib.request

import psutil
import boto3

from datetime import datetime, timezone, timedelta
from flask import Flask, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()
START_TIME = time.time()


class MetricSnapshot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    recorded_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )
    cpu_percent = db.Column(db.Float, nullable=False)
    memory_percent = db.Column(db.Float, nullable=False)
    disk_percent = db.Column(db.Float, nullable=False)


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY", "dev-only-change-me"
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
        "DATABASE_URL", "sqlite:///cloudwatchtower.db"
    )

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.get("/")
    def dashboard():
        return render_template(
            "dashboard.html",
            hostname=socket.gethostname()
        )

    @app.get("/health")
    def health():
        return jsonify({
            "status": "ok",
            "application": "CloudWatchtower",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }), 200

    # ---------------------------------------
    # LIVE SERVER METRICS
    # ---------------------------------------

    @app.get("/api/metrics")
    def metrics():

        memory = psutil.virtual_memory()
        disk = psutil.disk_usage("/")
        cpu = psutil.cpu_percent(interval=0.2)

        uptime_seconds = int(time.time() - psutil.boot_time())

        snapshot = MetricSnapshot(
            cpu_percent=cpu,
            memory_percent=memory.percent,
            disk_percent=disk.percent
        )

        db.session.add(snapshot)
        db.session.commit()

        return jsonify({
            "hostname": socket.gethostname(),
            "platform": platform.platform(),

            "cpu_percent": cpu,

            "memory_percent": memory.percent,
            "memory_used_gb": round(
                memory.used / (1024 ** 3), 2
            ),
            "memory_total_gb": round(
                memory.total / (1024 ** 3), 2
            ),

            "disk_percent": disk.percent,
            "disk_used_gb": round(
                disk.used / (1024 ** 3), 2
            ),
            "disk_total_gb": round(
                disk.total / (1024 ** 3), 2
            ),

            "uptime_seconds": uptime_seconds,

            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        })

    # ---------------------------------------
    # PROMETHEUS, GRAFANA AND CLOUDWATCH
    # ---------------------------------------

    @app.get("/api/services")
    def services():

        result = {
            "prometheus": {
                "status": "DOWN",
                "healthy_targets": 0,
                "total_targets": 0
            },

            "grafana": {
                "status": "DOWN"
            },

            "cloudwatch": {
                "status": "UNKNOWN",
                "cpu_latest": None
            }
        }

        # PROMETHEUS CHECK

        try:
            prometheus_url = os.environ.get(
                "PROMETHEUS_URL",
                "http://127.0.0.1:9090"
            )

            url = prometheus_url + "/api/v1/targets"

            with urllib.request.urlopen(
                url, timeout=3
            ) as response:

                data = json.loads(response.read())

            targets = data.get(
                "data", {}
            ).get("activeTargets", [])

            healthy = [
                target for target in targets
                if target.get("health") == "up"
            ]

            result["prometheus"] = {
                "status": "UP" if healthy else "DOWN",
                "healthy_targets": len(healthy),
                "total_targets": len(targets)
            }

        except Exception as error:
            app.logger.warning(
                "Prometheus check failed: %s", error
            )

        # GRAFANA CHECK

        try:
            grafana_url = os.environ.get(
                "GRAFANA_URL",
                "http://127.0.0.1:3000"
            )

            url = grafana_url + "/api/health"

            with urllib.request.urlopen(
                url, timeout=3
            ) as response:

                data = json.loads(response.read())

            result["grafana"] = {
                "status": (
                    "UP"
                    if data.get("database") == "ok"
                    else "DOWN"
                )
            }

        except Exception as error:
            app.logger.warning(
                "Grafana check failed: %s", error
            )

        # AWS CLOUDWATCH CHECK

        try:
            instance_id = os.environ.get("INSTANCE_ID")

            if not instance_id:
                result["cloudwatch"]["status"] = "NOT_CONFIGURED"

            else:
                region = os.environ.get(
                    "AWS_REGION", "ap-south-1"
                )

                cloudwatch = boto3.client(
                    "cloudwatch",
                    region_name=region
                )

                end_time = datetime.now(timezone.utc)
                start_time = end_time - timedelta(minutes=30)

                response = cloudwatch.get_metric_data(
                    MetricDataQueries=[
                        {
                            "Id": "cpu",
                            "MetricStat": {
                                "Metric": {
                                    "Namespace": "AWS/EC2",
                                    "MetricName": "CPUUtilization",
                                    "Dimensions": [
                                        {
                                            "Name": "InstanceId",
                                            "Value": instance_id
                                        }
                                    ]
                                },
                                "Period": 300,
                                "Stat": "Average"
                            },
                            "ReturnData": True
                        }
                    ],
                    StartTime=start_time,
                    EndTime=end_time
                )

                values = response.get(
                    "MetricDataResults", [{}]
                )[0].get("Values", [])

                result["cloudwatch"] = {
                    "status": "UP" if values else "NO_DATA",
                    "cpu_latest": values[-1] if values else None
                }

        except Exception as error:
            app.logger.warning(
                "CloudWatch check failed: %s", error
            )

            result["cloudwatch"]["status"] = "ERROR"

        return jsonify(result)

    # ---------------------------------------
    # METRIC HISTORY
    # ---------------------------------------

    @app.get("/api/history")
    def history():

        rows = MetricSnapshot.query.order_by(
            MetricSnapshot.id.desc()
        ).limit(20).all()

        return jsonify([
            {
                "timestamp": row.recorded_at.isoformat(),
                "cpu_percent": row.cpu_percent,
                "memory_percent": row.memory_percent,
                "disk_percent": row.disk_percent
            }
            for row in reversed(rows)
        ])

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8080,
        debug=False
    )
