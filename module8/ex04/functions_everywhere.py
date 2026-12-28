#!/usr/bin/env python3
import sys

def shrink(word):
    print(word[:8])
    return

def enlarge(word):
    print(word + "Z"*(8-len(word)))
    return
for word in sys.argv[1:]:
    if len(word)>8:
        shrink(word)
    elif len (word)<8:
        enlarge(word)
    else:
        print(word)
