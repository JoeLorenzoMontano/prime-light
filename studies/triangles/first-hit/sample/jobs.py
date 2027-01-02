import csv
L={(int(x['j']),int(x['k'])):int(x['cap']) for x in csv.DictReader(open('predictions.csv'))}
assert len(L)==12
for line in open('bands.txt'):
 j,h,c,d=map(int,line.split())
 print(j,h,c,d,L[j,2],L[j,6],L[j,10])
