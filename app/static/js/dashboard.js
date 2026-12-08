const alertStatus = document.getElementById("alert-status");
const reading = document.getElementById("latest-reading");
const noReadings = document.getElementById("no-readings");
const measuredAt = document.getElementById("measured-at");
const measurementAge = document.getElementById("measurement-age");
let lastMeasurementTime = null;

function updateMeasurementAge() {
    if (!lastMeasurementTime) return;
    const seconds = Math.max(0, Math.floor((Date.now() - lastMeasurementTime.getTime()) / 1000));
    if (seconds < 60) {
        measurementAge.textContent = `Updated ${seconds} ${seconds === 1 ? "second" : "seconds"} ago`;
    } else {
        const minutes = Math.floor(seconds / 60);
        measurementAge.textContent = `Updated ${minutes} ${minutes === 1 ? "minute" : "minutes"} ago`;
    }
}

function displayAlert(message, style) {
    alertStatus.className = `alert alert-${style}`;
    alertStatus.textContent = message;
}

function displayMeasurement(measurement) {
    reading.classList.toggle("d-none", !measurement);
    noReadings.hidden = Boolean(measurement);
    if (!measurement) {
        lastMeasurementTime = null;
        measurementAge.textContent = "";
        return;
    }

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
    const timestamp = measurement.measured_at;
    const utcTimestamp = /(?:Z|[+-]\d\d:\d\d)$/i.test(timestamp) ? timestamp : `${timestamp}Z`;
    const parsedTime = new Date(utcTimestamp);
    lastMeasurementTime = Number.isNaN(parsedTime.getTime()) ? null : parsedTime;
    measuredAt.dateTime = utcTimestamp;
    measuredAt.textContent = lastMeasurementTime
        ? `${new Intl.DateTimeFormat("en-GB", { day: "2-digit", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit", hourCycle: "h23", timeZone: "UTC" }).format(parsedTime)} UTC`
        : "Unavailable";
    measurementAge.textContent = "";
    updateMeasurementAge();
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
setInterval(updateMeasurementAge, 1000);
