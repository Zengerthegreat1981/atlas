import csv,sys,json
excl=set(json.load(open(sys.argv[2]))) if len(sys.argv)>2 else set()
r=list(csv.DictReader(open('FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')))
p=[int(x['order']) for x in r if x['status']=='pending' and int(x['order']) not in excl]
names=['grokC','grokD','grokE','grokF']
plan={};pos=0
for n in names:
    k=10
    plan[n]=p[pos:pos+k];pos+=k
json.dump(plan,open(sys.argv[1],'w'));print(plan)
