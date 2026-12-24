# Architecture

## Product shape

VUBEATZ CLOCK is intended to be a small, dedicated Raspberry Pi appliance, not a general-purpose MIDI hub.

```text
USB MIDI devices
      |
ALSA Sequencer / scheduled output
      |
VUBEATZ clock service
      |
Local HTTP control surface
      |
Touchscreen or phone on the appliance Wi-Fi
```

The clock service must remain independent of the browser. Losing a browser connection must not stop or restart the MIDI clock.

## Runtime responsibilities

1. **Clock engine** — tempo, transport state, 24-PPQN generation and panic.
2. **ALSA MIDI backend** — discover output ports, schedule clock events and handle device disappearance/reappearance.
3. **Control API** — expose status and explicit commands; validate BPM and state transitions.
4. **Web UI** — one-screen operation with large BPM, Start, Stop, Panic and connected-device status.
5. **Appliance services** — boot ordering, Wi-Fi access point, service supervision and eventually read-only filesystem support.

These boundaries are targets for the migration; they are not all implemented in the current code.

## Timing strategy

The 0.1 prototype uses a Python thread and `time.monotonic()` to send each clock event. This is useful as a functional prototype but is not a reliable timing architecture for the final device.

RaspiMIDIHub contains a `ScheduledClockGenerator` that fills an ALSA sequencer queue ahead of time. ALSA performs the scheduled dispatch while Python replenishes the queue. The VUBEATZ implementation should adapt the smallest necessary part of this strategy, not import the full plugin host.

Important limitation: ALSA queue scheduling can reduce user-space scheduling jitter; it does not make the Raspberry Pi a hard real-time system or guarantee identical behavior across USB MIDI drivers.

## Transport semantics — decision still open

MIDI Clock (F8) and MIDI transport (FA Start, FC Stop) are separate messages. The upstream RaspiMIDIHub Master Clock deliberately continues clock ticks while transport is stopped. Some hardware uses continuous clock for synchronization; other workflows expect clock to stop with transport.

Do not silently change this behavior during extraction. The implementation milestone must make the behavior explicit and test it with the user's devices. The initial UI may present Start/Stop as transport controls while the clock generator's run state is a separately documented decision.

## MIDI output lifecycle

- Enumerate ALSA MIDI output ports.
- Open or subscribe only to eligible hardware outputs.
- Detect removed devices and release stale handles.
- Re-enumerate after hot-plug events or a bounded polling interval.
- Never let one failed output prevent clock delivery to other outputs.
- Ensure panic reaches every currently available output.

## Appliance networking

The intended appliance has its own Wi-Fi access point and serves its control UI locally. The first implementation should reuse only the minimum proven networking and systemd pieces from RaspiMIDIHub. Internet access must not be a runtime requirement for clock operation.

The bootstrap-image design in RaspiMIDIHub is a reference, not a ready-made VUBEATZ image. Its first-boot installer expects internet access and the full upstream package flow; it must be adapted and independently tested before use.

## Security

The control surface is intended for a private, local appliance network. Until authentication and network isolation are implemented, do not expose its HTTP control API to an untrusted LAN or the public internet.

## Out of scope for the first appliance milestone

- Sequencer or note routing.
- Bluetooth MIDI.
- Per-channel swing.
- General MIDI patching or a routing matrix.
- Firmware flashing.

Firmware management is a future, isolated subsystem. It must not be able to interrupt clock operation.


## Mandatory Raspberry Pi 3 constraint

Raspberry Pi 3 is the required target platform. The initial baseline is Pi 3 Model B/B+ on Raspberry Pi OS Lite 64-bit (ARM64), with a headless, low-memory runtime. No dependency may silently raise the hardware baseline to Pi 4/5. See [PLATFORM_RASPBERRY_PI_3.md](PLATFORM_RASPBERRY_PI_3.md) for the compatibility policy and release gate. In particular, do not copy the upstream CPU-affinity assumptions without adapting them; scheduled ALSA output must be measured on the actual Pi 3.
