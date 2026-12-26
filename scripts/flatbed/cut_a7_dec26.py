import cv2,numpy as np,math
D='/mnt/user-data/uploads/Pictures/New folder/A7dec26-%s.jpg'
C={'fronts':[(264,372),(754,386),(1240,396),(265,1049),(735,1060),(1237,1067),(255,1725),(750,1747),(1229,1752)],
'backs':[(283,370),(785,390),(1267,397),(280,1055),(766,1077),(1254,1073),(266,1739),(743,1759),(1234,1755)]}
N=['pikachu-038-128-30th-celebration','maushold-146-128-30th-celebration','iron-hands-ex-031-131-prismatic-evolutions','vaporeon-ex-023-131-prismatic-evolutions','zeraora-vmax-041-172-vstar-universe-jp','alolan-exeggutor-v-swsh225-promo','sprigatito-001-015-mcdonalds-2023','snivy-5-25-mcdonalds-2021','litten-15-25-mcdonalds-2021']
import os; O='/home/claude/a7/out';os.makedirs(O,exist_ok=True)
S=4;CW,CH=1488/S,2079/S;MX=246;CWf,CHf=1488,2079
sheet=[]
for side in('fronts','backs'):
    im=cv2.imread(D%side);sm=cv2.resize(im,None,fx=1/S,fy=1/S,interpolation=cv2.INTER_AREA)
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
        if side=='fronts' and i==5: cx,cy,a,w,h=1017.33+13.5,875.67+12.5,.6,372,520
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
        cv2.imwrite(f'{O}/{N[i]}-a7-{side[:-1]}.jpg',o,[1,92]);row.append(cv2.resize(o,(339,440)))
    sheet.append(cv2.hconcat(row[:5]+[row[0]*0]));sheet.append(cv2.hconcat(row[5:]+[row[0]*0]*2))
cv2.imwrite('/home/claude/a7/sheet.jpg',cv2.vconcat(sheet),[1,88])
