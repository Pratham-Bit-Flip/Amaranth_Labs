# Amaranth Labs

A collection of digital hardware designs implemented using Python and the Amaranth HDL.

The objective of this repository is to explore Python-based RTL design, functional verification, simulation, and hardware synthesis.

## Implemented Designs

- AND Gate
- XOR Gate
- Basic Logic Gates (AND, OR, NOT, NAND, NOR, XOR, XNOR)

## Tools

- Python
- Amaranth HDL
- GTKWave
- Yosys

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run Simulation

```bash
python -m testbench.All_Gate_tb
```

## Project Structure

- `design/` — Hardware descriptions
- `testbench/` — Functional verification
- `waveforms/` — Generated simulation waveforms
- `netlist/` — Generated synthesis outputs

This repository will be progressively updated with combinational circuits, sequential circuits, FSMs, memory structures, and more advanced digital hardware designs.
