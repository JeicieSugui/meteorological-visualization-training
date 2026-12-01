#!/bin/bash
set -eu
cd "$(dirname "$0")/../.."
exec /opt/homebrew/bin/ffplay -window_title 'Session 1 caption review' -vf 'subtitles=04_post_production/subtitles/session_01_taglish_readable_DRAFT.srt' '04_post_production/previews/session_01_assembly_review.mp4'
