# Operating Modes and Use Cases

DustLab was originally designed with two complementary modes: a monitoring
mode to measure particles and signal sustained elevated levels, and a
research mode to investigate how measurements change following user actions.
Only Monitoring Mode is implemented in the current prototype. Experiment Mode
is retained below as a possible future development.

## 1. Monitoring Mode — current prototype

### Purpose

Monitoring Mode lets users view recent PM2.5 measurements and receive local
and dashboard alerts when readings stay above a configurable threshold.

### Functionality

- **Data collection:** A PMS7003 connected to a Raspberry Pi 5 supplies
  PM2.5 readings. The program sends readings approximately every five seconds
  while the device and connection are working.
- **Transmission and storage:** Readings and the device's alert status are
  published over MQTT. The cloud subscriber validates and stores them in
  SQLite. Collection does not require the dashboard to remain open.
- **Dashboard and history:** Signed-in users can view the latest measurement,
  its time, air-quality category, and device alert status. History shows up
  to 100 recent readings; it does not display a historical graph.
- **Configurable alert:** A signed-in user can change the PM2.5 threshold in
  Settings. The value is stored on the server and sent to the Pi via MQTT.
- **Local and dashboard warning:** If readings remain above the threshold for
  30 seconds, the Pi activates a single-colour LED and passive buzzer and
  reports an active alert. The dashboard can show a pending warning before
  the alert, the active alert, or an unavailable device status.

DustLab currently reads PM2.5 only; it does not collect temperature, humidity,
CO₂, PM1.0, or PM10 readings. The earlier concept included an SCD41, but it
is not used by the current DustLab program.

### Example use case: responding to an alert

1. The user signs in and checks the latest PM2.5 reading on the dashboard.
2. The reading rises above the threshold set in Settings. The dashboard can
   show that the alert is awaiting confirmation.
3. If the reading remains above the threshold for 30 seconds, the LED and
   buzzer activate and the dashboard displays the active alert.
4. If the reading falls to the threshold or below, the alert is cleared. The
   user can also change the threshold in Settings; the Pi applies the updated
   value and restarts the alert timing when that value changes.

The user may take a physical action such as opening a window. The application
does not control the window or record the action. It cannot determine whether
that action caused any subsequent change in particle levels.

## 2. Experiment Mode — future development

### Purpose

The original research concept was to let a user investigate how indoor
particle readings change after activities such as cooking or cleaning, or
interventions such as opening a window or turning on an air purifier.

Possible future functionality includes:

- Manually recording an activity or intervention and its time.
- Marking baseline, activity, and recovery periods.
- Showing measurements and action markers on historical graphs.
- Comparing recorded experiments and summarising observed changes.

For example, a future version could allow a user to mark when a window was
opened and inspect PM2.5 readings before and after that time. A separate
experiment could use an air purifier. Such comparisons would show observed
changes, not prove that the action caused them.

The original proposal also considered comparing recovery times under different
conditions. The following mockup illustrates that idea; its values are
illustrative, and the feature is **not implemented**.

![Original concept for a PM2.5 recovery comparison](images/PM2.5%20Recovery%20Comparison%20Dashboard.png)

Experiment setup, action logging, historical graphs, recovery calculations,
and automated comparisons are not part of the current application. See
[Experiments and Data Analysis](experiments.md) for the earlier concept.

## Limitations

The sensor measures airborne particles; it cannot identify particular
allergens or pollution sources. Ventilation, outdoor air, humidity, sensor
position, and other uncontrolled factors may affect readings. DustLab is an
educational monitoring prototype, not a medical device.
