# Seasonal greenness or sustained clearing?

A single low NDVI value can follow a harvest or a cloud. This example uses two years of observations from three simulated land parcels to compare each observation with the same month a year earlier.

The farm has a sharp seasonal dip in both years. Only the forest parcel triggers a sustained decline. The cloudy parcel lacks enough comparable months.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python vegetation.py
python vegetation.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](vegetation.py) · [Tests](test_vegetation.py)

## How it works

Provide one monthly composite for each parcel. Scale red and near-infrared reflectance to 0 through 1 before export. Calculate NDVI as (NIR − red) / (NIR + red). Remove cloud and zero-denominator measurements. Compare matching months and require two consecutive declines of at least 0.20 for a sustained alert. Missing months break the sequence.

## Interpretation and limits

This exercise reflects agricultural expansion and vegetation monitoring work with Landsat, Sentinel and MODIS. Harmonize the sensors and check timing, field observations and land use before attributing change to clearing.

Author · Cedric Singa
