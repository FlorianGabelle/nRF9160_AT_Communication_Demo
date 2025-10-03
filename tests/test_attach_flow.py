import pytest
from modem import Modem
from at_parser import AtParser
import time

@pytest.fixture(scope="module")
def modem():
    m = Modem(port="COM10")
    yield m
    m.close()

@pytest.mark.attach
def test_identity(modem):
    """Verify the modem returns correct manufacturer, model, and firmware."""
    manufacturer = modem.send("AT+CGMI")
    model = modem.send("AT+CGMM")
    firmware = modem.send("AT+CGMR")
    assert "Nordic" in manufacturer, f"Unexpected manufacturer: {manufacturer}"
    assert "nRF" in model, f"Unexpected model: {model}"
    assert firmware.strip(), f"Firmware string empty: {firmware}"

@pytest.mark.attach
def test_sim_initialized(modem):
    """Wait until the SIM/UICC is initialized and ready for network attach."""
    timeout = 30
    start = time.time()
    while True:
        sim = AtParser.parse_xsim(modem.send("AT%XSIM?"))
        print("SIM status:", sim)
        if sim and sim.get("state") == "UICC initialization OK":
            break
        if time.time() - start > timeout:
            pytest.fail(f"SIM not ready after {timeout}s: {sim}")
        time.sleep(1)

@pytest.mark.attach
def test_network_registration(modem):
    """Verify that the modem registers to the LTE network (home or roaming)."""
    modem.send("AT+CFUN=1")
    timeout = 60
    start = time.time()
    while True:
        reg = AtParser.parse_cereg(modem.send("AT+CEREG?"))
        if reg in ["Registered, home network", "Registered, roaming"]:
            break
        if time.time() - start > timeout:
            pytest.fail(f"Registration failed after {timeout}s: {reg}")
        time.sleep(2)
