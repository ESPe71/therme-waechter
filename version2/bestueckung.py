import itertools
L='ABCDEFGHIJKLMNOPQRST'
top=dict(zip('LMNOPQRS',['TX','RX','D1','D2','D3','D4','G','5V']))
bot=dict(zip('LMNOPQRS',['RST','A0','D0','D5','D6','D7','D8','3V3']))
pins={**{c+'3':n for c,n in top.items()},**{c+'12':n for c,n in bot.items()}}
RED,GRN,VIO,BLK='#d02c2c','#1f8f45','#7a3fb0','#333333'
wires=[(1,'B7','O11',RED,'LDR Rot an D5'),(2,'G7','P11',GRN,'LDR Grün an D6'),(3,'B10','G11',VIO,'LDR Rot und LDR Grün gemeinsam'),(4,'H10','M11',VIO,'gemeinsamer LDR-Punkt an A0'),(5,'F6','O4','#e07b00','R Rot an D2'),(6,'B2','G2',BLK,'Masse Rot zu Grün'),(7,'H3','R4',BLK,'Masse an G')]
bf=[('B7','B8',RED),('B9','B10',VIO),('G7','G8',GRN),('G9','G10',VIO),('G10','G11',VIO),('G10','H10',VIO)]
bb=[('B2','B3',BLK),('G2','G3',BLK),('G3','H3',BLK),('B4','B5','#e07b00'),('G4','G5','#0b8a8a'),('F5','F6','#e07b00'),('K5','L5','#0b8a8a'),('L5','M5','#0b8a8a'),('M5','N5','#0b8a8a'),('N5','N4','#0b8a8a'),('N4','N3','#0b8a8a'),('O4','O3','#e07b00'),('R4','R3',BLK),('M11','M12',VIO),('O11','O12',RED),('P11','P12',GRN)]
parts={'R_rot':('B5','F5'),'R_gruen':('G5','K5'),'LED_rot(K,A)':('B3','B4'),'LED_gruen(K,A)':('G3','G4'),'LDR_rot':('B8','B9'),'LDR_gruen':('G8','G9')}
# ---- Prüfung
par={}
def f(a):
  par.setdefault(a,a)
  while par[a]!=a:a=par[a]
  return a
for a,b,_ in bf+bb:
  assert abs(L.index(a[0])-L.index(b[0]))+abs(int(a[1:])-int(b[1:]))==1,(a,b)
  par[f(a)]=f(b)
for _,a,b,_,_ in wires:par[f(a)]=f(b)
def net(h):
  s=[pins[p] for p in pins if f(p)==f(h)];return s
exp={'LED_rot(K,A)':(['G'],'R_rot0'),'LED_gruen(K,A)':(['G'],'R_gruen0')}
assert net('B3')==['G']==net('G3')
assert f('B4')==f('B5') and f('G4')==f('G5') and net('B4')==[]==net('G4')
assert net('F5')==['D2'] and net('K5')==['D1']
assert net('B8')==['D5'] and net('G8')==['D6'] and net('B9')==['A0']==net('G9')
roots={}
for p in pins:roots.setdefault(f(p),[]).append(pins[p])
assert all(len(v)==1 for v in roots.values()),roots
ends=[h for _,a,b,_,_ in wires for h in(a,b)]+[h for p in parts.values() for h in p]+list(pins)
assert len(ends)==len(set(ends)),'Loch doppelt belegt'
assert all(2<=int(h[1:])<=13 for h in ends)
print('Netze ok;',len(ends),'Loecher, keins doppelt, kein Kurzschluss zwischen Pins')
# ---- Zeichnen
P=46
def draw(side):
  W=1166;H=1030 if side=='v' else 910
  mir=side=='h'
  def X(c):
    i=L.index(c) if isinstance(c,str) else c
    if mir:i=19-i
    return 146+i*P
  def Y(r):return 160+(r-1)*P
  def xy(h):return X(h[0]),Y(int(h[1:]))
  o=[];a=o.append
  T=lambda x,y,s,t,c='#1a1a1a',w=400,an='start',e='':a(f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" font-weight="{w}" text-anchor="{an}" {e}>{t}</text>')
  a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans,Arial,sans-serif"><rect width="{W}" height="{H}" fill="#fff"/>')
  T(40,46,28,'Bestückung von VORNE' if not mir else 'Rückseite, von HINTEN gesehen',w=700)
  T(40,76,17,'Buchstaben oben, A links. Auf diese Seite kommen Buchsenleisten, Widerstände, Anzeige-LEDs und alle Drähte.' if not mir else 'Platine seitlich umgedreht: A ist jetzt rechts. Hier sitzen die LDRs und die übrigen Lötstellen.','#555')
  a(f'<rect x="40" y="{Y(1)-32}" width="{19*P+212}" height="{13*P+64}" rx="8" fill="#0f5a45"/>')
  for y0,hh in((Y(1)-32,32),(Y(14),32)):a(f'<rect x="40" y="{y0}" width="{19*P+212}" height="{hh}" fill="#fff" opacity=".45"/>')
  for r in(1,14):
    a(f'<path d="M40,{Y(r)} H{40+19*P+212}" stroke="#ff3b30" stroke-width="3" stroke-dasharray="12 7"/>')
  for c in L:T(X(c),Y(1)-42,16,c,'#444',700,'middle')
  for r in range(1,15):T(24,Y(r)+6,15,r,'#444',700,'middle')
  for c in L:
    for r in range(1,15):a(f'<circle cx="{X(c)}" cy="{Y(r)}" r="9" fill="#d9dde0"/><circle cx="{X(c)}" cy="{Y(r)}" r="4.5" fill="#0b3b2e"/>')
  def pad(h,col,r=11):
    x,y=xy(h);a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#fff" stroke-width="2"/>')
  def bridge(p,q,col):
    x1,y1=xy(p);x2,y2=xy(q)
    a(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#fff" stroke-width="19" stroke-linecap="round"/><path d="M{x1},{y1} L{x2},{y2}" stroke="{col}" stroke-width="14" stroke-linecap="round"/>')
  def lab(x,y,t,c,s=15,an='middle'):T(x,y,s,t,c,700,an,'stroke="#fff" stroke-width="5" paint-order="stroke"')
  dl,dr=X('L')-148 if not mir else X('S')-148, 0
  if not mir:
    # Umriss D1 mini
    x0=X('L')-8.2*P/2.54;x1=X('S')+8.2*P/2.54
    a(f'<rect x="{x0}" y="{Y(7.5)-12.8*P/2.54}" width="{x1-x0}" height="{25.6*P/2.54}" rx="8" fill="#3f7ddb" opacity=".22" stroke="#a9ccff" stroke-width="3" stroke-dasharray="9 6"/>')
    lab((X('L')+X('S'))/2,Y(7.5)+4,'D1 mini, gesteckt','#1d4f91',20)
    lab((X('L')+X('S'))/2,Y(7.5)+28,'Metallmodul oben, USB rechts','#1d4f91',14)
    a(f'<rect x="{x1-48}" y="{Y(7.5)-34}" width="50" height="68" rx="5" fill="#b9bdc4" stroke="#555"/>');T(x1-23,Y(7.5)+5,13,'USB',an='middle')
    for r,d in((3,top),(12,bot)):
      a(f'<rect x="{X("L")-22}" y="{Y(r)-20}" width="{7*P+44}" height="40" rx="4" fill="#1c1c1e"/>')
      for c,n in d.items():
        a(f'<circle cx="{X(c)}" cy="{Y(r)}" r="6" fill="#d9b64a"/>')
        lab(X(c),Y(r)-27 if r==3 else Y(r)+38,n,'#1a1a1a',13)
    # Brücken vorn
    for p,q,c in bf:bridge(p,q,c)
    # Drähte
    route={1:['B7',('y',6.55),('x',10.45),('y',9.5),'O11'],2:[],}
    paths={1:[xy('B7'),(X(2),Y(7)),(X(2),Y(6.6)),(X(8.6),Y(6.6)),(X(8.6),Y(9)),(X(14),Y(9)),xy('O11')],
     2:[xy('G7'),(X(8.0),Y(7)),(X(8.0),Y(9.6)),(X(15),Y(9.6)),xy('P11')],
     3:[xy('B10'),(X(1),Y(11)),xy('G11')],
     4:[xy('H10'),(X(12),Y(10)),xy('M11')],
     5:[xy('F6'),(X(14),Y(6)),xy('O4')],
     6:[xy('B2'),xy('G2')],
     7:[xy('H3'),(X(9.6),Y(3)),(X(9.6),Y(6.6)),(X(17),Y(6.6)),xy('R4')]}
    # LDR-Schatten
    for c,n,col in(('B','LDR Rot',RED),('G','LDR Grün',GRN)):
      a(f'<ellipse cx="{X(c)}" cy="{Y(8.5)}" rx="36" ry="45" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="6 5"/>')
    for n,s,e,col,_ in wires:
      d='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in paths[n])
      a(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>')
    # Widerstände
    for (p,q) in(parts['R_rot'],parts['R_gruen']):
      x1_,y=xy(p);x2_,_=xy(q)
      a(f'<path d="M{x1_},{y} H{x2_}" stroke="#aaa" stroke-width="5"/><rect x="{(x1_+x2_)/2-52}" y="{y-16}" width="104" height="32" rx="12" fill="#e4c998" stroke="#8a6d3b" stroke-width="2"/>')
      T((x1_+x2_)/2,y+6,15,'330 Ω',w=700,an='middle')
    for c,col,n in(('B','#ff4b3e','LED Rot'),('G','#3ccf63','LED Grün')):
      a(f'<circle cx="{X(c)}" cy="{Y(3.5)}" r="48" fill="{col}" opacity=".45" stroke="{col}" stroke-width="3"/>')
      T(X(c)-17,Y(3)+6,15,'K',w=700,an='end');T(X(c)-17,Y(4)+6,15,'A',w=700,an='end')
      lab(X(c)+54,Y(3)+5 if c=='B' else Y(4)+5,n,'#1a1a1a',15,'start')
    for n,s,e,col,_ in wires:
      for h in(s,e):
        pad(h,col,12);x,y=xy(h);T(x,y+5,14,n,'#fff',700,'middle')
    for h in('B3','B4','G3','G4','B5','F5','G5','K5'):pad(h,'#777',7)
    for h in('B8','B9','G8','G9'):pad(h,'#777',7)
    lab(X('B')+44,Y(8.5)+5,'LDR Rot (hinten)',RED,14,'start');lab(X(4.6),Y(9.35)+2,'',GRN)
    lab(X('G')-42,Y(9.35)+5,'LDR Grün (hinten)',GRN,14,'end')
    y=Y(14)+70
    T(40,y,17,'Rot gestrichelt: hier durch die Lochreihen 1 und 14 sägen, vor dem Löten.',RED,700)
    y+=34
    for i,(n,s,e,col,t) in enumerate(wires):
      xx=40+(i%2)*520;yy=y+(i//2)*32
      a(f'<circle cx="{xx+11}" cy="{yy-5}" r="12" fill="{col}"/>');T(xx+11,yy,14,n,'#fff',700,'middle')
      T(xx+32,yy,16,f'<tspan font-weight="700">{s} → {e}</tspan>  {t}')
    y+=4*32+4
    T(40,y,16,'A = langes Bein (Anode), K = kurzes Bein (Kathode). Gestrichelte Ovale: LDRs auf der Rückseite.','#333')
    T(40,y+27,16,'Dicke Balken an den LDRs: Lötbrücken auf der VORDERSEITE, denn dort werden die LDRs verlötet.','#333')
  else:
    for c,n,col in(('B','LDR Rot',RED),('G','LDR Grün',GRN)):
      a(f'<path d="M{X(c)},{Y(8)} V{Y(9)}" stroke="#aaa" stroke-width="5"/><ellipse cx="{X(c)}" cy="{Y(8.5)}" rx="36" ry="45" fill="#e3b48f" stroke="{col}" stroke-width="5"/>')
      a(f'<path d="M{X(c)-18},{Y(8.5)-22} h36 v11 h-36 v11 h36 v11 h-36 v11 h36" fill="none" stroke="#8d3a1e" stroke-width="4"/>')
      lab(X(c),Y(8.5)+68,n,col,16)
    for p,q,c in bb:bridge(p,q,c)
    for h,n in pins.items():
      x,y=xy(h);used=n in('D1','D2','D5','D6','A0','G')
      a(f'<circle cx="{x}" cy="{y}" r="7" fill="#d9b64a" stroke="#fff" stroke-width="1.5"/>')
      lab(x,y-20 if h.endswith('3') and h[1:]=='3' else y+32,n,'#1a1a1a' if used else '#888',15 if used else 12)
    for h in('B3','G3'):
      T(X(h[0])+22,Y(3)+6,15,'K','#fff',700)
    T(X('B')+22,Y(4)+6,15,'A','#fff',700);T(X('G')+22,Y(4)+6,15,'A','#fff',700)
    y=Y(14)+68
    T(40,y,17,'Dicke Balken = benachbarte Lötpunkte verbinden (Lötzinn oder abgeknipstes Drahtstück).',w=700)
    T(40,y+30,16,'Türkis, von K5 nach N3: das Bein des grünen Widerstands umbiegen und als Leitung benutzen.','#333')
    T(40,y+58,16,'LDRs mit etwa 5 mm Abstand zur Platine, Schlangenlinie zeigt zu dir. Beine dürfen sich nicht berühren.','#333')
  a('</svg>');return '\n'.join(o)
open('bestueckung-vorne.svg','w').write(draw('v'));open('bestueckung-hinten.svg','w').write(draw('h'))
