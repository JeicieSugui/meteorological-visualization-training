# Project instructions

Read `LECTURE_PLAN.md` in full and `TASKS.md` before working. The plan is authoritative; explicit user decisions override its proposals. Record decisions, progress, dependencies, questions and verification in `TASKS.md`, and synchronize the plan when scope changes. Do not overwrite existing work.

- Work phase by phase. RBF interpolation on a generated grid is approved for the isohyetal example using Sycoder SYNOP and AWS rainfall. ERA5, NetCDF, Xarray and other external gridded data remain on hold.
- Teach meteorology first, progressively, for learners familiar with Pandas and NumPy. Use English slides, notebook text and comments as proposed, Taglish narration and verbatim Taglish captions. No graded assessment.
- Use only authorized data; label synthetic data clearly. Verify station metadata, units, time basis, rainfall accumulation and aggregation, completeness, and map CRS. Period averages are not official normals; station point maps must not imply a continuous field.
- The user requested real Sycoder JSON for the lecture rather than a fictional SYNOP sample; do not create fictional SYNOP classroom datasets.
- Use a single Sycoder JSON package across all three sessions, and offer an optional CSV export for Excel. Keep unreviewed rainfall inputs explicitly flagged and do not bypass the isohyetal quality gates.
- Protect restricted data, recordings, transcripts, private frames, credentials and personal information from model context and external services. Confirm authorization before processing or transferring sensitive material; `.gitignore` is not access control.
- Do not install software, download large models, record, upload, publish, overwrite originals or apply semantic cuts without authorization. Preserve originals and require reviewed edit decisions.
- Verify artifacts and document commands, failures and limitations before marking work complete. Keep independent practice distinct from recorded teaching.
