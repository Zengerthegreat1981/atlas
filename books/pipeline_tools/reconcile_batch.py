#!/usr/bin/env python3
"""usage: reconcile_batch.py /tmp/arbatchXX.txt ...  -> for each batch's orders still 'pending' in the queue:
NEW_TERMS file exists -> done (count terms); else skipped (agent scan: nothing new / not psychology)."""
import csv, os, re, sys, fcntl
os.chdir("/Volumes/internal 50/AI projects/Atlas/books")
orders = []
for f in sys.argv[1:]:
    t = open(f).read(); m = re.search(r'orders?[^:]*:\s*([\d, ]+)', t)
    orders += [s.strip() for s in m.group(1).split(',') if s.strip()]
lk = open('/tmp/queue.lock', 'w'); fcntl.flock(lk, fcntl.LOCK_EX)
rows = list(csv.reader(open('FINAL_BOOKS_QUEUE.csv', encoding='utf-8-sig')))
n_done = n_skip = 0
for x in rows[1:]:
    if x[0] not in orders or x[6] != 'pending': continue
    fn = f"NEW_TERMS_final_{x[0].zfill(4)}.csv"
    if os.path.exists(fn):
        cnt = max(0, sum(1 for _ in open(fn, encoding='utf-8-sig')) - 1)
        x[6] = 'done'; x[7] = str(cnt); x[8] = fn; x[9] = '2026-12-09'; n_done += 1
    else:
        x[6] = 'skipped'; x[9] = '2026-12-09'; x[10] = 'gap audit scan: no new terms or not psychology'; n_skip += 1
csv.writer(open('FINAL_BOOKS_QUEUE.csv', 'w', encoding='utf-8-sig', newline=''), lineterminator='\r\n').writerows(rows)
print('done', n_done, 'skipped', n_skip)
