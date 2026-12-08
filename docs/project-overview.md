# DustLab — Project Overview

## Background and motivation

Airborne particles are often invisible, making it difficult to see how
activities such as cleaning, cooking, or ventilation affect a room. DustLab
is an indoor air-quality prototype that helps people observe changes in
airborne PM2.5 concentrations.

The system does not identify allergens, diagnose medical conditions, or
determine whether air is safe for a particular person.

## Problem and target users

People who are sensitive to household dust, as well as other people interested
in indoor air quality, may want to see when particle levels rise and receive
an alert when they remain elevated. DustLab provides a remote view of recent
PM2.5 measurements and a configurable warning threshold.

The system supports awareness; it does not provide individual medical advice.

## Project aim

To develop an IoT prototype that measures PM2.5, sends readings from a
Raspberry Pi to a cloud application, and alerts the user to sustained readings
above a configurable threshold.

## Two-mode concept and current scope

The original DustLab concept had two complementary modes:

1. **Monitoring Mode:** measure particle levels and warn when the configured
   threshold is exceeded for a sustained period. This is the mode implemented
   for the current prototype.
2. **Experiment Mode:** investigate how readings change following user
   activities or interventions, such as cleaning, opening a window, or using
   an air purifier. This research-oriented mode is a future enhancement.

In the original Experiment Mode concept, users would record their actions and
compare readings before and after them. The current application does not
provide action logging, experiments, historical graphs, or automatic
comparisons. Users can inspect the recent readings in History, but the system
does not link those readings to an action.

Experiment Mode was deferred after feedback that the original scope was too
large. The earlier [system overview illustration](images/system-overview.png)
is a concept image and may show features outside the current implementation.

## Current prototype

- A PMS7003 sensor connected to a Raspberry Pi 5 supplies PM2.5 readings.
- The Pi publishes readings and its alert status through MQTT to AWS.
- A subscriber stores measurements and the latest device alert status in
  SQLite. FastAPI serves the dashboard and recent measurement history.
- A signed-in user can change the PM2.5 alert threshold in Settings. The
  updated threshold is sent to the Pi through MQTT.
- After readings remain above the threshold for 30 seconds, the device
  activates a single-colour LED and passive buzzer. The dashboard shows the
  device's alert status.
- The site uses a custom HTTPS domain on AWS; the active root EBS volume is
  encrypted at rest. See [system architecture](system-architecture.md) for
  communication, security, and limitations.

DustLab does not currently collect temperature, humidity, CO₂, PM1.0, or PM10
readings. An SCD41 was considered in the earlier concept but is not used by
the DustLab program.

## Objectives and evaluation

The current prototype is intended to:

1. Read PM2.5 from the PMS7003 and transmit readings to AWS using MQTT.
2. Store measurements in SQLite and present the latest value and recent
   readings to a signed-in user.
3. Allow the user to set an alert threshold and send it to the device.
4. Signal sustained threshold exceedance using the LED, buzzer, and dashboard.
5. Demonstrate authenticated access, HTTPS, secure MQTT communication, and
   encryption of the active AWS storage volume.
6. Document the architecture, hardware, testing, and known limitations.

Evaluation should include the complete sensor-to-dashboard flow, threshold
changes, alert activation and reset, and access to protected pages and data.
Measurements stored by the server receive a server-side timestamp. Any
simulated readings used in testing should be clearly identified.

## Future research mode

Experiment Mode could let a user mark activities or interventions and compare
measurements across baseline, activity, and recovery periods. Possible future
features include action logging, historical graphs, experiment summaries,
and comparisons between interventions. These are ideas for further development,
not features of the submitted prototype.

## Limitations and responsible use

- PMS7003 measures airborne particles; it cannot identify dust-mite allergens,
  pollen, mould spores, or other specific triggers.
- Changes in readings do not prove that an activity caused them. Outdoor air,
  humidity, ventilation, sensor placement, and other particle sources can
  affect results; humidity itself is not measured by the current application.
- Opening a window may introduce particles from outdoors.
- Demonstrations should use normal household activities; users should not
  deliberately create smoke or dust to test the system.

See [operating modes](operating-modes.md) for the distinction between the
implemented monitoring workflow and the future experiment concept.
