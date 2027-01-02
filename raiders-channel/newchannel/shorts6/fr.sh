#!/bin/bash
# fr.sh VIDEO OUT: one frame every 1.3 s from the finished file, to look at it the way a viewer would
ffmpeg -v error -y -i "$1" -vf "fps=1/1.3,scale=216:-1,tile=9x5" -frames:v 1 "$2"
