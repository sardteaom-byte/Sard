import math, json, sys
NIB=17.0; ANG=math.radians(-28)  # nib edge angle
def bez(p0,p1,p2,p3,n=40):
    out=[]
    for i in range(n+1):
        t=i/n;u=1-t
        out.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
                    u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    return out
def stroke(segs, taper_start=0.25, taper_end=0.35, minw=0.25):
    pts=[]
    for s in segs:
        if len(s)==2: s=[s[0],s[0],s[1],s[1]]
        b=bez(*s); pts+= b if not pts else b[1:]
    n=len(pts)-1; polys=[]
    for i in range(n):
        t=(i+.5)/n
        w=1.0
        if t<taper_start: w=minw+(1-minw)*math.sin(t/taper_start*math.pi/2)
        if t>1-taper_end: w=min(w,minw+(1-minw)*math.sin((1-t)/taper_end*math.pi/2))
        vx,vy=math.cos(ANG)*NIB*w/2,math.sin(ANG)*NIB*w/2
        a,b=pts[i],pts[i+1]
        q=[(a[0]+vx,a[1]+vy),(b[0]+vx,b[1]+vy),(b[0]-vx,b[1]-vy),(a[0]-vx,a[1]-vy)]
        area=sum(q[k][0]*q[(k+1)%4][1]-q[(k+1)%4][0]*q[k][1] for k in range(4))
        if area<0: q=q[::-1]
        polys.append(q)
    return polys
def dot(cx,cy,r=6.5):  # rhombus nib dot
    return [[(cx,cy-r),(cx+r*.8,cy),(cx,cy+r),(cx-r*.8,cy)]]
G={
 '١':(60,[stroke([[(34,6),(30,10)],[(30,10),(33,40),(31,70),(26,94)]],0.12,0.45)]),
 '٢':(62,[stroke([[(54,4),(58,16),(50,30),(38,30)],[(38,30),(30,30),(27,26),(25,20)],[(25,20),(28,48),(29,72),(22,94)]],0.18,0.4)]),
 '٣':(72,[stroke([[(64,4),(68,16),(62,30),(52,30)],[(52,30),(46,30),(44,26),(43,19)],[(43,19),(42,30),(32,32),(25,20)],[(25,20),(28,48),(29,72),(22,94)]],0.14,0.38)]),
 '٤':(62,[stroke([[(46,8),(30,0),(14,14),(26,28)],[(26,28),(32,34),(42,36),(48,36)],[(48,36),(22,38),(10,56),(18,74)],[(18,74),(26,90),(44,92),(54,84)]],0.15,0.3)]),
 '٥':(64,[stroke([[(34,34),(14,44),(8,72),(26,84)],[(26,84),(42,94),(58,82),(56,64)],[(56,64),(54,48),(44,36),(34,34)]],0.04,0.04,0.9)]),
}
def path(polys):
    return ''.join('M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in q)+'Z' for q in polys)
out={}
for k,(w,strokes) in G.items():
    polys=[q for s in strokes for q in s]
    out[k]={'w':w,'d':path(polys)}
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False)
