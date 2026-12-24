# Installation status

**The old 0.1 installer is not the installation path for the appliance migration.**

The script at `scripts/install.sh` belongs to the initial Python/HTTP prototype. It installs that prototype as a user service; it does not configure the dedicated Wi-Fi access point, ALSA scheduled-clock backend, appliance boot flow or a complete Raspberry Pi image.

Do not treat it as a finished appliance installer.

## Current development setup

For development only, the original prototype can still be run using the instructions in the Git history and the 0.1 milestone documentation. Its timing and installation behavior have not been validated on the target Raspberry Pi.

## Planned appliance installation

The intended end-user flow is:

1. Flash a VUBEATZ CLOCK Raspberry Pi OS image to a microSD card.
2. Power on the Raspberry Pi.
3. Connect to the VUBEATZ local Wi-Fi network or use a directly attached touchscreen.
4. Open the local control surface.
5. Connect USB MIDI devices and start the clock.

This flow is a product target, not an available installer yet. Image generation, first-boot configuration, Wi-Fi behavior and hardware recovery still need implementation and physical testing.

## Target hardware

Initial target: Raspberry Pi 3 with 64-bit Raspberry Pi OS and USB MIDI devices. A powered USB hub is recommended for multiple bus-powered devices.
