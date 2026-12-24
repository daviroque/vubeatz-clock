# Milestone 0.1.0 — Global MIDI Clock

## Goal
A Raspberry Pi becomes a simple standalone master MIDI clock for USB MIDI devices.

## Included
- Global tempo 30–300 BPM.
- MIDI Clock at 24 PPQN.
- Start and Stop.
- Panic: Stop, then CC120, CC121 and CC123 on channels 1–16.
- USB MIDI output discovery and reconnection.
- Local touchscreen web UI.
- systemd service; clock remains stopped after boot.

## Excluded
Swing per channel, note routing, sequencing, Bluetooth, virtual mixer, firmware flashing and prebuilt SD image.

## Acceptance
1. UI loads on the local network.
2. BPM range is enforced.
3. All detected outputs receive the same clock.
4. Start, Stop and Panic messages are transmitted.
5. Reconnected devices can be rediscovered without restarting.
6. Service starts at boot without starting the clock.

## Validation
Must be tested on the target Raspberry Pi and actual M-VAVE devices. Timing is not performance-validated yet.
