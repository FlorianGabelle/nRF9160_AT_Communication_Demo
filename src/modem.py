import serial
import time

class Modem:
    """Serial interface for nRF9160/LTE modem using AT commands."""

    def __init__(self, port: str = "COM10", baudrate: int = 115200, timeout: float = 2.0):
        """Initialize serial connection to the modem."""

        self.ser = serial.Serial(port, baudrate, timeout=timeout)

    def send(self, cmd: str, delay: float = 0.1) -> str:
        """Send an AT command and return the full response."""

        self.ser.reset_input_buffer()
        self.ser.reset_output_buffer()

        self.ser.write((cmd + "\r\n").encode())
        time.sleep(delay)

        resp = self.ser.read_all().decode(errors='ignore').strip()
        if resp.endswith("OK"):
            resp = resp[: -len("OK")].rstrip() # Remove trailing "OK" if present

        return resp

    def close(self) -> None:
        """Close the serial connection."""
        
        self.ser.close()
