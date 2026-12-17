set -eu
ffmpeg -hide_banner -loglevel error -y -i draft.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af "volume=2.45dB,alimiter=limit=0.82:attack=4:release=54:level=disabled:latency=1" -c:a aac -b:a 224k -ar 48000 -t 105 -movflags +faststart -metadata title="AI时代，我们装房还需要设计师吗？" -metadata comment="动态分镜样片 · 105 秒 · 原创配乐与拟音" ../../output/AI-Design-105s.mp4
