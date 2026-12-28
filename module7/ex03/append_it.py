#!/usr/bin/env python3
import sys
if len(sys.argv)<2:
    print("none")
words= sys.argv[1:]
for word in words:
    if word.find("ism")+3==len(word):
        pass
    elif word.find("ism")==-1:
        appended=word+"ism"
        print(appended)
