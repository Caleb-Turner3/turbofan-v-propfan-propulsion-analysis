# Turbofan vs Propfan Propulsion Analysis

## Overview
A study comparing the Rolls Royce Trent 1000 turbofan to the NASA SR-7L propfan from Mach 0.4-0.8.

## Methods
- Monte Carlo simulation across 50,000 flights.
- Random atmospheric conditions across each flight to stress test results.
- Breguet Range calculator to validate possible flight distances under the same conditions.

## Findings
Both simulations independently confirm the crossover of Propfan and Turbofan performance between Mach 0.6 and 0.7. The Propfan is more efficient at lower Mach speeds, while the Turbofan is superior at higher speeds. 

## Tools Used
- Python 3
- NumPy
- Matplotlib
