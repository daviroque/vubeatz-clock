"""Best-effort global MIDI clock engine; not hard real-time."""
from __future__ import annotations
import threading
import time
from typing import Optional
import mido

class ClockEngine:
    MIN_BPM = 30
    MAX_BPM = 300
    PPQN = 24

    def __init__(self):
        self._lock = threading.RLock()
        self._bpm = 120.0
        self._running = False
        self._outputs = {}
        self._thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()
        self._last_error = None

    def set_bpm(self, value):
        bpm = float(value)
        if not self.MIN_BPM <= bpm <= self.MAX_BPM:
            raise ValueError("BPM must be between 30 and 300")
        with self._lock:
            self._bpm = bpm
        return bpm

    def refresh_outputs(self):
        try:
            names = set(mido.get_output_names())
        except Exception as exc:
            with self._lock:
                self._last_error = f"MIDI discovery failed: {exc}"
            return self.output_names()
        with self._lock:
            for name in list(self._outputs):
                if name not in names:
                    try: self._outputs[name].close()
                    except Exception: pass
                    del self._outputs[name]
            for name in sorted(names):
                if name not in self._outputs:
                    try: self._outputs[name] = mido.open_output(name)
                    except Exception as exc: self._last_error = f"Could not open {name}: {exc}"
            return sorted(self._outputs)

    def output_names(self):
        with self._lock:
            return sorted(self._outputs)

    def status(self):
        with self._lock:
            return {"bpm": self._bpm, "running": self._running,
                    "outputs": sorted(self._outputs), "error": self._last_error,
                    "ppqn": self.PPQN}

    def _broadcast(self, message):
        with self._lock:
            dead = []
            for name, port in self._outputs.items():
                try: port.send(message)
                except Exception as exc:
                    self._last_error = f"MIDI send failed on {name}: {exc}"
                    dead.append(name)
            for name in dead:
                try: self._outputs[name].close()
                except Exception: pass
                self._outputs.pop(name, None)

    def start(self):
        self.refresh_outputs()
        with self._lock:
            if self._running: return
            self._running = True
            self._stop_event.clear()
            self._broadcast(mido.Message("start"))
            self._thread = threading.Thread(target=self._clock_loop, name="midi-clock", daemon=True)
            self._thread.start()

    def _clock_loop(self):
        next_tick = time.monotonic()
        while not self._stop_event.is_set():
            with self._lock:
                interval = 60.0 / (self._bpm * self.PPQN)
            now = time.monotonic()
            if now >= next_tick:
                self._broadcast(mido.Message("clock"))
                next_tick += interval
                if now - next_tick > interval * 4:
                    next_tick = now + interval
            else:
                self._stop_event.wait(min(next_tick - now, 0.002))

    def stop(self):
        with self._lock:
            was_running = self._running
            self._running = False
            self._stop_event.set()
            thread = self._thread
            self._thread = None
        if thread and thread is not threading.current_thread():
            thread.join(timeout=1.0)
        if was_running:
            self._broadcast(mido.Message("stop"))

    def panic(self):
        self.stop()
        self.refresh_outputs()
        for channel in range(16):
            for control in (120, 121, 123):
                self._broadcast(mido.Message("control_change", channel=channel, control=control, value=0))

    def close(self):
        self.stop()
        with self._lock:
            for port in self._outputs.values():
                try: port.close()
                except Exception: pass
            self._outputs.clear()
