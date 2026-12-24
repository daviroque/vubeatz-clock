# Test plan — appliance migration

Tests are grouped by stage. A checkbox is not considered complete until the result is recorded.

## Clock engine and ALSA backend

- [ ] Verify 24 PPQN output.
- [ ] Verify 30, 60, 120 and 300 BPM.
- [ ] Measure tick interval distribution and jitter.
- [ ] Change BPM while running and measure transition behavior.
- [ ] Verify transport message order and semantics.
- [ ] Verify repeated Start/Stop does not duplicate scheduled events.
- [ ] Verify clean cancellation of queued events at shutdown.
- [ ] Verify one failing MIDI output does not block other outputs.
- [ ] Verify Panic behavior on all 16 MIDI channels.

## USB lifecycle

- [ ] Detect outputs present at service startup.
- [ ] Connect an output after startup.
- [ ] Disconnect an output while running.
- [ ] Reconnect the same output.
- [ ] Test two M-VAVE FM-1 devices simultaneously.
- [ ] Repeat through the intended powered USB hub.

## Web control

- [ ] Set BPM from the interface.
- [ ] Start, Stop and Panic.
- [ ] Confirm browser reload/disconnect does not alter clock state.
- [ ] Confirm invalid API requests are rejected.
- [ ] Confirm error states are visible.

## Appliance

- [ ] Build the Debian package from a clean checkout.
- [ ] Install on Raspberry Pi 3.
- [ ] Verify service starts on boot with clock stopped.
- [ ] Verify Wi-Fi access point and local UI.
- [ ] Verify operation without internet after initial setup.
- [ ] Verify service recovery after process failure.
- [ ] Test power loss and filesystem behavior.
- [ ] Build and flash the image from a clean host environment.

## Test record

Record Pi model, OS image/date, kernel, Python version, USB hub and power supply, connected devices, BPM, measured jitter, ALSA port names, and reconnect results. Do not infer timing precision from the BPM display or from a successful UI response.

## Current result

No tests in this plan are marked complete by this document. Physical Raspberry Pi and MIDI hardware validation remains pending.


## Raspberry Pi 3 release gate

- [ ] Clean installation on a physical Raspberry Pi 3 Model B.
- [ ] Repeat on Pi 3 Model B+ when available.
- [ ] Confirm the selected OS is 64-bit ARM (aarch64, arm64).
- [ ] Confirm all dependencies install from ARM64 packages or reproducible ARM64 builds.
- [ ] Record idle and sustained CPU/RAM use.
- [ ] Run 30, 60, 120 and 300 BPM timing measurements on the Pi 3.
- [ ] Run both FM-1 devices simultaneously, first directly where power permits and then through the intended powered hub.
- [ ] Verify the clock service continues without a browser connected and without internet access.
- [ ] Reboot repeatedly and confirm clock remains stopped until Start is pressed.
