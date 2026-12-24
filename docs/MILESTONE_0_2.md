# Milestone 0.2 — appliance migration foundation

**Status: planning and repository foundation committed. No appliance build or hardware validation yet.**

## Goal

Replace the 0.1 prototype architecture with a minimal, dependable Raspberry Pi appliance architecture. Keep the scope narrow: one global MIDI clock and a local control surface.

## Work included in this milestone foundation

- Record the intended appliance boundaries.
- Record the ALSA scheduled-queue timing strategy found in RaspiMIDIHub.
- Record the unresolved transport-vs-clock behavior instead of assuming it.
- Establish source provenance and GPL-3.0 licensing before adapting upstream code.
- Mark the old installer and runtime as prototype material, not a validated appliance installer.

## Implementation sequence

### 0.2a — inspect and isolate the timing backend
- Read the relevant ALSA sequencer queue API and the upstream clock generator.
- Identify the minimum code needed for a standalone clock service.
- Avoid importing the full plugin host, routing engine or UI framework.
- Add tests for tempo changes, scheduling cancellation, duplicate starts and shutdown.

### 0.2b — standalone clock service
- Create an ALSA-backed output manager.
- Support 24 PPQN and 30–300 BPM.
- Define and test Start/Stop semantics.
- Make hot-plug failure isolated per output.
- Implement panic and verify message delivery.

### 0.2c — control surface
- Replace the prototype UI with a single-screen appliance interface.
- Keep the browser separate from the clock service.
- Show connected MIDI outputs and meaningful errors.

### 0.2d — Raspberry Pi appliance
- Package the application as a Debian package.
- Add a dedicated systemd unit and boot-time service setup.
- Add local Wi-Fi AP configuration.
- Build a Raspberry Pi OS image only after the package and first-boot path are reproducible.

### 0.2e — hardware validation
- Test on the Raspberry Pi 3.
- Test both M-VAVE FM-1 devices, including reconnect behavior.
- Measure clock interval stability at 60, 120 and 300 BPM.
- Test power interruption and service recovery.
- Publish the image only after these checks.

## Acceptance criteria

- Clock remains stopped after boot.
- A browser disconnect does not affect clock generation.
- Start/Stop does not create duplicate workers or duplicate scheduled events.
- BPM changes take effect predictably.
- A missing USB device does not interrupt other outputs.
- Panic sends Stop and the documented all-channel controller messages.
- The system can be operated without a separate computer once the appliance is configured.

## Not included

Firmware update support, swing processing, sequencer features, Bluetooth and general MIDI routing are separate projects or later milestones.
