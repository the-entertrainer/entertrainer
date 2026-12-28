"""Writes the 360 turnaround. python3 turnaround.py out.sif"""
import sys
from entertrainer import build
R = build()
R.key('turn', [(0, 0, 'linear'), (192, 360, 'linear')])
# one dry smile and one raised brow are part of who he is
R.key('smile', [(0, .55)])
R.key('brow', [(0, .7)])
R.write(sys.argv[1], 191, 'The Entertrainer: 360', offset=(0, 3.62), zoom=1.08)
