# Architecture

Browser / touchscreen → local HTTP API → ClockEngine → USB MIDI outputs.

- server.py serves the UI and JSON API.
- engine.py owns tempo, transport, MIDI ports and clock worker.
- static/index.html is the control surface.
- systemd service starts the application at boot.

Clock tick interval: 60 / (BPM × 24) seconds. Scheduling uses time.monotonic(), but Python/Linux is not hard real-time and may introduce jitter.

MIDI Clock, Start and Stop are channel-less. Panic sends Stop and CC120 (All Sound Off), CC121 (Reset All Controllers) and CC123 (All Notes Off) on all 16 channels.

Security: the first milestone binds to all network interfaces without authentication. Use only on a trusted LAN; never expose port 8080 publicly.
