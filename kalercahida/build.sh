#!/bin/bash
# build.sh <frames_dir> <work_dir with sfx.wav mus.wav> <out.mp4>
cd "$(dirname "$0")"
ffmpeg -v error -y -framerate 30 -i $1/%04d.jpg -i assets/voice.mp3 -i $2/sfx.wav -i $2/mus.wav -filter_complex "[1]aresample=48000,volume=0:enable='between(t,4.85,5.6)',highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120,volume=10.5dB,alimiter=limit=0.84:level=0,apad=whole_dur=61.1,asplit[vo][k];[2]volume=-7dB[s];[3]volume=-11dB[m];[m][k]sidechaincompress=threshold=0.06:ratio=3:attack=30:release=350[md];[vo][s][md]amix=inputs=3:normalize=0,alimiter=limit=0.84:level=0,aformat=channel_layouts=stereo[a]" -map 0:v -map "[a]" -t 61.1 -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $3
