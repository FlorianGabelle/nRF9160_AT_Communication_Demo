# nRF9160 DK AT Communication Demo

## Overview

The purpose of this application is to demonstrate basic communication with the nRF9160 SiP running the [AT Client](https://docs.nordicsemi.com/bundle/ncs-3.0.0/page/nrf/samples/cellular/at_client/README.html) sample application from a computer using AT commands.

The workflow of the main application is as follows:

1. Enable full functionality of the modem.
2. Wait for SIM initialization.
3. Proceed with network registration.
4. Monitor signal quality KPIs (RSRP and RSRQ) for 20 seconds.
5. Display the collected KPI data in a graph at the end of the execution.

A few tests were created to demonstrate testing of the AT parser functions and testing of the device during the attach flow.

> Note:  
> The nRF9160 DK evaluation board `VCOM0` is connected to `COM10` (this should be adjusted in the main application and attach flow tests).  
> Ensure that the SIM card PIN code is disabled before running the application as the application does not handle the unlocking procedure.

## Instructions

Create and activate a Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate.bat
```

Install dependencies
```bash
pip install -r requirements.txt
```

Run the main application and the tests using the scripts in the .\scripts\ folder or using the following commands:
```bash
python src\main.py

set PYTHONPATH=src
pytest -m unit -v
pytest -m attach -v
```