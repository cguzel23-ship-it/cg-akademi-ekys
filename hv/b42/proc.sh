#!/bin/bash
# process staged b42 files
cd /home/claude/hvwork/hv/b42; mkdir -p aud img
U=/mnt/user-data/uploads/Downloads
for f in $U/b42_aud_*.wav; do k=$(basename $f .wav); k=${k#b42_aud_}
  [ -s aud/aud_$k.flac ] && continue
  cp $f aud/aud_$k.wav; ffmpeg -v error -y -i aud/aud_$k.wav aud/aud_$k.flac
  python3 ../pipeline/asr3.py aud/aud_$k.wav > aud/asr_$k.txt 2>/dev/null; echo "aud $k $(wc -l < aud/asr_$k.txt)"
done
for f in $U/b42_img_???.png $U/b42x_img_???.png; do n=$(basename $f .png); n=${n#b42_img_}; n=${n#b42x_img_}
  case $(basename $f) in b42_img_*) m=$((10#$n)); if [ $m -ge 53 ] && [ $m -le 83 ]; then n=$(printf %03d $((m-1))); fi;; esac
  [ -s img/img_$n.jpg ] && continue
  ffmpeg -v error -y -i $f -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" -q:v 3 img/img_$n.jpg && echo img $n
done
