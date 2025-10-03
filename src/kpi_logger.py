import matplotlib.pyplot as plt
import time

class KpiLogger:
    """Logger for LTE signal quality KPIs (RSRP, RSRQ) over time."""

    def __init__(self) -> None:
        """Initialize empty KPI lists."""

        self.timestamps = []
        self.rsrp = []
        self.rsrq = []

    def log(self, rsrp: float | None, rsrq: float | None) -> None:
        """Log a new KPI sample."""

        now = time.time()
        if not self.timestamps:
            self.start_time = now   # Record the start time

        self.timestamps.append(now - self.start_time)
        self.rsrp.append(rsrp if rsrp is not None else float('nan'))
        self.rsrq.append(rsrq if rsrq is not None else float('nan'))

    def plot(self, save_path: str | None = None) -> None:
        """Plot the collected KPI samples."""

        plt.figure(figsize=(10,5))
        plt.plot(self.timestamps, self.rsrp, label="RSRP (dBm)")
        plt.plot(self.timestamps, self.rsrq, label="RSRQ (dB)")
        plt.xlabel("Time (s)")
        plt.ylabel("Value")
        plt.title("Signal Quality KPIs")
        plt.legend()
        plt.grid(True)
        plt.show()
