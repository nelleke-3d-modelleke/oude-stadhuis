#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "markt 202,38 -.12 1600x1150" "markt_oost 205,36 -.12 1600x1100" "markt_west 170,40 -.12 1600x1100" "topgevel 205,38 -.15 1200x1200" "bordes 205,40 -.12 1500x1050" "beelden 205,38 -.12 1300x1100" "poort 205,38 -.1 1400x1100" "binnenplaats 225,56 1.7 1400x1150" "galerij 235,58 .7 1500x1050" "noordpoort 200,58 .7 1400x1050" "lucht 200,40 -.12 1600x1100" "lucht_achter 215,55 .6 1500x1100" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
