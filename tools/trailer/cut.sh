#!/bin/bash
# The full cut: joins the filmed shots (film.js), the title stills (title.js), the words and card (words.js) and the
# title song (song.js) into plans/trailer/starship-cadet-trailer.mp4: 1920 x 1080, 30 frames a second, 1800 frames.
#   bash tools/trailer/cut.sh
# Cut list (frames at 30 a second; the song starts at 1.8 s and its bars are 109.09 frames, so every beat starts on a bar):
#   0 terminal asleep 30, woken 45 | 75 shuttle 89 | 164 bunk 109 | 273 walk 109 | 382 brief 91 | 473 clock 73 | 546 board 54
#   600 lathe 109 | 709 repair 109 | 818 dinner 109 | 927 gift 109 | 1036 call 109 | 1145 lastlight 110 | 1255 quiz 54
#   1309 swap 55 | 1364 line 109 | 1473 hobby 87 | 1560 lights 131 | 1691 card 109 | 1800 end
set -e
F=${TR_FILM:-/tmp/cadet-work/film}; S=${TR_OUT:-/tmp/cadet-work/stills}; A=$F/all; OUT=plans/trailer
rm -rf $A; mkdir -p $A; n=0
put() { for f in "$@"; do ln -s "$f" $A/$(printf 'a%05d.jpg' $n); n=$((n+1)); done; }
seq_() { local d=$F/$1 c=$2; local have=$(ls $d | wc -l); [ $have -ge $c ] || { echo "shot $1 has $have frames, needs $c"; exit 1; }; put $(ls $d/f*.jpg | head -$c); }
still() { for i in $(seq $2); do put $1; done; }
# the title terminal: its stills, pushed in a little (the terminal fills only the top of a landscape screen)
ffmpeg -loglevel error -y -i $S/title/00-asleep.png -vf "scale=1920:1080" -q:v 2 $F/t-asleep.jpg
mkdir -p $F/twoken; rm -f $F/twoken/*
ffmpeg -loglevel error -y -loop 1 -i $S/title/02-woken.png -vf "scale=3840:2160,zoompan=z='1.18+0.0016*on':x=0:y=0:d=45:s=1920x1080:fps=30" -frames:v 45 -q:v 2 $F/twoken/f%04d.jpg
mkdir -p $F/card; rm -f $F/card/*
ffmpeg -loglevel error -y -loop 1 -framerate 30 -i $F/words/card.png -vf "fade=in:0:10" -frames:v 109 -q:v 2 $F/card/f%04d.jpg
still $F/t-asleep.jpg 30; put $F/twoken/f*.jpg
seq_ shuttle 89; seq_ bunk 109; seq_ walk 109; seq_ brief 91; seq_ clock 73; seq_ board 54; seq_ lathe 109; seq_ repair 109
seq_ dinner 109; seq_ gift 109; seq_ call 109; seq_ lastlight 110; seq_ quiz 54; seq_ swap 55; seq_ line 109; seq_ hobby 87; seq_ lights 131
put $F/card/f*.jpg
[ $n -eq 1800 ] || { echo "frames: $n, not 1800"; exit 1; }
# the words: each line fades in over 0.3 s, holds, fades out 0.3 s (frames from, to)
W=(b1:82:160 b2:172:374 b3:606:810 b4:826:1137 b5:1153:1465 b6:1481:1683)
IN=(); FC="[0:v]format=yuv444p[v0]"; k=0
for w in "${W[@]}"; do IFS=: read id a b <<< "$w"; k=$((k+1)); IN+=(-loop 1 -framerate 30 -t 60 -i $F/words/$id.png)
  as=$(echo "scale=3; $a/30" | bc); bs=$(echo "scale=3; ($b-9)/30" | bc)
  FC="$FC;[$k:v]format=rgba,fade=in:st=$as:d=0.3:alpha=1,fade=out:st=$bs:d=0.3:alpha=1[w$k];[v$((k-1))][w$k]overlay=0:0:enable='between(n,$a,$b)'[v$k]"; done
# the closing card fades up from black over a third of a second (made above); the song: 1.8 s in, raised about 9 dB, a short tail fade
FC="$FC;[v$k]format=yuv420p[v];[$((k+1)):a]adelay=1700:all=1,volume=${TR_GAIN:-9}dB,alimiter=limit=0.84:level=false,afade=out:st=59.6:d=0.4,apad,atrim=0:60[a]"
ffmpeg -loglevel error -y -framerate 30 -i $A/a%05d.jpg "${IN[@]}" -i ${TR_SONG:-/tmp/cadet-work/song/title-film.wav} -filter_complex "$FC" -map "[v]" -map "[a]" \
  -frames:v 1800 -c:v libx264 -preset slow -crf ${TR_CRF:-19} -pix_fmt yuv420p -profile:v high -r 30 -c:a aac -b:a 192k -ar 48000 -ac 2 -t 60 -movflags +faststart $OUT/starship-cadet-trailer.mp4
# the contact sheet: one frame a second
ffmpeg -loglevel error -y -i $OUT/starship-cadet-trailer.mp4 -vf "fps=1,scale=384:216,tile=10x6" -frames:v 1 -q:v 3 $OUT/contact-sheet.jpg
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames,pix_fmt -of default=nw=1 $OUT/starship-cadet-trailer.mp4
