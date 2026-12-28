#!/usr/bin/env python3
import sys

if len(sys.argv)<2:
    print("none")
else:
    found=False
    for letter in sys.argv[1]:
        if letter=="z":
            print(letter, end="")
            found = True
    if not found:
        print("none")
print()
