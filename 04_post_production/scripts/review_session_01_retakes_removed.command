#!/bin/bash
set -eu
cd "$(dirname "$0")/../.."
exec /opt/homebrew/bin/ffplay -window_title 'Session 1 revised caption review' -vf 'subtitles=04_post_production/subtitles/session_01_retakes_removed_DRAFT.srt' '04_post_production/previews/session_01_retakes_removed_review.mp4'
