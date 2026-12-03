# CS475 — Final presentation

Open index.html directly in a browser, or open the folder in VS Code. Use Next/Back, section buttons or arrow keys. D3 is embedded for offline use. The five pairs of means are calculated from the included tract data and rounded to two decimals. The presentation uses fixed 0–100% scales and 500 ms D3 transitions. No map is displayed. For GitHub Pages, publish the folder root.

## Data and methods
The supplied archive includes 189 Jefferson County tract features, 241 park features, 147 trail features and a statewide historical marker CSV. The preparation script retains features intersecting the county (241 parks and 9 trails), and 64 Jefferson County markers within its boundary. Each tract is assigned counts of intersecting park and trail features, including boundary touches. Features may count in multiple tracts. Invalid geometries are repaired for intersection calculations. Health values and confidence limits are preserved from the joined GeoJSON. No population weighting or causal model is used. 140 tracts have at least one mapped feature and 49 do not. The five selected measures have numeric estimates for all 189 tracts. The original archive is not required to run the site; to regenerate the data, install Shapely 2 and run `python prepare.py PATH_TO_EXTRACTED_ORIGINAL_FOLDER`.

## Sources
- Supplied `jefferson_county_tracts_health_2023.geojson` and `jefferson_county_tract_health_all_2023.csv`: fields are consistent with CDC PLACES tract crude prevalence estimates; verify exact release at https://www.cdc.gov/places/ before submission.
- Supplied 2023 TIGER/Line Alabama tract boundaries: https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.html
- Supplied `parks.geojson`, `trails.geojson`, and `Historical_Markers_Program_view_-4117366503162452602.csv`: original download URLs and collection dates were not included; confirm with your original source before submitting. Coverage may be incomplete.
- D3.js v3, https://d3js.org/ (BSD license).
- AI disclosure: ChatGPT assisted with data preparation, code, analysis and report drafting. Review course policy and personalize the reflection.



Updated presentation: 0-100% axis, approximate per-100-adult interpretations, and clearer explanation of equally weighted neighborhood averages. Data unchanged.

The introduction includes an illustrative three-neighborhood average and rounded 100-dot grids. These are not actual survey counts.
