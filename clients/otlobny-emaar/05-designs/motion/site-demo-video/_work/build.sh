#!/bin/bash
# Renders all frames and encodes the MP4. Usage: bash build.sh [voice.wav] [version]
cd "$(dirname "$0")"; F=$(mktemp -d); V=${2:-v01}; O=../otlobny-emaar_site-demo-video_vertical_ar_$V.mp4
NODE_PATH=$(npm root -g) node render.cjs $F || exit 1
if [ -n "$1" ]; then AU=(-i "$1" -af apad -shortest); else AU=(-f lavfi -i anullsrc=r=48000:cl=stereo -shortest); fi
ffmpeg -v error -y -framerate 30 -i $F/%05d.jpg "${AU[@]}" -map 0:v -map 1:a -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset slow -crf 17 -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 160k -ar 48000 -movflags +faststart $O
ffmpeg -v error -y -i $O -vf "select='not(mod(n-60\,112))*gte(n\,60)',scale=540:-1,tile=6x2" -fps_mode vfr -frames:v 1 contact-sheet_$V.png
ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,nb_frames,duration:format=size -of csv $O; rm -r $F
