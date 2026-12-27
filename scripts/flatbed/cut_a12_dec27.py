import cv2,numpy as np,math
D='/mnt/user-data/uploads/Pictures/New folder/A12dec27.%s.jpg'
C={'fronts':[(277,385),(750,386),(1240,388),(263,1050),(750,1068),(1244,1056),(258,1711),(735,1739),(1231,1729)],
'backs':[(298,386),(781,409),(1267,413),(280,1058),(770,1087),(1261,1084),(264,1727),(752,1747),(1236,1747)]}
N=['porygon-z-074-101-plasma-blast','ho-oh-001-025-celebrations','espeon-ex-070-128-30th-celebration','pikachu-046-128-30th-celebration','mew-ex-066-128-30th-celebration','pikachu-031-128-30th-celebration','pikachu-047-128-30th-celebration','jirachi-ex-102-128-30th-celebration','articuno-132-128-30th-celebration']
import os; O='/home/claude/a12/out';os.makedirs(O,exist_ok=True)
S=4;CW,CH=1488/S,2079/S;MX=246;CWf,CHf=1488,2079
sheet=[]
for side in('fronts','backs'):
    im=cv2.imread(D%{'fronts':1,'backs':2}[side]);sm=cv2.resize(im,None,fx=1/S,fy=1/S,interpolation=cv2.INTER_AREA)
    f=cv2.GaussianBlur(sm,(0,0),1).astype(np.float32)
    lum=f.max(2)
    row=[]
    for i,(px,py) in enumerate(C[side]):
        x0,y0=px/.3/S,py/.3/S
        best=(-1e9,)
        def samp(x,y): 
            return lum[np.clip(np.round(y).astype(int),0,lum.shape[0]-1),np.clip(np.round(x).astype(int),0,lum.shape[1]-1)]
        t=np.linspace(-.43,.43,90)
        def score(cx,cy,a,w,h):
            c,s=math.cos(a),math.sin(a);r=0
            for ux,uy in((0,-1),(0,1),(-1,0),(1,0)):
                hx,hy=w/2,h/2
                X=t*w if ux==0 else np.full(90,ux*hx); Y=t*h if uy==0 else np.full(90,uy*hy)
                g=lambda d:samp(cx+(X+ux*d)*c-(Y+uy*d)*s,cy+(X+ux*d)*s+(Y+uy*d)*c)
                # inside bright, outside dark
                r+=np.clip(g(-2)-g(2),-10,50).mean() - .15*np.clip(g(4)-48,0,60).mean()
            return r
        for a in np.arange(-1,3.01,.25):
            for dx in range(-14,15,2):
                for dy in range(-14,15,2):
                    v=score(x0+dx,y0+dy,math.radians(a),CW,CH)
                    if v>best[0]:best=(v,x0+dx,y0+dy,a,CW,CH)
        _,bx,by,ba,_,_=best
        for a in np.arange(ba-.25,ba+.26,.125):
            for dx in np.arange(-2,2.1,.5):
                for dy in np.arange(-2,2.1,.5):
                    for w in(CW-2,CW,CW+2):
                        for h in(CH-2,CH,CH+2):
                            v=score(bx+dx,by+dy,math.radians(a),w,h)
                            if v>best[0]:best=(v,bx+dx,by+dy,a,w,h)
        v,cx,cy,a,w,h=best;print(side,i+1,[round(float(z),2) for z in best])
        W,H=int(w*S)+2*MX,int(h*S)+2*MX
        M=cv2.getRotationMatrix2D((cx*S,cy*S),a,1);M[0,2]+=W/2-cx*S;M[1,2]+=H/2-cy*S
        o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderValue=(0,0,0))
        # black out everything outside card (+10px safety), rounded
        m=np.zeros((H,W),np.uint8);e=12;R=70
        p,q,r2,s2=MX-e,MX-e,W-MX+e,H-MX+e
        cv2.rectangle(m,(p+R,q),(r2-R,s2),255,-1);cv2.rectangle(m,(p,q+R),(r2,s2-R),255,-1)
        for X in(p+R,r2-R):
            for Y in(q+R,s2-R):cv2.circle(m,(X,Y),R,255,-1,cv2.LINE_AA)
        o[m==0]=(12,10,10)
        o=cv2.GaussianBlur(o,(0,0),1.2);o=cv2.addWeighted(o,1.4,cv2.GaussianBlur(o,(0,0),2),-.4,0)
        o=cv2.resize(o,None,fx=2000/H,fy=2000/H,interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'{O}/{N[i]}-a12-{side[:-1]}.jpg',o,[1,92]);row.append(cv2.resize(o,(339,440)))
    sheet.append(cv2.hconcat(row[:5]+[row[0]*0]));sheet.append(cv2.hconcat(row[5:]+[row[0]*0]*2))
cv2.imwrite('/home/claude/a12/sheet.jpg',cv2.vconcat(sheet),[1,88])
