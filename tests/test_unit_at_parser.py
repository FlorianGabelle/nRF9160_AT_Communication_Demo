import pytest
from at_parser import AtParser

@pytest.mark.unit
def test_parse_xsim_ok() -> None:
    """Verify parse_xsim correctly parses a SIM response with no cause."""
    resp = "%XSIM: 1"
    sim = AtParser.parse_xsim(resp)
    assert sim["state"] == "UICC initialization OK"
    assert "cause" not in sim  # cause omitted when zero

@pytest.mark.unit
def test_parse_xsim_with_cause() -> None:
    """Verify parse_xsim correctly parses a SIM response with a non-zero cause."""
    resp = "%XSIM: 0,1"
    sim = AtParser.parse_xsim(resp)
    assert sim["state"] == "UICC not initialized"
    assert sim["cause"] == "PIN required"

@pytest.mark.unit
@pytest.mark.parametrize(
    "resp,expected",
    [
        ("+CEREG: 0,1", "Registered, home network"),
        ("+CEREG: 0,5", "Registered, roaming"),
        ("+CEREG: 0,0", "Not registered"),
        ("+CEREG: 0,3", "Registration denied"),
    ],
)
def test_parse_cereg(resp: str, expected: str) -> None:
    """Verify parse_cereg returns correct network registration status."""
    status = AtParser.parse_cereg(resp)
    assert status == expected

@pytest.mark.unit
def test_parse_cesq_known_values() -> None:
    """Verify parse_cesq converts raw RSRP/RSRQ values to dBm/dB."""
    resp = "+CESQ: 70,3,17,2,10,56"
    kpi = AtParser.parse_cesq(resp)

    # Check conversion formula
    assert kpi["RSRP_dBm"] == 56 - 141
    assert kpi["RSRQ_dB"] == (10 - 40) / 2