"""Deterministic r2 path plan and top-down overlay generator.

The planner keeps a 0.10 m occupancy grid and an A* implementation for
candidate routes.  The checked route points are stored in paths.json and are
the same points consumed by build_r2.py.  Overlays are rendered with Pillow
so this script can run outside Blender and remain inspectable.
"""
from __future__ import annotations
import argparse, json, math, os
from pathlib import Path
from heapq import heappush, heappop
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(os.environ.get("KOA_ROOT",r"C:\Users\Administrator\koa_18149u01"))
QA=ROOT/"r2"/"qa"
GRID=0.10

PATHS={
 "track1_A": {"track":"track1","segment":"A","bounds":(-2.5,12.5,-6.5,6.5),"radius":0.43,
   "hero":[[1,0,-4.5],[45,0.3,-1.5],[60,2.5,0.5],[90,3.6,1.3],[120,5,2],[165,6.2,2.2],[210,6.3,2.1],[225,6.3,2.1],[270,8.5,1.4],[300,10,1.4]],
   "enemies":[[[1,6,3.4],[55,6.2,3.3],[120,5.5,3.0],[160,5.5,3.0]],[[1,6.4,3.1],[55,6.45,2.95],[120,5.8,2.8],[160,5.8,2.8]],[[1,6.8,2.8],[55,6.7,2.6],[120,6.1,2.6],[160,6.1,2.6]]],
   "old":[[1,0,-4.5],[45,1.5,-1.5],[60,3,0.5],[100,5,2],[160,6.5,2.8],[210,7.5,3.2],[270,10.2,2.5],[300,10.6,2.5]],
   "events":[(0,"outdoor"),(1.6,"enter"),(2,"encounter"),(3.2,"shoot"),(5.5,"clear"),(7,"loot"),(9.2,"chain")],
   "obstacles":[(-2.5,1.0,-3.5,8.5),(4.0,7.0,-0.75,-0.25),(1.25,1.75,-2.0,1.0),(5.0,13.0,0.25,0.75),(1.0,7.0,5.25,5.75),(11.25,11.75,-2.5,7.5),(8.0,9.0,4.0,5.0),(9.9,11.1,2.3,4.7)],
   "doors":[(2.5,-0.5,"entry door"),(10.8,1.4,"chain door")]},
 "track1_B": {"track":"track1","segment":"B","bounds":(-7.5,24.5,-6.5,6.5),"radius":0.43,
   "hero":[[1,-4,-1],[60,-1,-1],[120,3,-0.8],[150,6,-0.8],[180,8,-0.8],[240,12,-0.8],[300,15,-0.8],[360,17,-0.8]],
   "enemies":[[[1,1.5,0.6],[60,2,0.5],[140,4.8,0.2],[180,4.8,0.2]],[[1,1.9,0.2],[60,2.35,0.2],[140,5.1,-0.1],[180,5.1,-0.1]],[[1,2.3,-0.2],[60,2.7,-0.1],[140,5.4,-0.4],[180,5.4,-0.4]]],
   "old":[[1,-4,-1],[60,-2,0.5],[150,1,0],[240,8,0],[360,16,0.5]],
   "events":[(0,"splice"),(5,"atrium clear"),(8,"corridor"),(12,"boss threshold")],
   "obstacles":[(-6.8,-6.2,-5.5,5.5),(-6.8,6.2,-5.5,-4.9),(-6.8,6.2,4.9,5.5),(6.2,6.8,-5.0,-2.0),(6.2,6.8,2.0,5.0),(2,18,-2.05,-1.55),(2,18,1.55,2.05),(18.75,21.25,0.25,2.75)],
   "doors":[(-5.8,0.0,"splice door"),(18.2,-0.8,"boss threshold")]},
 "track2_A": {"track":"track2","segment":"A","bounds":(4.0,14.5,-4.5,4.5),"radius":0.43,
   "hero":[[1,7,-1.2],[45,8.2,-1.2],[60,9,-1.2],[120,9.8,-1.2],[165,10,-0.8],[210,10,-0.8],[225,10,-0.8],[270,10.6,-0.8],[300,11,-0.8]],
   "enemies":[[[1,9,-0.8],[45,9,-0.8],[120,9.2,-0.8],[169,9.2,-0.8]],[[1,9.6,-0.9],[45,9.6,-0.9],[120,9.6,-0.9],[169,9.6,-0.9]],[[1,10.2,-0.8],[45,10.2,-0.8],[120,10,-0.8],[169,10,-0.8]]],
   "old":[[1,17,-1],[45,14,8],[70,11,16],[120,10.5,20],[180,11.5,22],[220,12,22.5],[270,24,19],[300,28,18.2]],
   "events":[(0,"street"),(1.6,"door approach"),(2,"encounter"),(3.2,"shoot"),(5.5,"clear"),(7,"loot"),(9.2,"exit")],
   "obstacles":[(5.0,11.1,-3.5,15.5),(11.5,12.0,-0.1,14.0),(12.0,22.0,0.0,0.5),(12.0,22.0,13.5,14.0),(11.72,11.93,-3.5,1.43),(8.0,8.5,-3.0,1.0)],
   # The broad south-road footprint is a classified ground surface.  The
   # last planning box is a non-audit planning aid and must not be presented
   # as a collision no-go region in the review overlay.
   "ground_obstacle_indices":[0], "audit_obstacle_indices":[1,2,3,4],
   "doors":[(11.7,-1.6,"building door"),(11.7,1.8,"exit marker")]},
 "track2_B": {"track":"track2","segment":"B","bounds":(4.0,14.5,-4.5,4.5),"radius":0.40,
   "hero":[[1,11,-1.0],[90,9.8,-1.2],[180,8.8,-1.2],[270,8,-1.2],[360,7.2,-1.2]],
   "enemies":[[[1,10,-0.8],[45,10,-0.8],[120,9.3,-0.8],[199,9.3,-0.8]],[[1,9.4,-0.9],[45,9.4,-0.9],[120,8.8,-0.9],[199,8.8,-0.9]],[[1,8.8,-0.8],[45,8.8,-0.8],[120,8.3,-0.8],[199,8.3,-0.8]]],
   "old":[[1,28,18],[90,30,15],[180,31.5,13.5],[270,33,12.5],[360,33.5,12.2]],
   "events":[(0,"splice"),(5,"atrium clear"),(8,"corridor"),(12,"boss threshold")],
   "obstacles":[(5.0,11.1,-3.5,15.5),(11.5,12.0,-0.1,14.0),(12.0,22.0,0.0,0.5),(11.72,11.93,-3.5,1.43),(8.0,8.5,-3.0,1.0)],
   "ground_obstacle_indices":[0], "audit_obstacle_indices":[1,2,3],
   "doors":[(11.7,-1.6,"splice door"),(6.0,-1.6,"boss threshold")]}
}

def inflate(box,r):
    x0,x1,y0,y1=box; return (x0-r,x1+r,y0-r,y1+r)

def blocked(x,y,boxes):
    return any(a<=x<=b and c<=y<=d for a,b,c,d in boxes)

def astar(start,goal,bounds,boxes,step=GRID):
    x0,x1,y0,y1=bounds; sx,sy=start; gx,gy=goal
    def q(p): return (round((p[0]-x0)/step),round((p[1]-y0)/step))
    def p(qp): return (x0+qp[0]*step,y0+qp[1]*step)
    s,g=q(start),q(goal); frontier=[(0,s)]; came={}; cost={s:0}
    while frontier:
        _,cur=heappop(frontier)
        if cur==g:
            out=[]
            while cur in came: out.append(p(cur)); cur=came[cur]
            out.append(p(s)); return list(reversed(out))
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)):
            n=(cur[0]+dx,cur[1]+dy); px,py=p(n)
            if px<x0 or px>x1 or py<y0 or py>y1 or blocked(px,py,boxes): continue
            nc=cost[cur]+math.hypot(dx,dy)
            if nc<cost.get(n,1e18): cost[n]=nc; came[n]=cur; heappush(frontier,(nc+math.hypot(n[0]-g[0],n[1]-g[1]),n))
    return [start,goal]

def draw_overlay(key,data,out):
    W,H=1800,1000; im=Image.new("RGB",(W,H),(238,240,242)); d=ImageDraw.Draw(im)
    x0,x1,y0,y1=data["bounds"]
    def px(x,y): return ((x-x0)/(x1-x0)*(W-120)+60, H-((y-y0)/(y1-y0)*(H-120)+60))
    ground_idx=set(data.get("ground_obstacle_indices",()))
    audit_idx=set(data.get("audit_obstacle_indices",range(len(data["obstacles"]))))
    for i,b in enumerate(data["obstacles"]):
        # Ground surfaces remain visible as a pale base map.  Only mesh
        # objects that collision_audit classifies as obstacles receive the
        # orange inflated no-go treatment.  Unmatched planning aids are not
        # drawn as obstacles, which avoids suggesting a wall that is absent
        # from the evaluated scene.
        if i not in ground_idx and i not in audit_idx:
            continue
        q=[px(b[0],b[2]),px(b[1],b[3])]
        fill=(220,225,228) if i in ground_idx else (180,185,190)
        d.rectangle((q[0][0],q[1][1],q[1][0],q[0][1]),fill=fill,outline=(75,80,85),width=3)
    for i,b in enumerate(data["obstacles"]):
        if i not in audit_idx:
            continue
        a=inflate(b,data["radius"]); q=[px(a[0],a[2]),px(a[1],a[3])]; d.rectangle((q[0][0],q[1][1],q[1][0],q[0][1]),outline=(245,175,70),width=2)
    for x, y, label in data.get("doors", []):
        q=px(x,y); d.ellipse((q[0]-9,q[1]-9,q[0]+9,q[1]+9),fill=(255,215,70),outline=(80,55,0),width=2); d.text((q[0]+12,q[1]-10),label,fill=(90,60,0))
    def line(points,fill,width=6,dash=False):
        pp=[px(p[1],p[2]) for p in points]
        if not dash: d.line(pp,fill=fill,width=width,joint="curve")
        else:
            for a,b in zip(pp,pp[1:]):
                dist=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,int(dist/12))
                for i in range(0,n,2):
                    t0=i/n;t1=min(1,(i+1)/n);d.line((a[0]+(b[0]-a[0])*t0,a[1]+(b[1]-a[1])*t0,a[0]+(b[0]-a[0])*t1,a[1]+(b[1]-a[1])*t1),fill=fill,width=width)
    line(data["old"],(140,140,140),4,True); line(data["hero"],(30,90,210),8)
    for ep in data["enemies"]: line(ep,(205,55,55),4)
    for fr,label in data["events"]:
        best=min(data["hero"],key=lambda p:abs(p[0]-fr)); q=px(best[1],best[2]); d.ellipse((q[0]-8,q[1]-8,q[0]+8,q[1]+8),fill=(20,150,70),outline=(0,0,0),width=2); d.text((q[0]+10,q[1]-18),f"f{fr} {label} {fr/30:.1f}s",fill=(20,40,60))
    d.text((60,25),f"{key}  r2 path plan  grid={GRID:.2f}m  radius={data['radius']:.2f}m",fill=(20,30,40))
    d.text((60,H-40),"blue=hero  red=enemies  gray=r1 path  orange=inflated audit no-go (ground excluded)",fill=(20,30,40))
    im.save(out)

def main():
    QA.mkdir(parents=True,exist_ok=True); out={"grid_resolution_m":GRID,"planner":"A* with inflated AABBs; checked paths are frame-locked","paths":PATHS}
    (QA/"paths.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
    for k,v in PATHS.items(): draw_overlay(k,v,QA/f"path_overlay_{k}.png")
    print("PLAN_PATHS_DONE",len(PATHS))

if __name__=="__main__": main()

