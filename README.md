# VUBEATZ CLOCK

**Standalone MIDI master clock and device appliance for Raspberry Pi.**

The project is being reworked from the original 0.1 Python prototype into a focused appliance, using selected technical foundations from [RaspiMIDIHub](https://github.com/wamdam/raspimidihub) while keeping the original project independent and unchanged.

## Product direction

- One global tempo, 30–300 BPM.
- Standard MIDI Clock, 24 PPQN.
- Start / Stop / Panic.
- USB MIDI output discovery and reconnection.
- Local, touchscreen-friendly control surface.
- Dedicated Wi-Fi access point for local control.
- Automatic startup as a system service; clock remains stopped after boot.
- Future, separate device-management module for compatible M-VAVE firmware workflows.

No sequencer, Bluetooth MIDI, routing matrix, channel processing or per-channel swing is part of the initial clock appliance.

## Current status

**Architecture migration in progress. Not yet an installable appliance.**

The 0.1 prototype remains in the repository as a historical starting point. Its Python-thread clock loop, HTTP service and installer have not been validated on the target Raspberry Pi and are not the target architecture.

The next implementation stage is to replace best-effort tick emission with ALSA queue scheduling, then build the minimal boot/network/UI appliance around it.

See:
- [Milestone 0.2 — appliance migration](docs/MILESTONE_0_2.md)
- [Architecture and migration decisions](docs/ARCHITECTURE.md)
- [Provenance and credits](docs/PROVENANCE_AND_CREDITS.md)
- [Test plan](docs/TEST_PLAN.md)

## Target hardware

**Raspberry Pi 3 is a mandatory target.** The initial baseline is Raspberry Pi 3 Model B / B+ with Raspberry Pi OS Lite 64-bit (ARM64). A powered USB hub is recommended when connecting multiple bus-powered devices. See [the Pi 3 platform requirement](docs/PLATFORM_RASPBERRY_PI_3.md) for constraints and acceptance criteria.

## Development status and honesty

No claim is made that timing precision, hot-plug behavior, Wi-Fi access point setup, firmware updates, or a bootable image have been validated on physical hardware. Those require explicit software and hardware test results.

## License

GPL-3.0-only. See [LICENSE](LICENSE) and [provenance/credits](docs/PROVENANCE_AND_CREDITS.md).
