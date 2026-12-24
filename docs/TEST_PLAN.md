# Test plan — 0.1.0

## Software
- [ ] Install dependencies in a clean virtual environment.
- [ ] Load the interface.
- [ ] Reject BPM below 30 and above 300.
- [ ] Change BPM while running.
- [ ] Verify Start, Stop and Panic MIDI messages.
- [ ] Verify repeated Start/Stop does not create duplicate clock threads.

## Raspberry Pi
- [ ] Install on Raspberry Pi 3.
- [ ] Confirm USB MIDI outputs are listed.
- [ ] Confirm all connected devices receive clock.
- [ ] Unplug and reconnect a device while running.
- [ ] Reboot: service starts, clock remains stopped.
- [ ] Test 60, 120 and 300 BPM for at least 10 minutes.
- [ ] Measure interval stability with a MIDI monitor or external analyzer.
- [ ] Repeat with both FM-1 units connected through the intended powered hub.

Record Pi model, OS, Python version, hub/power supply, devices, BPM, measured jitter and reconnection behavior. Do not infer timing precision from the displayed BPM.
