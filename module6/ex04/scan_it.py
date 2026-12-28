#!/usr/bin/env python3
import sys
import re
if len(sys.argv)<=2:
    print("none")
else:
    keyword= sys.argv[1]
    sentence= sys.argv[2]
    match= re.findall(sys.argv[1], sys.argv[2])
    if len(match)==0:
        print("none")
    else:
        print(len(match))
