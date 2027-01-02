"""Project the rate shortfall onto two new bands. Reads no outcomes."""
import csv
import sys
import hashlib
import numpy as np
import design_holdout as model

model.BANDS = {14:3072,15:3072}
model.SEED = 20270101588
cutoffs = {14:130000,15:140000}

def forecast():
    w=csv.writer(sys.stdout,lineterminator="\n")
    w.writerow("j n cap sha256 starts32 starts64 empty64 sd_empty64".split())
    for j,rows in model.draw():
        r=cutoffs[j]
        data="".join(f"{j} {h} {c} {d} 0 0 {r}\n" for h,c,d in rows)
        l=model.rates(rows,r,64)
        e=np.exp(-l)
        w.writerow([j,len(rows),r,hashlib.sha256(data.encode()).hexdigest(),
                    *[f"{v:.6f}" for v in (model.rates(rows,r).sum(),l.sum(),e.sum(),np.sqrt((e*(1-e)).sum()))]])

def jobs():
    with (model.HERE/"followup.csv").open() as f:
        expected={int(row["j"]):row["sha256"] for row in csv.DictReader(f)}
    for j,rows in model.draw():
        data="".join(f"{j} {h} {c} {d} 0 0 {cutoffs[j]}\n" for h,c,d in rows)
        assert hashlib.sha256(data.encode()).hexdigest()==expected[j]
        sys.stdout.write(data)

if __name__=="__main__":
    {"forecast":forecast,"jobs":jobs}[sys.argv[1]]()
