import argparse
from .engine import ClockEngine
from .server import serve

def main():
    parser = argparse.ArgumentParser(description="VUBEATZ CLOCK — global USB MIDI clock")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    engine = ClockEngine()
    engine.refresh_outputs()
    serve(engine, args.host, args.port)

if __name__ == "__main__":
    main()
