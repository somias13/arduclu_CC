"""arduclu — minimal Arduino CLI helper."""

import argparse
import sys


def connect(port: str, baud: int) -> None:
    try:
        import serial  # type: ignore
    except ImportError:
        print("pyserial is not installed. Run: pip install pyserial", file=sys.stderr)
        sys.exit(1)

    print(f"Connecting to {port} at {baud} baud…")
    with serial.Serial(port, baud, timeout=1) as ser:
        print("Connected. Press Ctrl+C to stop.")
        try:
            while True:
                line = ser.readline().decode("utf-8", errors="replace").rstrip()
                if line:
                    print(line)
        except KeyboardInterrupt:
            print("\nDisconnected.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Arduino CLI helper")
    parser.add_argument("--port", required=True, help="Serial port (e.g. /dev/ttyUSB0)")
    parser.add_argument("--baud", type=int, default=9600, help="Baud rate (default 9600)")
    args = parser.parse_args()
    connect(args.port, args.baud)


if __name__ == "__main__":
    main()
