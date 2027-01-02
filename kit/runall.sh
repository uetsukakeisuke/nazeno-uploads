#!/bin/bash
cd /home/claude/work/kit/kit
W=$1
NOCHK=1 python3 render.py $W 2
VID=27 PAL='#A8E6D2,#C9F0E3,#7ED3BA' python3 renderg.py $W 2
VID=28 PAL='#9ED8F5,#BCE5FA,#6FC0EB' python3 renderg.py $W 2
VID=29 PAL='#FFC98A,#FFDDB4,#F5A65B' python3 renderg.py $W 2
echo DONE $W
