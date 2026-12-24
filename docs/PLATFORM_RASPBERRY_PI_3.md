# Raspberry Pi 3 platform requirement

**Raspberry Pi 3 is a mandatory target, not an optional compatibility goal.**

VUBEATZ CLOCK must remain usable on Raspberry Pi 3 hardware. Do not introduce a dependency, service, image feature or runtime assumption that requires a Raspberry Pi 4/5.

## Baseline target

- Raspberry Pi 3 family, with Raspberry Pi 3 Model B / B+ as the initial performance baseline.
- 64-bit ARM operating system (aarch64 / Debian arm64) using Raspberry Pi OS Lite.
- Headless operation; no desktop environment is required.
- 1 GB RAM on the B/B+ baseline. Keep memory use low and avoid heavyweight frameworks.
- USB 2.0 MIDI devices. A powered USB hub is recommended for multiple bus-powered devices.
- Wired USB MIDI only in the first clock milestone. Bluetooth is out of scope.

The Pi 3 Model A+ has less memory and different connectivity. Keep the software architecture compatible where practical, but do not claim it is validated until tested separately.

## Software constraints

1. Prefer packages available from the Raspberry Pi OS / Debian ARM64 repositories.
2. Every Python dependency must support the Python version shipped by the selected Raspberry Pi OS release and provide ARM64-compatible wheels or a reproducible source build.
3. Do not depend on x86-only binaries, GPU acceleration, containers, Node-based build pipelines at runtime, or desktop-only services.
4. The clock service must run without a browser, touchscreen, internet connection or remote computer.
5. The local web interface must be lightweight and must not be responsible for MIDI timing.
6. Do not assume CPU isolation, a specific CPU governor, or a particular kernel scheduling feature. The upstream RaspiMIDIHub scheduler uses CPU-affinity helpers; those must not be copied blindly.
7. ALSA sequencer queue scheduling is the preferred timing direction, but its behavior and jitter must be measured on the Pi 3 itself.
8. Keep the system bootable and recoverable from microSD. Read-only filesystem features are deferred until the ordinary boot and update path is proven.

## Performance and power

- Test with two M-VAVE FM-1 devices connected simultaneously.
- Repeat tests with the powered USB hub intended for normal use.
- Measure clock intervals at 30, 60, 120 and 300 BPM; do not infer timing quality from the displayed BPM.
- Observe CPU and memory use during a sustained run.
- Verify that hot-plugging one device does not interrupt clock delivery to the other.
- Use a stable Pi 3 power supply. USB power instability must be distinguished from MIDI/software faults.

## Compatibility status

| Target | Status |
|---|---|
| Raspberry Pi 3 Model B | Required target; hardware validation pending |
| Raspberry Pi 3 Model B+ | Required target; hardware validation pending |
| Raspberry Pi 3 Model A+ | Compatibility intended; validation pending |
| Raspberry Pi 4 / 5 | Not a substitute for Pi 3 validation |

## Acceptance gate

A release cannot be called Pi 3 compatible until a clean install and the complete clock/USB test plan have passed on a physical Raspberry Pi 3. Building successfully on another computer or booting in an emulator is not sufficient.
