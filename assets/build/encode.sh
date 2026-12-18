#!/usr/bin/env bash
# Builds assets/swarm-flow.mp4 and assets/swarm-flow.gif from the animated SVG.
# Requires node + playwright (chromium) and ffmpeg.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; tmp="$(mktemp -d)"; fps=15
node "$here/render_frames.js" "$tmp" $fps
ffmpeg -y -loglevel error -framerate $fps -i "$tmp/f%04d.png" -c:v libx264 -pix_fmt yuv420p -crf 20 "$here/../swarm-flow.mp4"
vf="fps=10,scale=800:-1:flags=lanczos"
ffmpeg -y -loglevel error -framerate $fps -i "$tmp/f%04d.png" -vf "$vf,palettegen=max_colors=96" "$tmp/pal.png"
ffmpeg -y -loglevel error -framerate $fps -i "$tmp/f%04d.png" -i "$tmp/pal.png" -lavfi "$vf[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=4" "$here/../swarm-flow.gif"
rm -rf "$tmp"; ls -la "$here/.."
