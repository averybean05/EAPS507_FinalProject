# Spatial Distribution of Earthquake Depth and Magnitude in the Cascadia Subduction Zone (2000–2025)

**Avery Brooks**  
EAPS 507 – Final Project  
Purdue University  
December 14, 2026

## Project Overview

This project investigates spatial variations in earthquake depth and magnitude throughout the Cascadia region using Python and xarray. I chose this topic because of my previous research involving seismic data from the Cascadia region.

## Research Question

How do earthquake depth and magnitude vary spatially throughout the Cascadia subduction zone between 2000 and 2025?

## Data Source

United States Geological Survey (USGS) Earthquake Catalog

https://earthquake.usgs.gov/earthquakes/search/

- Time period: January 1, 2000 to December 31, 2025
- Latitude: 40°N to 51°N
- Longitude: 130°W to 121°W
- Minimum magnitude: 3.0
- Total earthquakes: 4,705

## Methodology

- Data inspection and validation using Pandas
- Multidimensional data analysis using xarray
- Spatial analysis using 1° by 1° geographic grid cells
- Scientific visualization using Matplotlib
- Development and testing of reusable Python functions
- Sensitivity analysis of earthquake depths

## Repository Structure

- `data/`: Earthquake dataset and documentation
- `notebooks/`: Final analysis notebook
- `src/`: Reusable Python functions
- `tests/`: Python function tests
- `figures/`: Three scientific figures
- `requirements.txt`: Required Python packages

## How to Run

1. Download or clone this repository.
2. Open a terminal in the main project folder.
3. Install the required packages using `pip install -r requirements.txt`.
4. Launch Jupyter Notebook using `jupyter notebook`.
5. Open `notebooks/final_analysis.ipynb`.
6. Run all cells in order.

To run the function tests separately, use `python tests/test_analysis_tools.py` from the main project folder.

## Main Findings

- Earthquake depth varies spatially across the Cascadia region.
- Several central and inland regions contain greater average earthquake depths.
- The scatterplot does not indicate a strong linear relationship between earthquake depth and magnitude.
- Approximately 53.8% of earthquakes were recorded at exactly 10 km depth.
- Excluding these earthquakes increased the mean depth from 11.56 km to 13.37 km.
- All four function tests passed successfully.

## Limitations

Fixed earthquake depths, earthquake location uncertainties, geographic grid size, and small sample sizes may influence the results. The rectangular study area also includes earthquakes that may not be directly associated with subduction.

## Acknowledgments

Earthquake data were provided by the United States Geological Survey. This project was completed as part of EAPS 507 at Purdue University.
