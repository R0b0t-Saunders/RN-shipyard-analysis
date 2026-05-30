# RN Shipyard Analysis

A project analyzing synthetic Royal Navy warship construction data across historical dockyards (1700–2020).

## Overview

This project generates synthetic data for warship construction across nine Royal Navy dockyards and visualizes trends over time.

### Dockyards Analyzed
- Portsmouth
- Chatham
- Deptford
- Woolwich
- Sheerness
- Plymouth
- Pembroke
- Belfast
- Clyde

## Features

- **Data Generation**: Creates synthetic warship construction data across 33 decades
- **Visualization**: Line plot showing construction trends by dockyard
- **Automation**: Runs automatically via GitHub Actions and saves plots as artifacts

## Running Locally

```bash
pip install -r requirements.txt
python shipyard_analysis.py
```

## GitHub Actions

This project includes a workflow that:
1. Runs the analysis script
2. Generates and saves the visualization plot
3. Stores the output as an artifact

### How to Run

1. Go to the **Actions** tab in your repository
2. Click **Run Shipyard Analysis** workflow on the left
3. Click **Run workflow** (blue button)
4. Wait for it to complete (usually 1-2 minutes)
5. Download the plot from the **Artifacts** section

Artifacts are available in the **Actions** tab of this repository.
