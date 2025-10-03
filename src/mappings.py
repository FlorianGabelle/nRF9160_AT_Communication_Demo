UICC_STATES = {
    0: "UICC not initialized",
    1: "UICC initialization OK"
}

CAUSES = {
    1: "PIN required",
    2: "PIN2 required",
    3: "PUK required (PIN blocked)",
    4: "PUK2 required (PIN2 blocked)",
    5: "PUK blocked",
    6: "PUK2 blocked",
    7: "Device personalization blocked",
    8: "IMEI lock blocked",
    9: "USIM card failure",
    10: "USIM card changed",
    11: "USIM profile changed",
    12: "GNSS mode only (UICC not initialized)"
}

CEREG_CODES = {
    0: "Not registered",
    1: "Registered, home network",
    2: "Searching",
    3: "Registration denied",
    4: "Unknown",
    5: "Registered, roaming",
    90: "Not registered due to UICC failure"
}
