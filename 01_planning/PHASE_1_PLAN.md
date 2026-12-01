# Phase 1: planning drafts

This is a proposed teaching and data plan, not evidence that any data exist or are authorized. See `LECTURE_PLAN.md` for the authoritative brief and `TASKS.md` for decisions and progress.

## Proposed data contract

Confirm names and types against the actual approved source before implementation. Keep a data dictionary with source, permission, station identity and coordinates, time zone, reporting cadence, missing-value conventions and quality checks.

| Dataset | Proposed fields | Required checks |
| --- | --- | --- |
| Historical station | datetime; temperature (°C); relative_humidity (%); pressure (hPa, specify station or sea level); rainfall (mm, specify accumulation interval); optional wind_speed (m/s), wind_direction (degrees); station identity and coordinates in metadata | Proposed five-year period 2021–2025, subject to availability; assess coverage and consistency; preserve missing values; derive complete monthly totals only from non-overlapping rainfall intervals and flag incomplete months. Label averages by period, not official normals. |
| Nationwide snapshot | station_id, station_name, latitude, longitude, datetime, temperature, relative_humidity, pressure, rainfall | Decimal degrees WGS84; one observation time or explicitly comparable reporting period; specify units and common rainfall interval; validate coordinates and values; distinguish unavailable observations from zero. |

Select station and snapshot only after permission and completeness review. If synthetic examples are agreed, identify them prominently in files, figures and teaching materials; never infer real values. Boundary source and Colab accessibility require verification.

### Sycoder source investigation (local repository)

The user identified Sycoder as an authorized SYNOP source. Its source defines `GET /api/v2/synop`: `granularity=hour` requests an exact UTC observation; `granularity=day` requests a UTC day. Filters include `datetime_utc`, `station_numbers`, and selected `parameter` values. The response contains station-number-keyed observation buckets, station name and coordinates, `dry_bulb`, `relative_humidity`, distinct station pressure and MSLP, and rainfall rows. The source represents rainfall trace separately from numerical values and preserves its `value_type`; rainfall accumulation periods must be confirmed before selecting or aggregating values. Decimal measurements may arrive as strings or null. Do not treat the separate `temperature` relation as necessarily instantaneous dry-bulb temperature.

A five-year API history would require roughly one daily request per day, so assess operational impact and rate limits before retrieval. The existing `synop:export` command supports a date range and station filter, but its current output does not include relative humidity and its rainfall rows have specific closing-time behavior. Compare the export and API against the required data contract and source conventions before choosing an extraction method; do not run a bulk export or overwrite an existing file. A single-hour API query is a candidate for the nationwide snapshot. Confirm coordinate reference, station completeness, trace treatment, and the common rainfall interval against the source data and metadata.

The user states that Sycoder is inaccessible from Google Colab. Prepare the selected API data as JSON separately, then prompt each learner to upload the supplied file in Colab; parse the uploaded data into the notebook's analysis tables. Preserve the API response's observation times, station metadata, missing values and rainfall trace information. Decide whether historical observations and the nationwide snapshot require separate files after validating the extraction and payload size. The setup notebook should explain that uploads are temporary and must be repeated in a fresh runtime. Keep a stable approved copy so examples are reproducible.

For the RBF example, the user selected Sycoder SYNOP and AWS rainfall and asked us to choose an event after checking coverage. The repository's daily raingauge endpoint may include AWS and ARG records; verify source metadata and retain only the requested AWS source unless the user expands scope. Verify that both sources refer to the same accumulation window and that totals are complete before combining them. As of 26 November 2026, API connectivity attempts from this Mac returned no HTTP response; no event or live observations have been verified.

On the later user-requested retry, the VPN was connected and Sycoder responded. A bounded aggregate screening for 18 November 2026 found 61 SYNOP total records and 37 HMD sites with non-null observations at all 24 expected hourly timestamps (18 November 01:00–19 November 00:00 UTC). This is a candidate, not a selected event: AWS/ARG identity, equivalence to the SYNOP accumulation period, trace treatment, quality and training-distribution permission remain unverified. ETSD returned no hourly rows in this bounded check. A multi-date comparison encountered HTTP 429; honor Retry-After and avoid unnecessary load. Only aggregate counts were returned to the session; no raw observations were saved in the project.

**AWS completeness finding from source and tests:** `AwsObservedDataController::daily` builds each three-hour slot by summing the hourly values that are present, and then sums the available slots into `total_24h`. Its response does not include an hourly contributor count. The feature test demonstrates a `total_24h` with only three slots, including a slot with one contributing hour. Even eight slots would not establish that every hourly report is present. Inspect hourly observations, expected timestamps and duplicate/source identities before accepting a station-day as complete; confirm the time window and source classification against the live contract. The controller also groups the final daily response by `site_id`, so check for cross-source ID collisions before relying on merged totals. These are local-source findings, not verified live behavior.

**SYNOP date-label evidence:** The local `synop:export` code and `SynopCsvTimelineTest` place a stored SYNOP `total` at date D 00:00 UTC on the closing row for D+1 00:00 UTC. The candidate legacy API response contains 61 such totals stored at 18 November 00 UTC; the local export convention therefore suggests a closing time of 19 November 00 UTC. The daily raingauge endpoint documents an 18 November 01–19 November 00 UTC hourly reporting sequence. This evidence supports a possible common daily window, but operational observation conventions, the live implementation and all source records must be checked before treating the totals as equivalent.

### High-rainfall candidate: UWAN, November 2025

On the user's request for a stronger rainfall example, compare 3 November (TINO) and 8–10 November 2025 (UWAN). Aggregate Sycoder screenings found 13 of 61 returned SYNOP totals at or above 100 mm on 9 November, compared with 7 on 3 November, 5 on 8 November and 1 on 10 November. The combined AWS/ARG daily summaries returned 21 totals at or above 100 mm on 9 November; daily totals are provisional and can be incomplete. A separate check of the 9 November 01 UTC–10 November 00 UTC hourly timestamps found 10 complete HMD site-days and 34 complete ETSD site-days, each with valid coordinates in a broad Philippines bounding box. Seven of those complete site-days (one HMD, six ETSD) total at least 100 mm; ETSD metadata reported 26 complete site-days with station-type code `1` and eight with `2`. These are source counts, not a confirmed AWS-only set, quality-controlled dataset, or evidence of geographic representativeness.

PAGASA's [preliminary UWAN report](https://pubfiles.pagasa.dost.gov.ph/pagasaweb/files/tamss/weather/tcprelimsummary/PAGASA_Prelim_2025_UWAN.pdf) reports severe 24-hour rainfall during 8–10 November. A bounded cross-check found the PAGASA-reported Baguio 10 November 266.0 mm value under Sycoder's 10 November legacy date, not its 9 November date. This supports the event selection but shows that report dates must not be equated automatically with Sycoder's export closing-time convention. Establish exact source window semantics and source classification before merging. The user has not yet confirmed distribution permission for the observation files or derivative map.

At the user's request, the unmodified `Isohyetal_new.py` generated two local RBF pilot images for 9 November using `--source synop,aws-arg --mode 24hourly --interpolation rbf --no-transfer`. Its QC reports 214 input rows, 183 interpolation points and four conflict clusters. The pilot includes the combined AWS/ARG source; its daily totals may be incomplete, trace values are treated as zero for interpolation, negative RBF predictions are clipped and the script's conflict policy is applied. The images passed PNG integrity/dimension checks, but have not been visually inspected in model context or validated for scientific use. They and the accompanying QC stay in the ignored local datasets directory; permissions for distributing the data or resulting map remain open.

The API host, live version, data coverage, exact JSON packaging and permission to distribute selected observations and show them in video are not yet verified. Repository tests describe expected behavior, not live production evidence. Do not place credentials in notebooks or teaching materials.

## Chapter and slide outline

### Proposed current-session pacing

This planning allocation assumes the previously scheduled 14:30–14:45 break is retained. It is provisional until the practical exercises and recorded demonstrations are rehearsed.

| Session | Theory | Recorded coding | Independent practice | Total instruction |
| --- | ---: | ---: | ---: | ---: |
| 1. Graphical visualization | 36 min | 14 min | 70 min | 120 min |
| 2. Station maps | 33 min | 12 min | 60 min | 105 min |
| 3. Isohyetal visualization | 66 min | 24 min | 135 min | 225 min |
| **Total** | **135 min** | **50 min** | **265 min** | **450 min** |

Recorded instruction is 185 minutes. Recorded coding plus independent practice is 315 minutes, meeting the proposed 30% theory / 70% practical split. Practice checkpoints in the draft decks partition the independent times; their actual duration remains untested.

The user selected three sessions: graphical visualization (08:00–10:00), station maps with Folium (10:15–12:00), and isohyetal visualization (13:00–17:00). The 14:30–14:45 afternoon break is provisionally retained. The tables below are **historical chapter, pacing and practice drafts awaiting reordering and reallocation**; their session labels and durations are not the current schedule. See `LECTURE_PLAN.md`. The prior proposal for a standalone Folium session is superseded; Folium belongs with station maps. RBF grid generation is approved for the Sycoder SYNOP and AWS rainfall example; external gridded datasets remain on hold.

| Session | Chapter | Minutes | Teaching focus and expected visual |
| --- | --- | ---: | --- |
| 1 | 01 Introduction | 5 | Objectives, schedule and self-paced practice |
| 1 | 02 Choosing a visualization | 10 | Meteorological question, variable and chart choice |
| 1 | 03 Matplotlib Figure, Axes and Axis | 10 | Anatomy of a labeled observation plot |
| 1 | 04 Line and rainfall bar plots | 15 | Station time series and accumulation-aware rainfall bars |
| 1 | 05 Scatter and multiple variables | 10 | Relationships, units and interpretation |
| 1 | 06 Subplots, annotations and styling | 10 | Four-panel temperature, humidity, pressure and rainfall monitoring figure |
| 2 | 07 Rainfall observations and isohyetal maps | 5 | Distinguish observed stations from estimated surfaces; introduce the meteorological question |
| 2 | 08 Station data, rainfall periods and quality | 10 | Inspect uploaded JSON, reporting period, units, coverage, missing values and trace policy |
| 2 | 09 Coordinates and RBF interpolation | 10 | Explain projected distances, station influence and station coverage |
| 2 | 10 Build and style an isohyetal map | 15 | Progressively build a grid and map with station observations, boundaries, colors and source |
| 2 | 11 Interpret limitations and export | 5 | Interpret estimates and uncertainty; label the accumulation period and export |
| 3 | 12 Geospatial data | 10 | Station coordinates and geographic context |
| 3 | 13 CRS and projections | 10 | Data CRS versus display projection |
| 3 | 14 Philippine basemap | 10 | Cartopy basemap and boundaries |
| 3 | 15 Nationwide stations | 10 | Station points and labels |
| 3 | 16 Observed temperature and rainfall | 15 | Separate point maps with valid observations and common time/interval |
| 3 | 17 Styling and export | 10 | Colorbars, units, source, time and legible map export |
| 3 | 18 Folium bonus | 7 | Interactive station map with clickable names and rainfall observations |
| 3 | 19 Closing | 3 | Recap and next steps |

Recorded totals: 60 + 45 + 75 = 180 minutes. Each session additionally has 60 minutes independent practice. The provisional target remains 108 minutes theory, 72 minutes recorded coding and 180 minutes independent coding; verify the revised split during scripting and rehearsal.

### Historical isohyetal scope and approval gate

The isohyetal topic replaces the earlier statistical and climatological material and is now Session 3. Its isohyetal workflow is planned around SYNOP rainfall JSON and the RBF technique available in `Isohyetal_new.py`; it requires a generated grid and spatial interpolation. The user approved RBF grid generation using Sycoder SYNOP and AWS rainfall; confirm source compatibility and permissions first. The rainfall period, station coverage, trace policy and data distribution permission remain open. Session 2 now introduces station maps and the necessary coordinate and map concepts before the isohyetal session.

### Draft recorded pacing

Theory includes meteorological interpretation and visual communication; only time actually spent demonstrating code counts as recorded coding. These estimates are planning targets to check during scripting and rehearsal.

| Chapter | Theory (min) | Recorded coding (min) |
| --- | ---: | ---: |
| 01 Introduction | 5 | 0 |
| 02 Choosing a visualization | 8 | 2 |
| 03 Figure, Axes and Axis | 6 | 4 |
| 04 Line and rainfall bar plots | 7 | 8 |
| 05 Scatter and multiple variables | 5 | 5 |
| 06 Subplots and styling | 5 | 5 |
| **Session 1** | **36** | **24** |
| 07 Rainfall observations and isohyetal maps | 4 | 1 |
| 08 Station data, rainfall periods and quality | 6 | 4 |
| 09 Coordinates and RBF interpolation | 6 | 4 |
| 10 Build and style an isohyetal map | 8 | 7 |
| 11 Interpret limitations and export | 3 | 2 |
| **Session 2** | **27** | **18** |
| 12 Geospatial data | 8 | 2 |
| 13 CRS and projections | 7 | 3 |
| 14 Philippine basemap | 6 | 4 |
| 15 Nationwide stations | 5 | 5 |
| 16 Observed temperature and rainfall | 8 | 7 |
| 17 Styling and export | 5 | 5 |
| 18 Folium bonus | 4 | 3 |
| 19 Closing | 2 | 1 |
| **Session 3** | **45** | **30** |
| **Total** | **108** | **72** |

## Notebook and exercise plan

| Notebook | Content and ungraded practice |
| --- | --- |
| `00_setup.ipynb` | Colab setup, dependency check, learner upload of the separately prepared API JSON and metadata orientation; test in a fresh runtime. |
| `01_graphical.ipynb` | Line, bar and scatter charts; participant builds and styles the four-panel station monitoring figure. |
| `02_isohyetal.ipynb` | Proposed progressive rainfall-station and RBF isohyetal workflow, using the approved RBF grid scope; use uploaded JSON and distinguish estimates from observations. |
| `03_geospatial.ipynb` | CRS, Cartopy basemap, station locations and observed temperature/rainfall point maps; add source, time, units, colorbars and geographic context. |
| `04_folium_bonus.ipynb` | Brief interactive station map with popups for station name and rainfall observations, consistent with the 7-minute bonus. |

For each session, develop timed independent exercises with explicit pause instructions, a reference solution and interpretation prompts; durations remain to be allocated for the new schedule. Validate setup, data paths, boundary downloads/cache, all outputs and reproducibility in a fresh Colab runtime before Phase 1 sign-off. The notebooks, slide deck, datasets and solutions are not yet built.

## Draft independent practice

These ungraded activities use the supplied JSON, with missing observations left missing. Times are estimates, including setup and interpretation. Learners pause the video and resume at the next chapter after completing the indicated activity; the recordings must not fill these practice periods.

### Session 1 — graphical visualization (60 minutes)

| Pause after | Activity | Minutes | Expected result |
| --- | --- | ---: | --- |
| 03 | Upload the historical file, inspect metadata and time coverage, and label a first temperature line plot. | 10 | A readable line plot with station, time basis and °C. |
| 04 | Select a period, plot temperature and compatible rainfall accumulations, and note missing values. | 15 | A line plot and rainfall bars labeled with the verified accumulation interval. |
| 05 | Compare temperature and relative humidity with a scatter plot; describe one pattern and one limitation. | 15 | A labeled scatter plot and a short interpretation without assuming causation. |
| 06 | Combine temperature, humidity, chosen pressure reference and rainfall into four panels; annotate and export. | 20 | An interpretable monitoring figure with source, units, period and rainfall interval. |

### Session 2 — isohyetal rainfall visualization (60 minutes, proposed)

This historical exercise is a plan only; RBF grid generation is approved, subject to suitable Sycoder SYNOP and AWS data.

| Pause after | Activity | Minutes | Expected result |
| --- | --- | ---: | --- |
| 08 | Upload the rainfall JSON; inspect station coordinates, reporting interval, units, missing values and trace handling. | 15 | A documented set of suitable station observations and known exclusions. |
| 09 | Inspect station coverage and explain why projected distances and station coverage matter to RBF. | 10 | A reasoned description of the method and coverage limitations. |
| 10 | Build the proposed RBF surface and map it alongside station observations and geographic boundaries. | 25 | A labeled estimated rainfall surface, contingent on suitable authorized data. |
| 11 | Export the figure and describe one uncertainty and how the map differs from direct observations. | 10 | A readable map with source, units, period and an interpretation limitation. |

### Session 3 — station-based geospatial visualization (60 minutes)

| Pause after | Activity | Minutes | Expected result |
| --- | --- | ---: | --- |
| 14 | Upload the snapshot, inspect coordinates and create a Philippine basemap with the correct data CRS. | 15 | Legible basemap and a description of data CRS versus display projection. |
| 15 | Plot valid station locations and label a small selection without obscuring the map. | 15 | Station point map and an explanation of excluded missing/invalid coordinates. |
| 16 | Make separate temperature and comparable rainfall point maps; interpret their coverage. | 20 | Two point maps with appropriate units, observation time and rainfall interval. |
| 17 | Improve colorbars, source and map context; export and review readability. | 10 | Exported maps with no implication of a continuous field. |

Folium is a brief recorded bonus rather than an additional required practice block. Reference solutions should show one defensible approach and interpretation, while allowing other scientifically sound choices.

### Uwan candidate review — 29 November 2026

The refreshed shared JSON is a candidate, not an approved RBF input. Sycoder's `RawSynopticData::getTotalRrValueAttribute` selects the `24rr` blueprint field, then falls back to `rr` or `0.0`; the listener stores a 00 UTC report's total against the previous date. The legacy rainfall API returns the first stored total without its raw provenance or period. The export convention places a stored 9 November total on the 10 November 00 UTC closing row, but this does not prove a full 24-hour accumulation for every station. Check raw messages and edited-record provenance and the operational observation convention before accepting totals.

The 26 retained ETSD code-1 candidates have one non-null value at each timestamp from 9 November 01 UTC through 10 November 00 UTC. Sycoder's daily endpoint describes these as hourly report slots, but instrument accumulation semantics still require confirmation. Its ETSD ingestion design explicitly leaves `station_type` as a code until a code table is confirmed; a mapping in a separate weather-station feature does not establish the raingauge code's meaning.

In this snapshot, SYNOP totals comprise 59 numeric, one trace and one missing. A four-main-hour comparison, with trace treated as zero only for that comparison, yields 55 within 0.8 mm, five above 0.8 mm and one incomplete; this does not prove the underlying window. There are six SYNOP–ETSD candidate pairs within 250 m, one differing by more than 10 mm (largest difference 26.9 mm); proximity alone does not prove identical stations. One SYNOP coordinate is outside a broad 4–22°N, 116–128°E screening box and needs individual investigation, not automatic exclusion. These counts are preliminary and do not establish instrument accuracy, identity, or attribution. Keep trace distinct from zero and keep the quality gate closed until a documented trace policy, station matching and source review are complete.
