# Colab notebooks

Session 1 all-station revision: [open the revised Colab draft](https://colab.research.google.com/drive/1EQzlBfqcajFUZI_1B5u7xzcV0nebvjx-) and [its all-station JSON](https://drive.google.com/file/d/1_-G6RS5OdkRII5POMlnYxl-cq3CLJMEe/view). This replaces the individual-station input for this draft; the earlier notebook and presentation QR remain unchanged. Sangley Point's multiple total records are flagged for review and rainfall provenance is not verified.

Latest Session 1 draft: [open the first-total revision](https://colab.research.google.com/drive/1T_ffTgb-MEwO5KXRYFDJ3aHBpeTqdNrN). It plots the first returned total when multiple records exist and identifies that case for review.

These are draft, editable notebooks for the three lecture sessions. Open a notebook in Google Colab, choose **File > Save a copy in Drive**, and run the cells in order. Each participant should work in their own copy. Each notebook loads its input automatically from Google Drive. If the runtime resets, rerun the cells. Internet access is required.

| Notebook | Topic | Data input |
| --- | --- | --- |
| `01_graphical.ipynb` | Time series, rainfall bars, scatter plots and a station monitoring figure | Individual SYNOP API response for 9 November 2025 UTC |
| `02_station_maps.ipynb` | Cartopy station maps and a Folium interactive map | `synop_v2` section of the shared JSON |
| `03_isohyetal_rbf.ipynb` | Quality checks and a linear RBF rainfall surface | `isohyetal` section of the same shared JSON, after review |

The refreshed shared input is `../datasets/sycoder_lecture_observations_uwan_refresh_20261129_151332.json`. It contains a real 20 November 2026 Sycoder SYNOP response used by Session 2, plus unreviewed candidate SYNOP and ETSD rainfall observations for the significant Super Typhoon Uwan (Fung-wong) event in November 2025. The two dates are in the same file because the 2025 SYNOP response did not contain relative humidity values. The original API responses are preserved separately under the ignored `../datasets/source_responses/` folder.

Session 1 loads [the Science Garden all-parameter response](https://drive.google.com/file/d/1SC7eT5VOpNIsOl7XMrBwxOGOk2OceiR-/view), shared as Anyone with the link / Viewer. The rolling 24-hour query ends at 10 November 2025 00 UTC and omits the parameter filter. It includes one rainfall record labeled `total`, but no populated relative humidity, so the humidity scatter exercise needs a suitable response. Check rainfall provenance before operational use. The optional live API example requires a runtime that can reach the internal Sycoder server; a Google-hosted Colab runtime normally cannot.

Session 3 intentionally stops before interpolation: the candidate SYNOP/AWS common time window, ETSD station-type classification and data quality are not yet approved. Its 26 AWS candidates each have 24 non-null hourly reports, retained in the JSON for audit, but this alone does not prove source classification or comparability. Do not mark `quality_reviewed`, `coverage_verified`, or `classification_verified` true without that review.

Each notebook includes an **optional CSV export** for Excel. The isohyetal CSV is labeled unreviewed and retains its review flags; exporting it does not authorize interpolation. In Excel, import station IDs as text to preserve leading zeros.

The Sessions 2–3 package is shared as Anyone with the link / Viewer: https://drive.google.com/file/d/1fsI1ak2xcyS3WYfpPUYV19557cUidRaz/view. Its direct download was checked against the local source by SHA-256. Sessions 1 and 2 have shared Colab copies; Session 3 upload and fresh-runtime execution remain to be verified. The public file contains unreviewed rainfall candidates; the notebook review gate remains in force.
