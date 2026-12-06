const alertStatus = document.getElementById("alert-status");
const reading = document.getElementById("latest-reading");
const noReadings = document.getElementById("no-readings");

function displayAlert(message, style) {
    alertStatus.className = `alert alert-${style}`;
    alertStatus.textContent = message;
}

function displayMeasurement(measurement) {
    reading.classList.toggle("d-none", !measurement);
    noReadings.hidden = Boolean(measurement);
    if (!measurement) return;

    const levels = [
        [5, "Good", "#2fa878"],
        [15, "Fair", "#9aad24"],
        [50, "Moderate", "#e6a825"],
        [90, "Poor", "#e76f51"],
        [140, "Very poor", "#a653c1"],
        [Infinity, "Extremely poor", "#99384b"],
    ];
    const [, label, color] = levels.find(([limit]) => measurement.pm25 <= limit);
    document.getElementById("pm25-value").textContent = measurement.pm25;
    document.getElementById("pm25-level").textContent = label;
    document.getElementById("pm25-dot").style.setProperty("--color", color);
    const time = document.getElementById("measured-at");
    time.dateTime = measurement.measured_at;
    time.textContent = measurement.measured_at.replace("T", " ").replace(/Z$|\+00:00$/, "");
}

async function refreshDashboard() {
    try {
        const response = await fetch("/api/dashboard", { cache: "no-store" });
        if (response.status === 401) {
            displayAlert("Session expired. Please sign in again.", "warning");
        } else if (!response.ok) {
            throw new Error("Dashboard update failed");
        } else {
            const data = await response.json();
            displayMeasurement(data.measurement);
            if (!data.alert) {
                displayAlert("Device alert status unavailable. Check the sensor connection.", "secondary");
            } else if (data.alert.active) {
                displayAlert(`PM2.5 alert: the device reports a sustained reading above ${data.alert.threshold} µg/m³.`, "danger");
            } else if (data.measurement?.source === "sensor" && data.measurement.pm25 > data.alert.threshold) {
                displayAlert("Threshold exceeded — waiting to confirm alert.", "warning");
            } else {
                displayAlert(`No active alert. Device threshold: ${data.alert.threshold} µg/m³.`, "success");
            }
        }
    } catch (error) {
        displayAlert("Dashboard update unavailable. Check your connection.", "warning");
    } finally {
        setTimeout(refreshDashboard, 5000);
    }
}

refreshDashboard();
