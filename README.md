# Greenhouse Gas Emissions Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Log everyday activities and total their CO2e emissions by category.

## Features

- 8 activities across Transport, Energy, Waste and Food
- Standard kg CO2e emission factors per activity
- Per-entry log, totals by category and grand total
- Biggest-single-source finder
- Built-in demo with a sample week of activities

## How to Run

```bash
python3 greenhouse_gas_emissions_tracker.py
```

Try the built-in demo (no input needed):

```bash
python3 greenhouse_gas_emissions_tracker.py --demo
```

## Example Output

```
Activity          Qty    kg CO2e
----------------------------------
drive             120      20.40
electricity        45      31.50
flight            500      75.00
beef              1.5      40.50
waste              10       4.50
----------------------------------
By category:
  Energy          31.50 kg
  Food            40.50 kg
  Transport       95.40 kg
  Waste            4.50 kg
TOTAL: 171.9 kg CO2e
Biggest single source: flight (75.0 kg)
```

## Author

**Shabd Vyas** — Junior AI Engineer

- Portfolio: [shabdvyas.in](https://shabdvyas.in)
- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
