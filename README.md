# DustLab

DustLab is an indoor air-quality monitoring project. A Raspberry Pi reads
PM2.5 from a PMS7003 sensor and sends measurements to a cloud application.
The system is intended for educational monitoring, not medical diagnosis.

- **Website:** [dustlab.online](https://dustlab.online)
- **Repository:** [HannaBProjects/DustLab](https://github.com/HannaBProjects/DustLab)

## Current functionality

- A FastAPI dashboard automatically refreshes the latest stored PM2.5
  measurement, its time, air-quality level, and the device's alert status.
  History shows up to 100 recent readings.
- The PM2.5 categories are based on the [European Air Quality Index](https://airindex.eea.europa.eu/AQI/).
  They are outdoor air quality categories used here for guidance when viewing
  indoor sensor readings.
- Users sign in to access the dashboard and measurement endpoints.
- A Raspberry Pi publishes sensor readings through an authenticated MQTT
  connection using TLS. Eclipse Mosquitto runs on AWS EC2.
- An MQTT subscriber validates measurements and stores them in SQLite.
- An authenticated user can save a PM2.5 alert threshold in Settings. The
  threshold is published through MQTT and has been observed on the Pi.
- The Raspberry Pi checks for sustained readings above the threshold and
  activates a single-colour LED and passive buzzer after 30 seconds. It sends
  readings and alert status approximately every five seconds while connected.
- Docker Compose runs FastAPI, Mosquitto, and the MQTT subscriber on AWS.
  Nginx serves the application over HTTPS, and the active AWS EBS root
  volume is encrypted at rest.

## Current limitations and next steps

- The PMS7003-to-dashboard flow, threshold changes, physical LED and buzzer,
  and dashboard pending alert, active alert, and reset have been observed.
  Repeat the complete demonstration before submission.
- Check the improved sign-in error message on AWS after deployment.
- The updated wiring diagram uses substitute Fritzing parts; the physical
  sensor and adapter pinout should be checked against their markings. The
  original Fritzing and architecture images are retained as concepts.
- Historical graphs, manual action logging, and Experiment Mode are not
  implemented in the current Monitoring Mode prototype.
- The sensor measures airborne particles; it cannot identify particular
  allergens or provide medical advice.

## Technologies

**Hardware:** Raspberry Pi 5, PMS7003 particulate sensor, single-colour LED,
and passive buzzer.

**Software:** Python, FastAPI, SQLite, Eclipse Mosquitto, MQTT, Docker Compose,
Nginx, HTML, CSS, Bootstrap, and AWS EC2.

## Documentation

| Document | Contents |
|---|---|
| [Local setup](RUNNING.md) | Running the web application locally |
| [System architecture](docs/system-architecture.md) | Architecture, data flow, and security |
| [Hardware](docs/hardware.md) | Components, connections, and wiring diagram status |
| [Project overview](docs/project-overview.md) | Problem, aims, and proposed scope |
| [Operating modes](docs/operating-modes.md) | Monitoring Mode and future concepts |
| [Experiments and analysis](docs/experiments.md) | Original future experiment concept |
| [AI chat log](AI_Chat_Log.md) | Summary of generative AI use in the project |

Some design documents describe proposed features and hardware, rather than
the implementation currently available. Experiment Mode is deferred.
