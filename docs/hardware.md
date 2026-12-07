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

The existing [Fritzing source](DustLab_Wiring.fzz) and image below describe an
earlier proposed DustLab assembly, **not the current combined wiring**. In
particular, the image does not show the current single-colour LED and the
group-project output circuit. The Fritzing diagram still needs to be updated
and checked against the actual assembly before it is used as the final wiring
diagram.

![Earlier proposed DustLab wiring](images/DustLab_Wiring_bb.png)

The drawing uses a Raspberry Pi 4B representation for the 40-pin header; the
physical device used in the prototype is a Raspberry Pi 5.

## Hardware safety

- Power off and disconnect the Raspberry Pi before changing connections.
- Raspberry Pi GPIO pins use 3.3 V logic and must not receive 5 V signals.
- Confirm the PMS7003 adapter's pinout and the circuit connections before use.
