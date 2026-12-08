#!/usr/bin/env python3
"""Claim the lowest unclaimed batch (atomic mkdir). Prints K or NONE."""
import os,json
n=len(json.load(open('/tmp/arjobs.json')))//12+1
for k in range(n):
    try: os.mkdir(f'/tmp/claim_{k}'); print(k); break
    except FileExistsError: pass
else: print('NONE')
