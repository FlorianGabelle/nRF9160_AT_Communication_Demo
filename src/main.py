from modem import Modem
from at_parser import AtParser
from kpi_logger import KpiLogger
import time

def wait_for_sim(modem: Modem, timeout: int = 30, interval: float = 1.0) -> dict | None:
    """Wait until the SIM/UICC is initialized."""

    start = time.time()
    while True:
        resp = modem.send("AT%XSIM?")
        sim = AtParser.parse_xsim(resp)
        print("SIM status:", sim)
        if sim and sim.get("state") == "UICC initialization OK":
            return sim
        if time.time() - start > timeout:
            print("Timeout waiting for SIM initialization. Last status:", sim)
            return sim
        time.sleep(interval)

def wait_for_registration(modem: Modem, timeout: int = 60, interval: float = 2.0) -> str | None:
    """Wait until the UE registers to the network."""

    start = time.time()
    while True:
        resp = modem.send("AT+CEREG?")
        status = AtParser.parse_cereg(resp)
        print("CEREG status:", status)
        if status in ["Registered, home network", "Registered, roaming"]:
            return status
        if time.time() - start > timeout:
            print("Timeout waiting for network registration. Last status:", status)
            return status
        time.sleep(interval)

def attach_and_monitor(modem: Modem, kpi_logger: KpiLogger, kpi_samples: int = 10, kpi_interval: float = 2.0) -> None:
    """Perform attach flow and monitor KPIs."""

    # Device identity
    print("Manufacturer:", modem.send("AT+CGMI")) # Nordic Semiconductor ASA
    print("Model:", modem.send("AT+CGMM")) # nRF9160-SICA
    print("Firmware:", modem.send("AT+CGMR")) # mfw_nrf9160_1.3.7

    # Enable full functionality
    modem.send("AT+CFUN=1")

    # SIM initialization
    wait_for_sim(modem)

    # Network registration
    wait_for_registration(modem)

    # Collect KPIs periodically
    for _ in range(kpi_samples):
        resp = modem.send("AT+CESQ")
        kpi = AtParser.parse_cesq(resp)
        print(f"RSRP={kpi.get('RSRP_dBm')} dBm, RSRQ={kpi.get('RSRQ_dB')} dB")
        kpi_logger.log(kpi.get('RSRP_dBm'), kpi.get('RSRQ_dB'))
        time.sleep(kpi_interval)

    # Plot KPIs
    kpi_logger.plot()

if __name__ == "__main__":
    modem = Modem(port="COM10")
    kpi_logger = KpiLogger()
    try:
        attach_and_monitor(modem, kpi_logger)
    finally:
        modem.close()
