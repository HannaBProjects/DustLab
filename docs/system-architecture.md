## System Architecture Overview

The diagram below illustrates the proposed architecture of DustLab, including sensor data collection, MQTT communication, cloud deployment, data storage, and secure access to the web dashboard.

![DustLab System Architecture](images/system-architecture.png)

*Figure 1. Proposed system architecture of DustLab.*

## Current Implementation Scope

The architecture described here supports the Monitoring Mode MVP.
Experiment management, automated recovery-time calculations, and
comparisons between interventions are outside the current scope.

## Planned System Components

- **Raspberry Pi 5:** reads measurements from the PMS7003 and SCD41 sensors.
- **MQTT broker:** provides publish-subscribe communication between the Raspberry Pi and the cloud application.
- **FastAPI application:** processes incoming measurements and provides authenticated access to the web dashboard.
- **SQLite database:** stores measurements, manually recorded actions, and alert records.
- **Web dashboard:** displays current readings, historical graphs, PM2.5 warnings, and timestamped action markers.

The web application will be deployed to AWS and accessed through
a custom HTTPS domain.

## Planned Data Flow

1. The Raspberry Pi collects sensor readings and attaches a timestamp and device identifier.
2. The Raspberry Pi publishes the readings to an MQTT topic.
3. A subscriber running on the cloud server receives and validates the messages.
4. Valid measurements are stored in SQLite.
5. The FastAPI application retrieves the stored data for the dashboard.
6. An authenticated user can record one action at a time. The application stores the action and its timestamp.
7. The dashboard displays action markers alongside measurements so the user can observe subsequent changes.

Sensor data collection and storage will continue while the dashboard
is closed. Physical actions, such as opening a window or switching
on an air purifier, will be performed manually by the user.

## Security: current implementation

- **Data at rest:** on 6 December 2026, the EC2 root EBS volume containing
  `~/DustLab/data` was replaced with an encrypted volume. The AWS console
  showed `Encrypted` and the AWS-managed KMS key `aws/ebs`. This protects
  the SQLite database and other files on that volume at the storage level;
  it does not replace account and file access controls.
- **Web traffic:** the browser connects to `https://dustlab.online` using
  HTTPS. Nginx terminates TLS and forwards requests to FastAPI on the EC2
  host through the loopback interface.
- **Application access:** the dashboard and history require sign-in, and
  measurement API endpoints require an authenticated session. Passwords
  are stored as hashes. The session signing secret is kept in a server-side
  environment file outside the repository.
- **MQTT communication:** the Raspberry Pi connects to Mosquitto over TLS
  on port 8883 using its own credentials. Mosquitto topic permissions allow
  the Pi to publish measurements and read the alert threshold. Internal
  communication between the subscriber and Mosquitto uses port 1883 on the
  Docker network; the host's port 1883 is bound to loopback.
- **Database access:** FastAPI and the MQTT subscriber share the SQLite
  database through the application data directory. The database is not
  exposed as a network database service.

## Security checks and limitations

- The pre-migration EBS snapshot and original root volume were retained for
  recovery and are **not encrypted**. Keep access restricted; after recovery
  and backup needs have been reviewed, decide how to protect or remove them.
  Encryption of the new root volume does not retroactively encrypt old copies.
- Additional exports or backups need their own encryption and access controls.
- Verify access to all relevant endpoints and review server, device, file,
  AWS account and SSH permissions before submission. The data-at-rest check
  above applies to the AWS volume, not automatically to the Raspberry Pi.
- A threshold change was observed on the Raspberry Pi over MQTT. The complete
  sensor-to-dashboard flow and physical LED/buzzer response still need to be
  rechecked after the hardware is connected.

