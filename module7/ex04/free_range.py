#!/usr/bin/env python3
import sys
if len(sys.argv)!=3 or int(sys.argv[1])>int(sys.argv[2]):
    print("none")
else:
    new_list=list(range(int(sys.argv[1]), int(sys.argv[2])+1))
    print(new_list)
