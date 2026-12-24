# VUBEATZ CLOCK

Standalone USB MIDI master clock for Raspberry Pi.
Milestone 0.1.0 — Global MIDI Clock.

## Scope
- One global tempo: 30–300 BPM.
- Standard MIDI Clock: 24 PPQN.
- Start, Stop and Panic.
- USB MIDI output discovery and reconnection.
- Local touchscreen-friendly web interface.
- Optional systemd service.

No sequencer, Bluetooth, virtual mixer, channel routing or per-channel swing.
MIDI Clock is channel-less. Per-channel swing would require routing and delaying note events through the Pi; it cannot be applied to clock pulses by MIDI channel.

## Install
See docs/INSTALL.md. The initial target is Raspberry Pi OS. Timing is not yet performance-validated; Python scheduling on Linux is best-effort, not hard real-time.

## Run manually
~~~sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m vubeatz_clock
~~~
Open http://<raspberry-pi-ip>:8080.

Clock remains stopped after boot. Connect devices, choose tempo and press Start.
