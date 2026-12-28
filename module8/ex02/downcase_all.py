#!/usr/bin/env python3
import sys
def down(word):
    return word.lower()
if len(sys.argv)<2:
    print("none")
else:
    for word in sys.argv[1:]:
        print(down(word))
