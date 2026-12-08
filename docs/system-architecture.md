## System architecture

DustLab's current Monitoring Mode reads PM2.5 from a PMS7003 sensor and
displays measurements through a FastAPI application on AWS. The diagram
describes the implemented data flow and the direction of communication.

```mermaid
flowchart LR
    Sensor[PMS7003 sensor] -->|PM2.5 over UART| Pi[Raspberry Pi 5]
    Pi -->|GPIO| Outputs[LED and passive buzzer]
    Pi -->|Measurements and alert status: MQTT over TLS| Broker
    Broker -->|Threshold: MQTT over TLS| Pi
    subgraph AWS["AWS EC2"]
        Broker[Mosquitto MQTT broker] -->|Measurements| Subscriber[MQTT subscriber]
        Subscriber -->|Measurements and alert status| DB[(SQLite on encrypted EBS)]
        DB -->|Saved threshold| Subscriber
        Subscriber -->|Threshold| Broker
        Web[FastAPI] <-->|Readings and settings| DB
        Nginx[Nginx] <-->|Local HTTP| Web
    end
    Browser[User browser] <-->|HTTPS| Nginx
```

The earlier [concept diagram](images/system-architecture.png) includes an
SCD41, graphs, and Experiment Mode; it does not represent the current
implementation. See [hardware](hardware.md) for the wiring diagram's status.

## Components and data flow

1. The Raspberry Pi reads PM2.5 from the PMS7003. While running, it sends
   readings, its active alert status, and its current threshold approximately
   every five seconds to the Mosquitto broker on AWS via authenticated MQTT
   over TLS.
2. The MQTT subscriber validates messages and stores measurements in SQLite.
   It also stores the device's latest alert status and threshold. Measurement
   timestamps are assigned by the server when records are stored.
3. FastAPI reads the database and serves the dashboard and history through
   Nginx over HTTPS. The dashboard requests updates approximately every five
   seconds; history displays up to 100 recent readings.
4. An authenticated user can change the PM2.5 threshold in Settings. The
   server stores it and the subscriber publishes it to a retained MQTT topic.
   The Raspberry Pi receives the setting and applies it to new readings.
5. If readings stay above the threshold for 30 seconds, the device activates
   the LED and buzzer and reports an active alert. The dashboard displays that
   status; if recent device status is unavailable, it reports it as unknown.

The Pi's startup threshold is 15 µg/m³ until a setting is received. It uses
the last received value in memory while running; that value is not saved to a
local configuration file. Collection continues when the browser is closed,
provided the device program and cloud services are running and connected.

The current application does not implement SCD41 readings, historical graphs,
manual action logging, or Experiment Mode.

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
- **AWS account sign-in:** a time-based one-time password (TOTP) MFA device
  was registered for the AWS Builder ID used to access the project. This adds
  a second sign-in factor without storing authentication codes in the project.
- **Server administration:** the EC2 instance's `launch-wizard-1` security
  group permits inbound SSH (port 22) from the AWS-managed EC2 Instance Connect
  prefix list for the Stockholm region (`eu-north-1`), instead of all IPv4
  addresses. A new browser-based terminal connection was tested successfully
  after the rule change. HTTPS, HTTP, and MQTT over TLS remain allowed by
  separate inbound rules. The prefix list restricts network source addresses;
  access still depends on AWS permissions and server authentication.
- **Raspberry Pi access:** according to the device owner, SSH key-based access
  was configured when setting up the shared Raspberry Pi for the group project.
  Device account settings are shared between projects when the same account is
  used. Password sign-in was retained as a fallback because a separate keyboard
  and monitor are not available.
  The current SSH configuration has not been independently checked as part
  of this documentation update; the password and private key are not included.

## Security checks and limitations

- The pre-migration EBS snapshot and original root volume were retained for
  recovery and are **not encrypted**. Keep access restricted; after recovery
  and backup needs have been reviewed, decide how to protect or remove them.
  Encryption of the new root volume does not retroactively encrypt old copies.
- Additional exports or backups need their own encryption and access controls.
- Verify access to all relevant endpoints and review server, device, file,
  AWS account and SSH permissions before submission. The data-at-rest check
  above applies to the AWS volume, not automatically to the Raspberry Pi.
- Sensor readings, threshold changes, physical LED and buzzer activation,
  and the dashboard's active alert and reset have been observed. The updated
  pending-alert message and the next AWS deployment should be checked again
  before the final demonstration.

