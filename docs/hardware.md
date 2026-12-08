# Hardware

## Current prototype

DustLab uses a Raspberry Pi 5 and a Plantower PMS7003 sensor to monitor PM2.5.
A single-colour LED and a passive buzzer provide local alerts. The Raspberry
Pi, LED, and buzzer are shared with the separate group project; its other
connected sensors are not read by DustLab's current program.

| Component | Purpose | Connection |
|---|---|---|
| Raspberry Pi 5 | Reads the sensor, runs alert logic, and sends MQTT messages | UART, GPIO, network |
| PMS7003 | Measures airborne particles; DustLab uses its PM2.5 reading | UART |
| Single-colour LED | Visual alert | BCM GPIO18, physical pin 12 |
| Passive buzzer | Audible alert | BCM GPIO17, physical pin 11 |

The device program uses a 30-second delay above the configured PM2.5 threshold.
During an active alert, the LED is on and the buzzer sounds intermittently.
The LED and buzzer have been observed working with the prototype.

## Connections

The PMS7003 was added to the existing group-project assembly. The DustLab
connection plan uses the following **physical header pins**; check the actual
cable and adapter markings before changing or reproducing the wiring.

| PMS7003 connection | Raspberry Pi 5 |
|---|---|
| VCC | Pin 4 — 5 V |
| GND | Pin 9 — GND |
| TX | Pin 10 — GPIO15 (RX) |
| RX, if connected | Pin 8 — GPIO14 (TX) |

DustLab's current code reads data from the sensor; it does not send sensor
control commands. The measured PM2.5 readings were observed on the dashboard.

The LED and buzzer remain wired as in the group-project assembly:

| Output | Raspberry Pi connection | Circuit recorded in group project |
|---|---|---|
| LED | GPIO18, physical pin 12 | 220 Ω series resistor; GND on physical pin 14 |
| Passive buzzer | GPIO17, physical pin 11 | Two 220 Ω resistors in series; shared GND on physical pin 14 |

The two projects share these outputs. Stop one project's device program before
starting the other so they do not attempt to control the same GPIO pins.

## Wiring diagram

### DustLab wiring diagram

The diagram shows the DustLab connections, including the sensor, LED, and
buzzer. The [Fritzing source](DustLab_Wiring_Current.fzz) can be opened and
edited in Fritzing.

![DustLab wiring diagram](images/DustLab_Wiring_Current.png)

Fritzing did not have the exact components used in the prototype. The diagram
therefore uses a Raspberry Pi 4B to represent the Raspberry Pi 5's 40-pin
header, and a PMS5003 part to represent the PMS7003. The diagram's Raspberry Pi
pin assignments were compared with the DustLab code and the recorded LED and
buzzer wiring. The PMS5003 symbol is illustrative: its connector must not be
assumed to match a physical PMS7003 or adapter. Check the actual sensor's
markings and pinout when wiring the device.

### Initial concept — not the current implementation

The [original Fritzing file](DustLab_Wiring.fzz) and image below show an
earlier proposed DustLab assembly. The initial concept included an SCD41 for
temperature, humidity, and CO₂. During development, the project was narrowed
to its main purpose: monitoring PM2.5 using the PMS7003. DustLab does not read
the SCD41 in its current implementation; it could be considered for future
development.

![Earlier proposed DustLab wiring](images/DustLab_Wiring_bb.png)

## Hardware safety

- Power off and disconnect the Raspberry Pi before changing connections.
- Raspberry Pi GPIO pins use 3.3 V logic and must not receive 5 V signals.
- Confirm the PMS7003 adapter's pinout and the circuit connections before use.
