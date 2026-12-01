#!/bin/bash
# Cut 3: cut 2 with one shot swapped and nothing else touched: the breakfast walk into the mess is replaced, so the mess
# shows on the arrival evening (kept: the user likes it early) and at dinner (27.27 s).
#   TR_PLAZA=1 only (a spare, not in cut 3): 85-163 (2.83 s) the lift lets you out onto Deck 3's lift plaza behind Zeke (film.js plaza, 79 frames from its 10th)
#   273-381 (9.1 s): the Deck 4 washroom before breakfast, walking in to the basins (film.js wash, 109 frames from its 7th)
# Cut 2's picture is split at its own key frames (every shot starts on one) and the untouched pieces are copied, not
# re-made; its sound track is copied whole. So every other frame and the sound are cut 2's, bit for bit.
#   node tools/trailer/film.js wash; node tools/trailer/words.js; bash tools/trailer/cut3.sh
set -e
F=${TR_FILM:-/tmp/cadet-work/film}; OUT=plans/trailer; OLD=$OUT/starship-cadet-trailer-cut2.mp4; P=$F/patch; rm -rf $P; mkdir -p $P
put() { local d=$F/$1 at=$2 c=$3 sk=$4 i=0; for f in $(ls $d/f*.jpg | tail -n +$((sk+1)) | head -$c); do cp $f $P/$(printf 'a%05d.jpg' $((at+i))); i=$((i+1)); done; [ $i -eq $c ] || { echo "shot $1: $i frames, needs $c"; exit 1; }; }
[ -z "$TR_PLAZA" ] || put plaza 85 79 ${TR_PLAZA_SKIP:-9}; put wash 273 109 ${TR_WASH_SKIP:-6}
python3 tools/trailer/bake_words.py $P $F/words b1:40:158 b2:172:374
enc() { ffmpeg -loglevel error -y -framerate 30 -start_number $1 -i $P/a%05d.jpg -frames:v $2 -c:v libx264 -preset slow -crf ${TR_CRF:-24} -pix_fmt yuv420p -profile:v high -r 30 -an $P/$3.mp4; }
A=old1; [ -z "$TR_PLAZA" ] || { enc 85 79 new1; A=new1; }; enc 273 109 new3
ffmpeg -loglevel error -y -i $OLD -an -c copy -f segment -segment_frames 85,164,273,382 -reset_timestamps 1 $P/old%d.mp4
printf "file old0.mp4\nfile $A.mp4\nfile old2.mp4\nfile new3.mp4\nfile old4.mp4\n" > $P/list.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i $P/list.txt -c copy $P/picture.mp4
ffmpeg -loglevel error -y -i $P/picture.mp4 -i $OLD -map 0:v -c:v copy -map 1:a -c:a copy -movflags +faststart $OUT/starship-cadet-trailer.mp4
ffmpeg -loglevel error -y -i $OUT/starship-cadet-trailer.mp4 -vf "fps=1,scale=384:216,tile=10x6" -frames:v 1 -q:v 3 -update 1 $OUT/contact-sheet.jpg
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames,pix_fmt,duration -of default=nw=1 $OUT/starship-cadet-trailer.mp4
