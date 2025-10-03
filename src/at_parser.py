import re
from mappings import UICC_STATES, CAUSES, CEREG_CODES

class AtParser:
    """Parser for modem AT responses."""

    @staticmethod
    def parse_xsim(resp: str) -> dict | None:
        """Parse %XSIM response into a dictionary with UICC state and optional cause."""

        # Format: %XSIM: <state>[,<cause>]
        pattern = r"%XSIM:\s(\d)(?:,(\d+))?" # (?: re) Groups regular expressions without remembering matched text.
        match = re.search(pattern, resp)
        if not match:
            return None

        state = int(match.group(1))
        cause = int(match.group(2)) if match.group(2) else 0

        result = {"state": UICC_STATES.get(state, f"Unknown({state})")}
        if cause != 0:
            result["cause"] = CAUSES.get(cause, f"Unknown({cause})")
        return result

    @staticmethod
    def parse_cereg(resp: str) -> str | None:
        """Parse +CEREG response to human-readable registration status."""

        # Format: +CEREG: <n>,<stat>[,[<tac>],[<ci>],[<AcT>]
        pattern = r"\+CEREG:\s\d,(\d+)"
        match = re.search(pattern, resp)
        if not match:
            return None
        code = int(match.group(1))
        return CEREG_CODES.get(code, f"Unknown({code})")

    @staticmethod
    def parse_cesq(resp: str) -> dict:
        """Parse +CESQ response and normalize RSRP/RSRQ."""

        # Format: +CESQ: <rxlev>,<ber>,<rscp>,<ecno>,<rsrq>,<rsrp>
        pattern = r"\+CESQ:\s\d+,\d+,\d+,\d+,(\d+),(\d+)"
        match = re.search(pattern, resp)
        if not match:
            return {}

        rsrq_raw, rsrp_raw = map(int, match.groups())

        # Normalize KPIs
        rsrp_dBm = rsrp_raw - 141 if rsrp_raw != 255 else None
        rsrq_dB = (rsrq_raw - 40) / 2 if rsrq_raw != 255 else None

        return {
            "RSRP_dBm": rsrp_dBm,
            "RSRQ_dB": rsrq_dB
        }
