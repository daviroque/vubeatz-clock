# Provenance and credits

## Project ownership

VUBEATZ CLOCK is maintained in the separate repository:

https://github.com/daviroque/vubeatz-clock

The original repository remains separate and is not modified by this project:

https://github.com/daviroque/raspimidihubfm1

## Upstream project

The appliance migration studies and may adapt selected technical components from:

- **RaspiMIDIHub**
- Upstream repository: https://github.com/wamdam/raspimidihub
- Original author/maintainer credited by its repository: **Daniel Kraft**
- Upstream license: GNU General Public License version 3 (GPL-3.0)

Relevant upstream areas inspected during the migration:
- `src/raspimidihub/clock_gen.py` — ALSA queue look-ahead clock scheduler.
- `plugins/master_clock/` — reference transport and BPM behavior.
- `src/raspimidihub/alsa_seq.py` and `src/raspimidihub/plugin_host/alsa_client.py` — ALSA sequencer integration.
- `image/`, `systemd/`, `udev/`, `debian/` and `rosetup/` — appliance packaging and boot infrastructure.

At this repository revision, these files have been inspected as technical references; this note does not claim that their source code has already been copied into VUBEATZ CLOCK. When code is adapted or copied, the relevant source notices and attribution must be retained, the changed files must be identified, and the corresponding source must remain available under GPL-3.0.

## License

The VUBEATZ CLOCK repository is licensed under GPL-3.0-only. The full license text is in the repository root `LICENSE`.

This licensing decision is made before importing upstream implementation code so that the project does not continue advertising the earlier MIT license while incorporating GPL-3.0 code.

## Naming

M-VAVE and FM-1 are product names of their respective owners. VUBEATZ CLOCK is an independent community project and is not presented as an official M-VAVE product.
