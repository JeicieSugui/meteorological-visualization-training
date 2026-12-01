# Basic Visualization of Meteorological Data Using Python

**Master production plan and Codex handover | Version 6 | 25 November 2026**

**Project goal:** Produce a complete, self-paced meteorological visualization training experience across three Day 3 instructional sessions, with reproducible practical exercises and edited, captioned video deliverables. The recorded/practice split awaits detailed planning; the afternoon health break is retained as an assumption. This file is the single source of truth for all four production phases. Confirmed user decisions take precedence over recommendations; unresolved items must not be invented.

## 1. Training brief

- Date: Thursday, 3 December 2026 (Day 3), Philippine time.
- Expected impact: Develop the ability to communicate meteorological and climatological information through graphical and geospatial visualization using Python.
- Learning outcome: Generate appropriate graphical and geospatial visualizations and maps using Python.
- Audience: Mixed PAGASA personnel already familiar with Pandas and NumPy.
- Delivery: Prerecorded, self-paced; PowerPoint and Google Colab.
- Teaching approach: Meteorology-first, progressive coding from basic plots to informative figures; 30% theory and 70% practical (including recorded demonstrations).
- Language: Taglish narration and verbatim Taglish subtitles. English slides, notebook text and code comments are proposed.
- Assessment: No formal assessment; guided ungraded exercises.
- Design: Modern, minimalist, visualization-first PowerPoint.
- Recording: Mac, screen recording with webcam overlay.
- Dataset scope: Clean Sycoder SYNOP observations and AWS rainfall observations for the isohyetal RBF example; public data as useful (e.g., geographic boundaries). ERA5 and other external gridded data, NetCDF and Xarray teaching remain on hold.
- Exclude specialized charts (wind roses, wind barbs, Skew-T) and advanced preprocessing. RBF interpolation on a generated grid is authorized for the isohyetal lesson; other gridded topics remain on hold.
- Core tools: Matplotlib, Seaborn, Cartopy; supporting Pandas and NumPy; Folium for interactive mapping.

## 2. Day 3 schedule and learning allocation

The user selected three sessions. Times are Philippine time. The previously supplied 14:30–14:45 health break is provisionally retained within the afternoon session.

| Time | Activity | Duration |
| --- | --- | ---: |
| 08:00–10:00 | Session 1: graphical visualization | 120 min |
| 10:00–10:15 | Health break | 15 min |
| 10:15–12:00 | Session 2: station maps, including Folium | 105 min |
| 12:00–13:00 | Lunch | 60 min |
| 13:00–17:00 | Session 3: isohyetal rainfall visualization | 240 min elapsed |
| 14:30–14:45 | Health break within Session 3, provisionally retained | 15 min |

Assuming the afternoon break is retained, instructional time is 450 minutes: 120 + 105 + 225. The recording/practice split and chapter pacing have not been set for this schedule. Retain the 30% theory / 70% practical target unless the user changes it; do not count demonstrations as theory.

Working pacing proposal, subject to rehearsal: Session 1 targets 30–35 minutes recorded teaching and demonstrations, 70 minutes independent practice, and 15–20 minutes for setup, troubleshooting and reflection (120 minutes total). The theory/coding split within the recording is not yet set. The earlier Session 2 proposal is 33 minutes theory, 12 minutes recorded coding and 60 minutes practice; Session 3 is 66, 24 and 135 minutes. Recalculate the overall theory/practical allocation after rehearsal; retain the 30%/70% target. Detailed chapters and the afternoon break remain to be confirmed.

## 3. Recording chapters and expected outputs

**Previous chapter inventory:** the order, chapter durations and 180-minute recording total below are historical drafts. Reorder and reallocate them for the new three-session schedule; they do not yet fill the expanded afternoon session.

| ID | Chapter | Target min |
| --- | --- | ---: |
| 01 | Introduction and learning objectives | 5 |
| 02 | Choosing the right visualization | 10 |
| 03 | Matplotlib: Figure, Axes and Axis | 10 |
| 04 | Line plots and rainfall bar charts | 15 |
| 05 | Scatter plots and multiple variables | 10 |
| 06 | Subplots, annotations and figure styling | 10 |
| 07 | Rainfall observations and isohyetal maps | 5 |
| 08 | Station data, rainfall periods and quality | 10 |
| 09 | Coordinates and RBF interpolation | 10 |
| 10 | Build and style an isohyetal map | 15 |
| 11 | Interpret limitations and export | 5 |
| 12 | Introduction to geospatial data | 10 |
| 13 | CRS and map projections | 10 |
| 14 | Philippine basemap with Cartopy | 10 |
| 15 | Plotting nationwide SYNOP stations | 10 |
| 16 | Mapping observed temperature and rainfall | 15 |
| 17 | Map styling, colorbars, labels and export | 10 |
| 18 | Bonus: interactive station mapping with Folium | 7 |
| 19 | Summary and closing | 3 |
| Total | | 180 |

Session 1 output: station monitoring figure with reported minimum/maximum temperature and highest available gust above temperature and observed-rainfall panels. Rainfall accumulation duration remains unverified.

Session 1 baseline: use the all-station rolling-window Sycoder response ending 10 November 2025 00 UTC. Teach the hourly temperature line, reported Luzon maximum-temperature bars, and nationwide paired mean sea level pressure–wind scatter, followed by the two-panel station exercise. The optional direct API example requires a reachable internal runtime. Confirm reporting periods and rainfall provenance before operational use; rehearse the showcase and narration before recording.
Session 2 output: station location and observed temperature/rainfall point maps with correct CRS, observation time, units, source, colorbar and geographic context, plus interactive Folium station mapping. No implied continuous field.
Session 3 case study: the significant rainfall event associated with Super Typhoon Uwan (Fung-wong), November 2025; the common accumulation window is still under review.

Session 3 proposed output: an isohyetal map built from Sycoder SYNOP and AWS rainfall using RBF, with station observations, units, source, reporting period and limitations. Verify source compatibility, data permissions and coverage before generating it.

### Session 3 handoff: Rix Mape

- **Owner and deliverable:** Rix Mape follows this isohyetal lecture plan and prepares the Session 3 slides with a synchronized Taglish speaker script, demonstration cues and practice instructions for the user to record. English slides and notebook text remain the working convention.
- **Draft status:** The existing Session 3 slides and notebook are **NOT YET FINAL — Rix may edit**. Rix may revise them to align the lesson, script, activity and selected inputs; preserve earlier work when making revisions.
- **Selected data:** Use the user-specified file at https://drive.google.com/uc?export=download&id=1_-G6RS5OdkRII5POMlnYxl-cq3CLJMEe for this session. Its selection does not by itself establish rainfall suitability: inspect its schema and verify station metadata, units, accumulation period, completeness, source compatibility and distribution permissions before producing the final map. Existing unreviewed rainfall gates remain in force where applicable.
- **Selected source code:** Use `source/Isohyetal_v3.py` as the example reference. It implements RBF with a linear basis; it does not implement other interpolation methods. The slides should discuss other interpolation approaches as context, accurately distinguished from methods implemented in this file. Use RBF for the hands-on activity.
- **Recording and editing:** Rix delivers the slides and script to the user; the user records the session and passes the recording to Rix. They then complete the edit together, preserving originals and reviewing edit decisions and verbatim Taglish captions before final delivery.
- **Existing starting points:** `01_planning/slides/session_03_isohyetal_rbf_v6.pptx`, `01_planning/notebooks/03_isohyetal_rbf.ipynb`, and the Session 3 speaker-script draft. These have not yet been aligned to the newly selected data and source code.

Teaching pattern: explain the meteorological question → demonstrate minimal code → improve readability and meaning → participant modifies code → interpret result → export.

## 4. Dataset specification (proposed, not actual schema)

### `synop_station_historical.csv`

Five years of observations from one station, proposed 2021–2025. Choose station based on completeness, variable availability, consistency, metadata and authorized use. Science Garden or Mactan are candidates, not confirmed. Variables: datetime, temperature (°C), relative_humidity (%), pressure (hPa; distinguish station vs sea-level pressure), rainfall (mm with accumulation interval), optional wind_speed (m/s) and wind_direction (degrees). Include station identity and coordinate metadata. Specify time zone (UTC/PHT), cadence, missing-data policy and aggregation method. Do not sum overlapping rainfall accumulation periods. For monthly rainfall compare complete monthly totals, with incomplete months flagged. Do not equate sample averages to official normals.

### `synop_nationwide_snapshot.csv`

One shared observation time or clearly defined comparable reporting period. Columns: station_id, station_name, latitude, longitude (decimal degrees, WGS84), datetime, temperature, relative_humidity, pressure, rainfall (common accumulation interval). Map only valid observations. Label missing stations/data accurately; no zero-filling. Source boundary data may be public Natural Earth features accessed through Cartopy; prepare/cache and test in Colab before recording.

Data readiness: obtain permission to distribute real SYNOP data and show it in video; inspect actual schema and completeness; select station/time; prepare clean CSVs and data dictionary. Use clearly labeled synthetic examples if real data is not yet approved, and replace or retain with explicit labeling. Public gridded data is deferred, not canceled.

## 5. Unified Codex workspace and teaching materials

Use a single local project on the Mac. Codex is the proposed primary execution environment for content development and post-production; ChatGPT can continue supporting curriculum decisions and review. The following structure is a proposed implementation, not an existing workspace.

```text
meteorological-visualization-training/
  AGENTS.md                         # generate from this master plan
  LECTURE_PLAN.md                   # this file; authoritative reference
  TASKS.md                          # checklist, decisions and progress
  STYLE.md                          # derive slide, chart, map and video standards
  .gitignore
  01_planning/
    datasets/                      # approved CSVs, data dictionary, boundaries
    slides/                        # PowerPoint source and optional PDF handout
    notebooks/
      00_setup.ipynb
      01_graphical.ipynb
      02_isohyetal.ipynb
      03_geospatial.ipynb
      04_folium_bonus.ipynb
    solutions/                     # reference outputs and exercise solutions
  02_lecture_script/
    speaker_scripts/               # Taglish narration by chapter
    storyboards/                   # slide/code cues, screen actions, pacing
  03_recording/
    raw/                           # immutable original MKV files
    retakes/                       # alternate takes
  04_post_production/
    scripts/                       # Python/FFmpeg automation
    transcripts/                   # local, timestamped drafts and corrections
    edit_decisions/                # proposed and approved cuts
    subtitles/                     # reviewed verbatim Taglish SRTs
    previews/                      # rendered chapters and review proxies
    logs/                          # local manifests, validation reports
  05_final_output/
    session_01.mp4
    session_01.srt
    session_02.mp4
    session_02.srt
    session_03.mp4
    session_03.srt
    chapters.md
    README.md
```

Slides: use large figures, minimal text, consistent weather-variable colors, high contrast, explicit units, source/period, 16:9, webcam-safe area. Colab: clear install/setup cell, local or approved accessible dataset paths, reproducible code, exercises and solutions; test fresh runtime. Use consistent data and plot outputs in slides and notebooks. Provide explicit pause-and-practice instructions; do not fill independent practice time with video. Keep slides and notebooks in English unless revised by the user.

## 6. Mac recording setup (recommended, pending test)

MacBook Pro M2/8 GB if still the recording device. Use OBS Studio Apple Silicon build; Google Colab offloads code execution to remote runtime. PowerPoint and browser; quit unnecessary apps. OBS settings: 1920x1080 canvas/output at 30 fps; Apple VT H.264 hardware encoder; MKV recording and remux to MP4; starting bitrate 8–10 Mbps if using bitrate control (adjust after readability test); 48 kHz AAC audio at 160–192 kbps; recording to local SSD; target at least 50 GB free for takes and editing (more if possible). Record one chapter at a time. Screen recording, microphone and camera permissions required. Enable Do Not Disturb, keep Mac plugged in, avoid confidential data/notifications, enlarge code text, position webcam away from code/legends and reserve space for subtitles. Test audio and video for 2–3 minutes before full recording.

OBS scenes: Slides + webcam; Colab + webcam; optional closing/title scene. Webcam overlay can be baked into screen recording to simplify editing; this prevents repositioning in post unless separate tracks are recorded.

## 7. Codex-powered video post-production

### 7.1 Roles and responsibilities

- Lecturer: records footage, reviews semantic edits, verifies scientific explanations and approves the final videos.
- Codex CLI: creates and runs local scripts, manages the workspace, proposes cuts, coordinates tools, checks outputs and records decisions. It is not itself a video encoder or a guaranteed audiovisual editor.
- OBS Studio: screen, webcam and microphone recording.
- FFmpeg / FFprobe: media inspection, audio analysis, cuts, filters, chapter assembly, subtitle muxing and rendering.
- Whisper.cpp: local multilingual automatic speech recognition; produce draft timestamped verbatim Taglish transcription, not English translation.
- Python: glue code, structured manifests, edit decision lists, subtitle processing and QA reports.
- iMovie: optional manual editing when programmatic cuts or visual adjustments are insufficient.

### 7.2 Mac installation and preflight

Assumes Homebrew and Codex CLI are already available or installed by the user. The following are suggested commands, not commands executed by ChatGPT. Check the actual installed versions and available options before scripting; do not assume CLI flags or hardware encoders are identical across releases.

```bash
brew install ffmpeg whisper.cpp
brew install --cask obs
codex --version
ffmpeg -version
ffprobe -version
whisper-cli --help
ffmpeg -hide_banner -encoders | grep videotoolbox
```

Download an approved multilingual Whisper model using the current whisper.cpp instructions. Start with `small` (not `small.en`) on the M2/8 GB Mac and benchmark a short Taglish clip before considering a larger model. Check available SSD space, power, macOS permissions, audio devices and OBS hardware encoder support. Avoid running heavy transcription/render jobs concurrently with recording. Use 1080p/30fps H.264 with AAC audio for delivery; choose encoding parameters after inspecting code readability and quality.

Reference documentation:
- Codex: https://developers.openai.com/codex/
- OBS: https://obsproject.com/kb/quick-start-guide/
- OBS macOS permissions: https://obsproject.com/kb/macos-permissions-guide
- OBS hardware encoding: https://obsproject.com/kb/hardware-encoding
- OBS recording formats: https://obsproject.com/kb/standard-recording-output-guide
- FFmpeg: https://ffmpeg.org/documentation.html
- Whisper.cpp: https://github.com/ggml-org/whisper.cpp
- iMovie: https://support.apple.com/guide/imovie/welcome/mac

### 7.3 Record with editing in mind

- Record one chapter per take; stop between topics. Suggested naming: `S01_C04_take01.mkv`, `S01_C04_take02.mkv`.
- Start with a short pause and clear chapter identification; leave a short pause at the end.
- If a mistake occurs, pause, then repeat the sentence or demonstration from a clean point. Keep a local note of retake time and what must be replaced.
- Maintain consistent slide/browser zoom, microphone placement, webcam location and volume. Keep subtitles and webcam clear of code, legends and map colorbars.
- Save a separate microphone track if useful and tested; retain the original combined recording. A baked-in webcam overlay cannot be moved independently in post.
- Verify each recording opens and has usable audio before moving on; back up originals. Never overwrite takes.

### 7.4 Per-chapter processing pipeline

| Stage | Operation | Output / checkpoint |
| --- | --- | --- |
| 1. Ingest | Inventory takes; inspect streams, duration, resolution, frame rate and audio with FFprobe; preserve originals | Media manifest and selected take |
| 2. Analyze | Local silence detection, audio levels, timestamped speech recognition and optional contact sheets | Draft transcript and candidate issues |
| 3. Propose edits | Identify setup/outro, repeated takes, prolonged waits, errors and excessive pauses | Proposed edit decision list (EDL) |
| 4. Human review | Review context, approve/reject or adjust cuts; keep intentional reading and coding pauses | Approved EDL |
| 5. Render preview | Apply approved cuts; normalize speech; add optional light noise reduction and simple titles | Chapter preview |
| 6. Caption | Transcribe final edited audio or accurately remap timestamps, then manually correct Taglish | Chapter SRT and reviewed transcript |
| 7. Assemble | Combine approved chapters into sessions with consistent stream settings, audio and titles; offset subtitle timestamps | Session MP4s, SRTs and chapter times |
| 8. Validate | Check decode errors, stream format, duration, sync, readability, captions and chapter transitions | QA report and human sign-off |

Never trim based only on silence. A silent Colab cell execution, chart-reading pause or on-screen explanation can contain essential visual content. Detecting duplicate takes and scientific errors is only partially automatable. Codex should flag uncertainties rather than silently make editorial decisions. Use frame-accurate re-encoding where necessary; do not assume stream-copy cuts are frame accurate. Keep intermediate renders separate from originals. Generate subtitles after edits or explicitly recompute their timestamps against the edited timeline.

### 7.5 Edit decision list (EDL)

Use a machine-readable JSON or CSV manifest per chapter with source filename, start/end timestamps in seconds, reason, action, approval status and optional review notes. Validate timestamps, prevent overlapping contradictory edits, and require explicit approval before destructive timeline changes. A separate generated keep-range list may be used for FFmpeg execution. These examples are fictional, not findings from actual recordings:

| Source | Start | End | Reason | Proposed action | Status |
| --- | ---: | ---: | --- | --- | --- |
| S01_C04_take01.mkv | 0.0 | 5.0 | Setup | Remove | Pending |
| S01_C04_take01.mkv | 133.0 | 144.0 | Possible execution wait | Review/shorten | Pending |
| S01_C04_take01.mkv | 271.0 | 288.0 | Repeated explanation | Review | Pending |
| S01_C04_take01.mkv | 432.0 | 438.0 | Intentional teaching pause | Keep | Pending |

### 7.6 Subtitle and audio standards

- Verbatim Taglish, not translation. Preserve actual code-switching and spoken content; correct recognition errors, capitalization, punctuation and spelling against the audio.
- Maintain a glossary of terms such as PAGASA, SYNOP, Matplotlib, Seaborn, Cartopy, NumPy, Pandas, Folium, CRS, latitude, longitude and station names.
- Use timestamped UTF-8 SRT, normally one or two readable lines per cue, with sensible line breaks and no unintended overlaps. Verify cues against final video; avoid captions covering charts, code or webcam.
- Keep a sidecar SRT per MP4. Embedded selectable subtitles and a burned-in copy are optional, pending user preference and playback requirements.
- Inspect audio levels, apply consistent loudness normalization and avoid clipping. A target such as -16 LUFS integrated and -1.5 dBTP is a proposed starting point, not a mandatory standard; test for intelligibility and consistent volume. Do not use aggressive denoising that distorts speech.

### 7.7 Proposed reusable local Python CLI

Codex should implement this only after a successful pilot. The commands below describe the desired interface; they are not an existing executable.

```bash
python 04_post_production/scripts/video.py analyze --all
python 04_post_production/scripts/video.py transcribe --all
python 04_post_production/scripts/video.py suggest-cuts --all
python 04_post_production/scripts/video.py preview --chapter 04
python 04_post_production/scripts/video.py render --all
python 04_post_production/scripts/video.py assemble --all
python 04_post_production/scripts/video.py validate --all
```

Implementation requirements: dry-run mode, explicit approved EDL requirement, non-destructive operation, no implicit uploads, resumable jobs, safe subprocess argument handling, predictable output paths, logs, input/output integrity checks, and clear failures. Use a small test fixture before processing real footage. Avoid unnecessary complexity if direct FFmpeg scripts are sufficient for the deadline.

### 7.8 Data protection and Codex execution boundaries

FFmpeg and whisper.cpp can process files locally, but Codex uses a remote AI service. Do not assume that anything inspected by Codex remains entirely local. Keep unauthorized SYNOP data, raw recordings, transcripts, private frames, credentials and personal information out of model-visible context and remote repositories. For sensitive inputs, run approved local scripts directly outside the agent and share only authorized, sanitized summaries. Confirm agency rules before any transfer to Colab, Codex, cloud storage or external services. Use approved data or clearly labeled synthetic samples. Exclude raw footage, generated media, restricted datasets, transcripts, credentials and model weights from version control; `.gitignore` is not itself an access-control boundary. Do not delete or overwrite originals; do not upload any media or data without authorization.

## 8. Four-stage implementation and deliverables

| Phase | Work | Completion gate | Status |
| --- | --- | --- | --- |
| 1. Lecture planning and development | Confirm syllabus, select data, create PowerPoint, prepare Colab notebooks and exercises | Data approved; all notebooks run in a fresh Colab runtime; slides and exercises aligned to the current schedule | Working scope established; materials not built |
| 2. Lecture scripting | Taglish speaker script, slide cues, live coding actions, expected results, exercise instructions and recording run sheets | Review timing and scientific accuracy; test script against slides and notebook outputs | Not started |
| 3. Recording | OBS pilot, record chapter takes, maintain backup and retake log | Verify all 19 intended chapters have usable audio/video; select best takes | Not started |
| 4. Post-production | Codex orchestrates FFmpeg and Whisper; propose/review edits, render, caption, assemble and validate | User approves edits, subtitles, visuals and final playback | Not started |

Proposed final package: three 1080p H.264/AAC MP4 session files, three matching Taglish SRTs, chapter timestamps, PowerPoint slides, Colab notebooks, approved sample datasets, solutions and a learner README. Three-session packaging is recommended, not explicitly finalized. A combined MP4 or burned-in captions are optional. Total recorded duration target is approximately 180 minutes, not a guaranteed exact runtime after edits.

## 9. Proposed target dates (not commitments)

| Date | Target |
| --- | --- |
| Nov 25 | Confirm working scope and identify datasets; initialize workspace |
| Nov 26–27 | Develop and test slides/notebooks |
| Nov 28 | Finish Taglish scripts and recording run sheets |
| Nov 29 | Test Mac recording, sample edit, subtitles and render workflow |
| Nov 30–Dec 1 | Record chapters; process completed chapters incrementally |
| Dec 2 | Complete post-production and QA |
| Dec 3 | Deliver training materials |

The timeline is tight. Prioritize reproducible materials and usable audio/captions over elaborate transitions or building a complex custom editor. Do not defer all editing until December 2. Actual execution is performed in the user's local environment; no background work or completed recordings are implied by this plan.

## 10. Codex handover instructions

### 10.1 First prompt: initialize the workspace

Place this file in the root of a new local project directory, open Terminal in that directory, and run `codex`. Paste:

```text
Read LECTURE_PLAN.md completely. Treat it as the authoritative project brief.
Our goal is to produce the full self-paced PAGASA training experience
through four phases: lecture planning/development, scripting, recording and
video post-production.

Initialize the proposed project structure and create AGENTS.md, TASKS.md,
STYLE.md and .gitignore derived from this master plan. Track confirmed decisions,
open questions, dependencies and acceptance criteria. Do not overwrite any
existing files or treat proposed choices as confirmed.

Inspect the local environment and report missing dependencies, but do not
install software or download large models without my approval. Do not read or
transfer restricted PAGASA data, raw recordings or private transcripts into
model context. Keep media processing local and preserve all originals.

Start Phase 1 with the dataset schema, slide outline and notebook plan. Do not
implement ERA5, NetCDF, Xarray or other gridded-data topics unless I explicitly
restore them. Ask focused questions only for essential missing decisions.
Do not invent real SYNOP data, station completeness or availability.
Update TASKS.md as work progresses. Verify deliverables before marking them done.
```

### 10.2 Persistent AGENTS.md rules (derive, do not need a separate download)

- Read this plan and TASKS.md before starting; retain decisions across sessions.
- Do not alter confirmed scope without user approval. Keep ERA5/gridded content on hold.
- Keep teaching meteorology-first and beginner-friendly for existing Pandas/NumPy users; use progressive coding, not a library API catalogue.
- Use approved data only; never label synthetic data as real. Verify units, time zones, rainfall accumulation periods, aggregation and map CRS.
- Keep slides minimal and visual; use English teaching material and Taglish speech. Preserve verbatim Taglish captions.
- Do not record, install software, upload data, overwrite originals, publish deliverables or apply unapproved semantic cuts without authorization.
- Test locally, document exact commands and failures, and never claim an artifact is completed until it exists and has passed the relevant checks.
- Update TASKS.md with completed work, blockers, changed decisions and next actions. Keep the master plan synchronized when the user changes scope.

### 10.3 Per-chapter post-production prompt

```text
Read AGENTS.md and LECTURE_PLAN.md. Process Chapter 04, using the selected take
from 03_recording/raw/.

First inspect media metadata using FFprobe and generate local analysis and a
verbatim Taglish transcript using Whisper.cpp, subject to data authorization.
Propose an edit decision list for my review. Flag repeated takes, suspected
mistakes and unnecessary pauses, but preserve coding demonstrations and
intentional pauses. Do not apply cuts before I approve the EDL.

After approval, render a 1080p preview using FFmpeg, normalize audio, generate
synchronized SRT subtitles from the edited timeline, and verify the output.
Report any issues that require manual review. Never modify or delete the source
recording. Do not send recordings, transcripts or private frames to external
services without authorization.
```

## 11. Acceptance checklists

### Teaching materials

- [ ] Station, date range and nationwide snapshot selected from authorized data.
- [ ] Data dictionary, units, time basis and rainfall accumulation intervals verified.
- [ ] PowerPoint deck and chapter outline match official session schedule.
- [ ] All notebooks execute in a fresh Colab session with approved data.
- [ ] Charts/maps show appropriate labels, source, units, dates, legends and color scales.
- [ ] Five-year averages are not mislabeled official normals; point maps do not imply continuous fields.
- [ ] Independent exercises and solutions are available, without graded assessment.

### Scripting and recording

- [ ] Taglish script, cues, timings and participant practice prompts reviewed.
- [ ] OBS test demonstrates readable code, no blocked labels, stable video and clear audio.
- [ ] Short local Whisper/FFmpeg pilot tested end-to-end before bulk recording.
- [ ] Each recorded chapter has a verified take and originals are backed up.

### Final post-production

- [ ] Edit decisions reviewed and approved; intentional teaching content retained.
- [ ] Final session videos decode without errors; audio/video sync checked.
- [ ] Audio consistent and clear; no clipping or unintended silence.
- [ ] Taglish subtitles manually reviewed, valid and synchronized; technical terms checked.
- [ ] Chapters start/end correctly; slides, maps and Colab code remain readable at normal playback size.
- [ ] Final file names, durations, subtitle pairs and chapter timestamps documented.
- [ ] User has reviewed the final files before release; distribution permissions confirmed.

## 12. Pending decisions and blockers

- Actual SYNOP historical and nationwide data, station selection, years, columns, observation cadence, rainfall period, coverage, and permission to distribute or process externally.
- The RBF grid for the authorized station-rainfall lesson is approved; ERA5 and other external gridded datasets remain on hold.
- Recording equipment, available disk space, macOS version, microphone/webcam quality, installed tool versions and test results.
- Final video packaging (three sessions recommended, not explicitly approved), subtitle burn-in preference and actual rendering/transcription capacity.
- Official visual identity/logo policy if applicable; slide count and detailed scripts not yet finalized.
- Codex video automation is proposed, not implemented or tested. Full Taglish accuracy and editorial quality require human review.

## 13. Decision history

- User requested one Sycoder JSON file for all three sessions and optional CSV export for learners using Excel. The shared package includes real SYNOP observations and unreviewed isohyetal candidates; its quality flags must not be bypassed.
- User requested editable Colab notebooks that learners can copy and specified a real Sycoder JSON file instead of a fictional SYNOP sample. Draft notebooks are in `01_planning/notebooks/`. The locally fetched 20 November 2026 UTC-day v2 response supports Sessions 1 and 2; the 9 November 2025 high-rainfall source and its isohyetal teaching dataset still need quality review.
- User approved the syllabus PDF and requested one PowerPoint lecture per session. In response to the grid-approval question, the user directed use of Sycoder API data including AWS for the RBF example. Source compatibility, periods, coverage and distribution permissions still require verification; external gridded datasets remain on hold.
- User revised the schedule to three sessions: graphical visualization, station maps, then isohyetal visualization from 13:00 to 17:00. The prior 14:30–14:45 health break is provisionally retained within the afternoon block; recorded/practice pacing is undecided.

- Proposed the fourth topic as interactive meteorological station mapping with Folium, including a practical map and interpretation of observations; detailed pacing remains open.
- User supplied four Day 3 instructional blocks, including 13:00–14:45 and a 14:30–14:45 break; their overlap and the fourth visualization topic need clarification. The earlier three-session and six-hour allocations are superseded for scheduling purposes.
- User selected RBF as the only interpolation method for the proposed isohyetal lesson; generated grids and interpolation still require explicit approval.
- User replaced Session 2 statistical and climatological visualization with a full isohyetal workflow based on `Isohyetal_new.py`, retaining the 45-minute recording and 60-minute independent practice allocation. Explicit approval of the generated grid is still needed before implementation; Session 3 retains station mapping and Folium.
- User replaced the proposed Plotly bonus with a seven-minute Folium bonus for interactive station mapping.
- User clarified the Colab data workflow: Sycoder is inaccessible from Google Colab, so prepare API JSON separately and have learners upload the file into the notebook. Select and validate the observations and confirm distribution permissions before sharing files.
- 25 November 2026: User identified the Sycoder API in `/Users/jeicie/Codes/sycoder-laravel` as a source of authorized SYNOP observations. Specific permissions for Colab, recording and learner distribution, the API environment, and the selected data remain to be confirmed.
- Round 1: mixed PAGASA personnel; Pandas/NumPy proficiency; self-paced prerecorded delivery; Google Colab; PAGASA and public datasets.
- Round 2: 30% theory / 70% practical; SYNOP; progressively built visualizations; Taglish; no formal assessment; public data recommendation delegated.
- Round 3: PowerPoint + Colab; one historical station and nationwide snapshot; basic charts/maps; ready-to-plot data; short Plotly bonus; official three-session schedule supplied.
- Round 4: five-year period; station based on data availability; ordinary ERA5 conditions provisionally selected, then gridded data placed on hold; minimalist slides; webcam overlay; verbatim Taglish subtitles; Mac recording.
- Latest decision: incorporate Codex CLI as the recommended local execution/orchestration environment, especially for post-production with FFmpeg, FFprobe, Whisper.cpp and Python. Consolidate into one Markdown handover file.

## Prior lecture baseline (29 November 2026)

The following records the baseline at that date; the 30 November Session 1 revision below supersedes its Session 1 instructions.

Session 1 content is locked at `01_planning/slides/session_01_graphical_colab_shared.pptx` and `01_planning/notebooks/01_graphical.ipynb`. Continue development with Session 2, using `01_planning/slides/session_02_station_maps_colab.pptx`, its Taglish speaker script and the shared viewer-access Colab notebook at https://colab.research.google.com/drive/1Uof8Gz6FZnm4UcPZaApjC6h2qzYfBLPG. The shared JSON is separate; authorization for learner distribution remains open. Session 1 lock does not imply rehearsal or complete visual review.

The user authorized public link access to the shared Sycoder JSON on 29 November 2026. Notebooks should load `sycoder_dataset.json` automatically from the link-shared Google Drive file; retain the unreviewed-rainfall gates. Update any slide or narration upload instructions to match before recording.


## Session 1 revision (30 November 2026)

The user reopened Session 1 and requested the individual 9 November 2025 SYNOP v2 response instead of the earlier packaged input for its data-loading demonstration. The approved file is link-shared on Google Drive and the Session 1 notebook loads it directly. Sessions 2–3 retain their prior package; this Session 1 request supersedes the earlier one-file plan for Session 1. The original calendar-day response lacked relative humidity and rainfall rows labeled `total`. The corrected rolling-window response below supersedes it; the humidity exercise still needs a suitable response before recording.

The reviewable revised deck is `01_planning/slides/session_01_graphical_revision_DRAFT.pptx`, with the showcase after the first four slides and actual Colab loading/request screenshots. It is a draft; inspect the recorded-size legibility, resolve the data-dependent exercises and rehearse before use. The direct API example is optional and requires a runtime with network access to Sycoder.


### Corrected Session 1 source query

User selected station 98430 and `rolling_24h` ending 2025-11-10 00:00 UTC, sorted ascending, with all parameters. The saved response has 24 observations, temperature, pressure, rainfall, and one rainfall `total` record. Relative humidity is null in all returned observations. The prior 9 November calendar-day response and slides showing its query are superseded for Session 1; keep the previous source files intact. Verify rainfall provenance and preserve the separate Session 3 quality gates.

### Session 1 all-station revision requested

The user requested the same rolling query without a station filter, a link-shared JSON for Colab, and a bar chart comparing reported totals for Science Garden, NAIA and Tanay, with selection using displayed station index numbers. The retrieved response includes 60 stations. Tanay returns two differing `total` records at the same timestamp, so the draft flags it for review instead of choosing or summing them. Rainfall provenance and the multiple totals require review. The data was uploaded, but link sharing and the updated Colab are not yet completed. See `TASKS.md` for verification and remaining work.

The user subsequently replaced Tanay with Sangley Point and approved trying dry-bulb versus wet-bulb for the scatter. Sangley also has two differing total records at the reporting time; the local draft flags that conflict. Complete sharing and Colab verification before treating the exercise as ready.

The revised all-station notebook is now available as a separate shared Colab draft at https://colab.research.google.com/drive/1EQzlBfqcajFUZI_1B5u7xzcV0nebvjx-. Its JSON is shared at https://drive.google.com/file/d/1_-G6RS5OdkRII5POMlnYxl-cq3CLJMEe/view. All notebook code cells ran in a fresh Colab runtime and saved outputs were cleared. Sangley's conflict and rainfall provenance remain unresolved; align the deck and narration before recording. The prior Colab link and deck QR do not point to this new draft.

The user subsequently directed the exercise to use index 0 when one or more rainfall `total` records exist. The updated draft is https://colab.research.google.com/drive/1T_ffTgb-MEwO5KXRYFDJ3aHBpeTqdNrN; it flags multiple totals while plotting the first in API order. This choice does not independently verify the selected record or accumulation period. All nine cells ran in Colab; the older links and presentation QR are unchanged.

### Session 1 graphical notebook update (1 December 2026)

The user selected three fundamental graphical techniques for `01_graphical_first_total_DRAFT.ipynb`: a station temperature time series, a comparison of reported maximum temperatures across Luzon stations at 9 November 2025 12:00 UTC, and a nationwide pressure–wind scatter over the full rolling window. The maximum reporting convention and wind-speed units remain unconfirmed. The original station-monitoring exercise and its 10 November 00 UTC rainfall report time remain. See `TASKS.md` for local execution evidence and remaining Colab, slides and narration work.

The user subsequently chose three-hourly timestamps for the Session 1 temperature line and rainfall bars, with rainfall accumulation duration labeled unverified. The monitoring exercise shows reported maximum/minimum temperatures and the highest available gust above those two graphs. Wind speed is documented by the Sycoder API in m/s and gust in kt. The maximum-temperature bar chart starts at 15 °C and explicitly identifies its truncated axis. See `TASKS.md` for verification.

The user later changed the Session 1 temperature line back to hourly observations with three-hour grid labels, and requested three colored summary cards and additional plot space in the monitoring figure. The rainfall bars remain reports at three-hour timestamps with unverified accumulation duration.

### Locked Session 1 Colab (1 December 2026)

The user locked the updated Session 1 notebook as the teaching baseline. The uploaded viewer-access Colab is https://colab.research.google.com/drive/1LvfqLri4qYRsxchPeBHxLJu09YoHecVV and the local source remains `01_planning/notebooks/01_graphical_first_total_DRAFT.ipynb`. The updated deck is `01_planning/slides/session_01_graphical_locked_colab.pptx`; the synchronized Taglish script is `02_lecture_script/speaker_scripts/session_01_graphical.md`. All nine code cells ran in a fresh Colab runtime. The maximum-temperature reporting convention and observed-rainfall accumulation duration remain unverified; the 15 °C bar baseline truncates bar lengths. This content lock does not establish scientific review or rehearsal. See `TASKS.md` for verification.

### Session 1 video and captions (1 December 2026)

The user reported uploading the Session 1 assembly to [the training video folder](https://drive.google.com/drive/folders/1iVSWgT5KCagc86vHBJUIW2W8kC-A-71n?usp=sharing). The folder listing showed [session_01_assembly_review.mp4](https://drive.google.com/file/d/1QF5oSE7okxdozlD87YD_AWMLg_gVxJJU/view?usp=drivesdk), matching the local preview by filename and size; content identity has not been verified by checksum. Generate a separate verbatim Taglish SRT from the recorded delivery, review and synchronize it, then attach it as a Drive caption track for learner-controlled captions. If the video changes, recheck synchronization and reattach the captions. The uploaded assembly and captions have not yet received final playback and caption review; see `TASKS.md`.
