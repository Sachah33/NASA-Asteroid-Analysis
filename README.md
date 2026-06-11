# NASA Asteroid Data Analysis & Visualization Pipeline

## Overview
This repository features a localized Python data pipeline built to parse, filter, and extract statistical insights from a NASA Near-Earth Objects (NEO) dataset (nasa.csv). The project applies programmatic data-wrangling techniques and generates exploratory data visualizations.

---

## Pipeline Capabilities & Features

### 1. Data Cleaning & Masking
- Temporal Filtering: Parses and isolates high-priority asteroid entries with close approach dates extending from the year 2000 onward.
- Dimensionality Reduction: Drops structural tracking columns (Neo Reference ID, Orbiting Body, Equinox) to focus on critical scientific parameters.

### 2. Statistical Analysis Modalities
- Absolute Magnitude Inquiries: Programmatically targets maximum absolute magnitude points using vector index calculations.
- Proximity Metrics: Scans spatial tracking configurations (Miss Dist.(kilometers)) to accurately identify asteroids passing closest to Earth.
- Orbital Mapping: Tallies and maps localized data frequencies across active Orbit ID values.
- Volumetric Outlier Profiling: Identifies structural scale boundaries by filtering objects exceeding the global mean maximum diameter.

### 3. Exploratory Data Visualizations
- Average Diameter Size Distributions: Generates explicit 100-bin histogram evaluations.
- Minimum Orbit Intersections: Plots structural data frequencies across orbital intersection values.
- Hazardous Ratio Metrics: Renders comprehensive pie chart distributions separating safe and potentially hazardous objects.
- Kinematic Regressions: Applies a NumPy polyfit calculation to trace a linear regression line correlating Miss Distance vs Object Velocity (MPH).

---

## Technical Architecture
- Language: Python
- Key Libraries: Pandas, NumPy, Matplotlib
- Core Dataset Source: NASA Jet Propulsion Laboratory (JPL) Asteroid Data

---

## Quickstart Guide

### Environment Setup
Ensure you have the required engineering libraries installed on your host system:
pip install pandas matplotlib numpy

### Script Execution
Execute the core processing pipeline using Python 3:
python3 nasa_asteroid_ds.py

---

## Verification Lifecycle
To clean up any runtime caches or exported chart figures, standard directory maintenance can be performed via the terminal.
