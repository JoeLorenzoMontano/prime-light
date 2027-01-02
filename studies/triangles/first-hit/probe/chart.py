"""Plot how often position counts and pair counts left a bin unresolved."""
from pathlib import Path

data=[s.split() for s in Path('shells.txt').read_text().splitlines()[1:]]
labels=[1,2,4,8,16]
def series(beta):
    return [sum(int(x[3]) for x in data if float(x[1])==beta and int(x[2])==n) for n in labels]


print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 910 426" role="img" aria-labelledby="title desc">
<title id="title">Unresolved counts by number of distance bands</title>
<desc id="desc">At cutoff exponent 0.47, grouping into sixteen bands resolved all 282 previously unresolved scales across both samples. This is a retrospective result.</desc>
<rect width="910" height="426" fill="#0b1322" rx="14"/>
<g font-family="DejaVu Sans, sans-serif">''')
def label(x,y,text,size=16,fg='#c1cfe2',weight=400,anchor='start'):
    print(f'<text x="{x}" y="{y}" fill="{fg}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{text}</text>')


label(30,43,"When do single and pair counts leave an ambiguity?",25,'#eff5ff',700)
label(30,77,"Scales with at least one unresolved band among 2,048 scales",17)
label(30,121,'Bands',16)
for j,(beta,c) in enumerate([(.47,'#ffb569'),(.475,'#71dee1')]):
    x=138+385*j
    label(x,121,'Exponent '+str(beta),17,c,700)
    for i,v in enumerate(series(beta)):
        y=147+43*i
        if j==0:
            label(85,y+15,labels[i],17,'#eff5ff',700,'end')
        for w,col in [(287,'#25344c'),(287*v/300,c)]:
            print(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="17" rx="2" fill="{col}"/>')
        label(x+340,y+15,v,18,c,700,'end')
assert series(.49)==[0]*5
label(30,378,'At exponent 0.49, one band sufficed for every scale in both samples.',16,'#eff5ff')
label(30,406,'Retrospective check. Each band has the same area before rounding.',14)
print('</g></svg>')
