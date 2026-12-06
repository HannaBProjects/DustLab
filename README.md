# DustLab

DustLab is an indoor air-quality monitoring project. A Raspberry Pi reads
PM2.5 from a PMS7003 sensor and sends measurements to a cloud application.
The system is intended for educational monitoring, not medical diagnosis.

- **Website:** [dustlab.online](https://dustlab.online)
- **Repository:** [HannaBProjects/DustLab](https://github.com/HannaBProjects/DustLab)

## Current functionality

- A FastAPI dashboard shows the latest stored PM2.5 measurement, its time,
  and an air-quality level. History shows up to 100 recent readings.
- Users sign in to access the dashboard and measurement endpoints.
- A Raspberry Pi publishes sensor readings through an authenticated MQTT
  connection using TLS. Eclipse Mosquitto runs on AWS EC2.
- An MQTT subscriber validates measurements and stores them in SQLite.
- An authenticated user can save a PM2.5 alert threshold in Settings. The
  threshold is published through MQTT and has been observed on the Pi.
- Docker Compose runs FastAPI, Mosquitto, and the MQTT subscriber on AWS.
  Nginx serves the application over HTTPS, and the active AWS EBS root
  volume is encrypted at rest.

## Current limitations and next steps

- Reconnect the PMS7003 and recheck the complete sensor-to-dashboard flow
  after the recent deployment and disk migration.
- Complete and test the physical LED and buzzer response. The device code
  contains threshold and delay logic, but the hardware response is not yet
  verified. The configured delay is 120 seconds.
- The pre-migration snapshot and original AWS disk are unencrypted and are
  retained for recovery; their protection or removal still needs review.
- Historical graphs, manual action logging, and Experiment Mode are not
  implemented in the current Monitoring Mode prototype.
- The sensor measures airborne particles; it cannot identify particular
  allergens or provide medical advice.

## Technologies

**Hardware:** Raspberry Pi 5 and PMS7003 particulate sensor.

**Software:** Python, FastAPI, SQLite, Eclipse Mosquitto, MQTT, Docker Compose,
Nginx, HTML, CSS, Bootstrap, and AWS EC2.

## Documentation

| Document | Contents |
|---|---|
| [Local setup](RUNNING.md) | Running the web application locally |
| [System architecture](docs/system-architecture.md) | Architecture, data flow, and security |
| [Hardware](docs/hardware.md) | Components and proposed wiring |
| [Project overview](docs/project-overview.md) | Problem, aims, and proposed scope |
| [Operating modes](docs/operating-modes.md) | Monitoring Mode and future concepts |
| [Experiments and analysis](docs/experiments.md) | Original future experiment concept |

Some design documents describe proposed features and hardware, rather than
the implementation currently available. Experiment Mode is deferred.
