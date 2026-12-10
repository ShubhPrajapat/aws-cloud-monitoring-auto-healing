
function setMetric(id, barId, value) {

    const safe = Math.max(
        0,
        Math.min(100, Number(value) || 0)
    );

    document.getElementById(id).textContent =
        safe.toFixed(1);

    document.getElementById(barId).style.width =
        safe + "%";
}


function formatUptime(seconds) {

    const days = Math.floor(seconds / 86400);

    const hours = Math.floor(
        (seconds % 86400) / 3600
    );

    const minutes = Math.floor(
        (seconds % 3600) / 60
    );

    return `${days}d ${hours}h ${minutes}m`;
}


function updateService(
    id,
    dotId,
    detailId,
    status,
    detail
) {

    const element = document.getElementById(id);
    const dot = document.getElementById(dotId);
    const detailElement = document.getElementById(detailId);

    if (!element || !dot) return;

    element.textContent = status;

    const isUp = status === "UP";

    element.className = isUp
        ? "healthy"
        : "planned";

    dot.className = isUp
        ? "operation-dot"
        : "operation-dot muted";

    if (detailElement) {
        detailElement.textContent = detail;
    }
}


// ---------------------------------------
// LIVE SERVER METRICS
// ---------------------------------------

async function refreshDashboard() {

    try {

        const [metricsResponse, healthResponse] =
            await Promise.all([

                fetch("/api/metrics", {
                    cache: "no-store"
                }),

                fetch("/health", {
                    cache: "no-store"
                })

            ]);

        if (
            !metricsResponse.ok ||
            !healthResponse.ok
        ) {
            throw new Error("API request failed");
        }

        const data = await metricsResponse.json();

        setMetric(
            "cpu",
            "cpu-bar",
            data.cpu_percent
        );

        setMetric(
            "memory",
            "memory-bar",
            data.memory_percent
        );

        setMetric(
            "disk",
            "disk-bar",
            data.disk_percent
        );

        document.getElementById(
            "memory-detail"
        ).textContent =
            `${data.memory_used_gb} GB / ${data.memory_total_gb} GB used`;

        document.getElementById(
            "disk-detail"
        ).textContent =
            `${data.disk_used_gb} GB / ${data.disk_total_gb} GB used`;

        document.getElementById(
            "hostname"
        ).textContent = data.hostname;

        document.getElementById(
            "platform"
        ).textContent = data.platform;

        document.getElementById(
            "uptime"
        ).textContent =
            formatUptime(data.uptime_seconds);

        document.getElementById(
            "last-updated"
        ).textContent =
            new Date(data.timestamp).toLocaleTimeString();

        document.getElementById(
            "overall-status"
        ).textContent = "Server operational";

        document.getElementById(
            "app-health"
        ).textContent = "Healthy";

        document.getElementById(
            "collector-status"
        ).textContent = "Running";

    } catch (error) {

        console.error(
            "Dashboard metrics error:",
            error
        );

        document.getElementById(
            "overall-status"
        ).textContent = "Connection issue";

        document.getElementById(
            "app-health"
        ).textContent = "Unavailable";

        document.getElementById(
            "collector-status"
        ).textContent = "Unavailable";

    }

}


// ---------------------------------------
// MONITORING SERVICE STATUS
// ---------------------------------------

async function refreshServices() {

    try {

        const response = await fetch(
            "/api/services",
            {
                cache: "no-store"
            }
        );

        if (!response.ok) {
            throw new Error("Service API unavailable");
        }

        const data = await response.json();

        // PROMETHEUS

        const prometheus = data.prometheus;

        updateService(
            "prometheus-status",
            "prometheus-dot",
            "prometheus-detail",
            prometheus.status,
            `${prometheus.healthy_targets} / ${prometheus.total_targets} targets healthy`
        );


        // GRAFANA

        const grafana = data.grafana;

        updateService(
            "grafana-status",
            "grafana-dot",
            "grafana-detail",
            grafana.status,
            "Grafana health API"
        );


        // CLOUDWATCH

        const cloudwatch = data.cloudwatch;

        let cloudwatchDetail =
            "CloudWatch metric availability";

        if (
            cloudwatch.cpu_latest !== null &&
            cloudwatch.cpu_latest !== undefined
        ) {

            cloudwatchDetail =
                `Latest EC2 CPU: ${Number(
                    cloudwatch.cpu_latest
                ).toFixed(2)}%`;

        }

        updateService(
            "cloudwatch-status",
            "cloudwatch-dot",
            "cloudwatch-detail",
            cloudwatch.status,
            cloudwatchDetail
        );

    } catch (error) {

        console.error(
            "Monitoring service error:",
            error
        );

    }

}


// ---------------------------------------
// AUTOMATIC REFRESH
// ---------------------------------------

refreshDashboard();
refreshServices();

setInterval(refreshDashboard, 10000);

setInterval(refreshServices, 10000);

