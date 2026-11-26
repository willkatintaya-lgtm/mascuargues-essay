#!/bin/bash
# usage: probe.sh handle...  -> prints handle, nb videos read (max 200), and counts of hashtag/name mentions
for h in "$@"; do
  [ -s "full_$h.txt" ] && continue
  timeout 120 yt-dlp --flat-playlist --playlist-items 1-200 --print "%(title)s" "https://www.tiktok.com/@$h" 2>/dev/null > "full_$h.txt"
  n=$(grep -c . "full_$h.txt")
  hi=$(grep -ci hitchens "full_$h.txt"); me=$(grep -ciE "la ?menace" "full_$h.txt"); ra=$(grep -ci raptor "full_$h.txt"); es=$(grep -ciE "escufon|thais|thaïs" "full_$h.txt")
  echo "$h n=$n hitchens=$hi menace=$me raptor=$ra escufon=$es"
  sleep 4
done
