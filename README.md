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
- **Visualization**: Dual plots showing construction trends and cumulative totals by dockyard
- **Automation**: Runs automatically via GitHub Actions and saves plots directly to the repository

## Latest Analysis Plot

![Shipyard Analysis](outputs/shipyard_analysis.png)

**View the plot:** [outputs/shipyard_analysis.png](outputs/shipyard_analysis.png)

The visualization includes:
- **Left plot**: Ships built per decade by dockyard
- **Right plot**: Cumulative warship construction over time

## Running Locally

```bash
pip install -r requirements.txt
python shipyard_analysis.py
```

## GitHub Actions Workflow

This project includes automated analysis via GitHub Actions:

1. The workflow runs the analysis script
2. Generates both standard and cumulative visualizations
3. Commits the plot directly to the repository

### How to Run the Workflow

1. Go to the **Actions** tab in your repository
2. Click **Run Shipyard Analysis** workflow on the left
3. Click **Run workflow** (blue button)
4. Wait for it to complete (usually 1-2 minutes)
5. Refresh the repository page to see the updated plot

The latest plot will automatically appear in the `outputs/` folder.
