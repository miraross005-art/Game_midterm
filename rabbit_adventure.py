# Import Library
import tkinter as tk
import math, random, time

# ─────────────────────────  stock memerise  ──────────────────────────────────────
W, H     = 800, 500
FPS      = 60
TILE     = 40
GRAVITY  = 0.50
JUMP1    = -11.0
JUMP2    = -9.0
SPD      = 4.2
FRICTION = 0.78

COLS = W // TILE   # 20
ROWS = H // TILE   # 12 
# ────────────────────────  level definitions  ────────────────────────────────
# '#' platform   'C' carrot   'P' player-start   'X' exit-portal
# 'S' spike 
#      'W' wolf     '~' moving-platform row hint (ignored in parser)

# map 10
LEVEL_MAPS = [
# 0 ─ Sunny Meadow
# for string
"""
....................
....................
......C.....C.......
...########.........
....................
.C..............C...
.######.....#####...
....................
....C...C...........
.######.....######..
P.................X.
####################
""",
# 1 ─ Breezy Hills
"""
....................
......C.............
....#####...........
..C.............C...
.######....######...
....................
...C....C....C......
..####..####.####...
....................
.C..............C...
P#####....####...X..
####################
""",
# 2 ─ Cloudy Cliffs
"""
....................
..C.......C.........
..####....####......
....................
......C.....C.......
......###...###.....
..C.............C...
..####......####....
....................
...W............W...
P..####..####....X..
####################
""",
# 3 ─ Autumn Forest
"""
....................
....C.....C.....C...
....##....##....##..
....................
.C..............C...
.######..#######....
....................
....C....C....C.....
....##...##...##....
...W.....W..........
P..####.####.####.X.
####################
""",
# 4 ─ Rainy Valley
"""
....................
.C...C...C...C......
.##..##..##..##.....
....................
......C......C......
..W...######.W......
..####...........##.
....................
....C...C...C.......
....##S.##..##S.....
P...............X...
####################
""",
# 5 ─ Spooky Caves
"""
....................
.C.....C.....C......
.##....##....##.....
.....W.....W........
.....##....##.......
.C..............C...
.#######..#######...
....................
...C....C....C......
...##S..##S..##.....
P..W.........W...X..
####################
""",
# 6 ─ Frozen Tundra
"""
....................
.C.....C......C.....
.##....###....##....
..W........W........
..####.....####.....
..C.............C...
..####.....#####....
....................
....C.....C.C.......
....##SSSS##.##.....
P...W...........W.X.
####################
""",
# 7 ─ Sky Ruins
"""
....................
..C....C....C.......
..##...##...##......
....W......W........
....###....###......
..C..............C..
..####.....######...
....................
.C..C..C..C..C......
.##.##.##S##.##.....
P..W..W.....W....X..
####################
""",
# 8 ─ Volcano Peak
"""
....................
...C....C....C......
...##...##...##.....
.W.....W......W.....
.###...###....###...
.C...............C..
.######...########..
....................
..C....C...C........
..##SSS##..##SSS....
P..W...............X
####################
""",
# 9 ─ Rainbow Castle (finale)
"""
....................
.C.C.C.C.C.C.C.C....
.##.##.##.##.##.##..
..W...W...W...W.....
..###.###.###.###...
.C...............C..
.########.########..
....................
.C..C..C..C..C......
.##S##S##S##S##.....
P..W..W..W..W....X..
####################
""",
]
# list
LEVEL_NAMES = [
    "Sunny Meadow", "Breezy Hills", "Cloudy Cliffs", "Autumn Forest",
    "Rainy Valley",  "Spooky Caves", "Frozen Tundra", "Sky Ruins",
    "Volcano Peak",  "Rainbow Castle"
]

# sky gradient pairs  (top, bottom)
SKY_COLORS = [
    ("#87CEEB","#E0F4FF"),  # 0 sunny
    ("#B0D4F1","#E8F4FD"),  # 1 breezy
    ("#C9D6E3","#EAF0F6"),  # 2 cloudy
    ("#E8A87C","#F7D7A0"),  # 3 autumn
    ("#607D8B","#90A4AE"),  # 4 rainy
    ("#1A1A2E","#2D2B55"),  # 5 spooky
    ("#A8D8EA","#DCEEFB"),  # 6 frozen
    ("#3A1C71","#D76D77"),  # 7 sky ruins
    ("#FF512F","#F09819"),  # 8 volcano
    ("#4776E6","#8E54E9"),  # 9 castle
]

GROUND_COLORS = [
    "#5D8A3C","#6B9E45","#7A8A6E","#8B6914",
    "#546E7A","#2C2C54","#B0BEC5","#4A235A",
    "#BF360C","#7B1FA2",
]

# ─────────────────────────  mixcolor  ────────────────────────────────────────

def hex_lerp(c1, c2, t):
    r1,g1,b1 = int(c1[1:3],16), int(c1[3:5],16), int(c1[5:7],16)
    r2,g2,b2 = int(c2[1:3],16), int(c2[3:5],16), int(c2[5:7],16)
    r = int(r1+(r2-r1)*t); g = int(g1+(g2-g1)*t); b = int(b1+(b2-b1)*t)
    return f"#{r:02x}{g:02x}{b:02x}"

def overlap(ax,ay,aw,ah, bx,by,bw,bh):
    return ax<bx+bw and ax+aw>bx and ay<by+bh and ay+ah>by

# ─────────────────────────  create rabbit  ───────────────────────────────────────

class Rabbit:
    W, H = 28, 32
    # create new rabbit when die
    def __init__(self, x, y):
        self.x=float(x); self.y=float(y)
        self.dx=0.0; self.dy=0.0
        self.on_ground=False
        self.jumps_left=2
        self.dir=1
        self.anim=0
        self.invuln=0
        self.alive=True

class Wolf:
    W, H = 32, 30
    def __init__(self, x, y, spd=1.6):
        self.x=float(x); self.y=float(y)
        self.dx=spd; self.dy=0.0
        self.on_ground=False
        self.anim=0

class Carrot:
    W, H = 20, 26
    def __init__(self, x, y):
        self.x=x; self.y=y; self.col=False; self.bob=random.uniform(0,math.pi*2)

class Platform:
    def __init__(self, x, y, spike=False):
        self.x=x; self.y=y; self.w=TILE; self.h=TILE; self.spike=spike

class Portal:
    W, H = 36, 48
    def __init__(self, x, y):
        self.x=x; self.y=y

# ─────────────────────────  main game class  ─────────────────────────────────

class RabbitGame:
    def __init__(self, root):
        self.root=root
        self.root.title("🐰 Bunny Hop Adventure")
        self.root.resizable(False,False)
        self.canvas=tk.Canvas(root,width=W,height=H,
                              bg="#000",highlightthickness=0)
        self.canvas.pack()
        self.keys=set()
        self.root.bind("<KeyPress>",   self._kd)
        self.root.bind("<KeyRelease>", self._ku)

        self.level_idx  = 0
        self.lives      = 3
        self.score      = 0
        self.state      = "menu"
        self.tick       = 0
        self.particles  = []

        # floating clouds / background elements
        self.clouds = [(random.randint(0,W), random.randint(20,180),
                        random.uniform(0.3,0.8), random.randint(30,70))
                       for _ in range(8)]
        self.stars_bg = [(random.randint(0,W), random.randint(0,H//2),
                          random.uniform(0.5,1.5))
                         for _ in range(60)]

        self._build(0)
        self._loop()

    # ── input ────────────────────────────────────────────────────────────────
    def _kd(self, e):
        self.keys.add(e.keysym.lower())
        if self.state=="menu" and e.keysym in ("Return","space"):
            self._start()
        elif self.state=="pause" and e.keysym=="Escape":
            self.state="play"
        elif self.state=="play" and e.keysym=="Escape":
            self.state="pause"
        elif self.state=="play" and e.keysym.lower()=="r":
            self._build(self.level_idx)
        elif self.state in ("dead","levelwin","win") and e.keysym in ("Return","space"):
            if   self.state=="win":    self._reset()
            elif self.state=="dead":   self._reset()
            elif self.state=="levelwin":
                self.level_idx+=1
                self._build(self.level_idx)
                self.state="play"
        # jump
        if self.state=="play" and e.keysym in ("Up","w","space"):
            p=self.rabbit
            if p.jumps_left>0:
                p.dy = JUMP1 if p.jumps_left==2 else JUMP2
                p.jumps_left-=1
                p.on_ground=False
                self._spawn_particles(p.x+Rabbit.W//2,p.y+Rabbit.H,
                                      "#ffffff",8,vspeed=-1)

    def _ku(self, e): self.keys.discard(e.keysym.lower())
    def _held(self,*ks): return any(k in self.keys for k in ks)

    # ── level building ───────────────────────────────────────────────────────
    def _build(self, idx):
        self.platforms=[]; self.carrots=[]; self.wolves=[]; self.portal=None
        grid=[row for row in LEVEL_MAPS[idx].strip().split("\n")]
        for r,row in enumerate(grid):
            for c,ch in enumerate(row):
                x,y=c*TILE, r*TILE
                if ch=='#': self.platforms.append(Platform(x,y))
                elif ch=='S': self.platforms.append(Platform(x,y,spike=True))
                elif ch=='C': self.carrots.append(Carrot(x+10,y+6))
                elif ch=='X': self.portal=Portal(x+2,y-8)
                elif ch=='W': self.wolves.append(Wolf(x,y-Wolf.H+TILE))
                elif ch=='P': self.rabbit=Rabbit(x,y-Rabbit.H+TILE)
        self.state="play"
        self.particles=[]

    def _start(self):
        self._reset()

    def _reset(self):
        self.level_idx=0; self.lives=3; self.score=0
        self._build(0)

    def _solid(self): return [p for p in self.platforms if not p.spike]

    # ── physics ──────────────────────────────────────────────────────────────
    def _resolve(self, ent, ew, eh):
        for p in self._solid():
            if not overlap(ent.x,ent.y,ew,eh, p.x,p.y,p.w,p.h): continue
            ox=min(ent.x+ew,p.x+p.w)-max(ent.x,p.x)
            oy=min(ent.y+eh,p.y+p.h)-max(ent.y,p.y)
            if ox<oy:
                ent.x+=ox if ent.x<p.x else -ox; ent.dx=0
            else:
                if ent.y<p.y:
                    ent.y-=oy; ent.dy=0; ent.on_ground=True
                else:
                    ent.y+=oy; ent.dy=0

    def _update(self):
        if self.state!="play": return
        self.tick+=1
        rb=self.rabbit

        # ---- rabbit movement ----
        rb.on_ground=False
        if self._held("left","a"):  rb.dx-=1.4; rb.dir=-1
        if self._held("right","d"): rb.dx+=1.4; rb.dir=1
        rb.dx*=FRICTION
        rb.dx=max(-SPD,min(SPD,rb.dx))
        rb.dy+=GRAVITY
        rb.dy=min(rb.dy,18)

        rb.x+=rb.dx; rb.y+=rb.dy
        self._resolve(rb,Rabbit.W,Rabbit.H)

        if rb.on_ground: rb.jumps_left=2
        rb.x=max(0,min(rb.x,W-Rabbit.W))
        if rb.y>H+60: self._die(); return

        if rb.invuln>0: rb.invuln-=1
        rb.anim+=1

        # ---- spikes ----
        for p in self.platforms:
            if p.spike and rb.invuln==0:
                if overlap(rb.x,rb.y,Rabbit.W,Rabbit.H, p.x,p.y+8,p.w,p.h-8):
                    self._die(); return

        # ---- carrots ----
        for c in self.carrots:
            if not c.col and overlap(rb.x,rb.y,Rabbit.W,Rabbit.H,
                                     c.x,c.y,Carrot.W,Carrot.H):
                c.col=True; self.score+=10
                self._spawn_particles(c.x+10,c.y+13,"#FF6600",12,vspeed=-3)

        # ---- portal ----
        remaining=sum(1 for c in self.carrots if not c.col)
        if self.portal and remaining==0:
            px,py=self.portal.x,self.portal.y
            if overlap(rb.x,rb.y,Rabbit.W,Rabbit.H, px,py,Portal.W,Portal.H):
                self.score+=50+self.lives*20
                if self.level_idx>=9:
                    self.state="win"
                else:
                    self.state="levelwin"
                return

        # ---- wolves ----
        for w in self.wolves:
            w.on_ground=False
            w.dy+=GRAVITY*0.9
            w.x+=w.dx; w.y+=w.dy
            self._resolve(w,Wolf.W,Wolf.H)
            if w.x<0 or w.x+Wolf.W>W: w.dx*=-1
            w.anim+=1
            if rb.invuln==0 and overlap(rb.x,rb.y,Rabbit.W,Rabbit.H,
                                         w.x,w.y,Wolf.W,Wolf.H):
                self._die(); return

        # ---- clouds move ----
        self.clouds=[(x+spd if x<W+80 else -80,y,spd,r)
                     for x,y,spd,r in self.clouds]

        # ---- particles ----
        alive=[]
        for p in self.particles:
            p['x']+=p['dx']; p['y']+=p['dy']; p['dy']+=0.18
            p['life']-=1
            if p['life']>0: alive.append(p)
        self.particles=alive

    def _die(self):
        rb=self.rabbit
        self._spawn_particles(rb.x+Rabbit.W//2, rb.y+Rabbit.H//2,
                              "#FF4444",20,vspeed=-4)
        self.lives-=1
        if self.lives<=0:
            self.state="dead"
        else:
            self._build(self.level_idx)

    def _spawn_particles(self,x,y,color,n=10,vspeed=-2):
        for _ in range(n):
            self.particles.append({
                'x':x,'y':y,
                'dx':random.uniform(-3,3),
                'dy':random.uniform(vspeed-1,vspeed+1),
                'color':color,
                'life':random.randint(18,35),
                'maxlife':35
            })

    # ── drawing screen ──────────────────────────────────────────────────────────────
    def _draw(self):
        c=self.canvas; c.delete("all")
        idx=self.level_idx
        t1,t2=SKY_COLORS[idx]

        # sky gradient
        bands=20
        for i in range(bands):
            col=hex_lerp(t1,t2,i/bands)
            c.create_rectangle(0,i*(H//bands),W,(i+1)*(H//bands)+1,
                                fill=col,outline="")

        # night levels: draw stars
        if idx in (5,7,8,9):
            for sx,sy,sz in self.stars_bg:
                twinkle=0.5+0.5*math.sin(self.tick*0.05+sz)
                br=int(200+55*twinkle)
                col=f"#{br:02x}{br:02x}{br:02x}"
                c.create_oval(sx-sz*0.5,sy-sz*0.5,sx+sz*0.5,sy+sz*0.5,
                              fill=col,outline="")

        # sun or moon
        if idx<5:
            self._draw_sun(c)
        elif idx==5:
            self._draw_moon(c)
        else:
            self._draw_moon(c, glow=(idx in(7,9)))

        # clouds
        for cx2,cy,spd,r in self.clouds:
            self._draw_cloud(c,cx2,cy,r,idx)

        # distant mountains / scenery
        self._draw_scenery(c,idx)

        # platforms m
        gc=GROUND_COLORS[idx]
        for p in self.platforms:
            if p.spike:
                self._draw_spike(c,p.x,p.y)
            else:
                self._draw_platform(c,p.x,p.y,gc,idx)

        # carrots animate
        remaining=sum(1 for cr in self.carrots if not cr.col)
        for cr in self.carrots:
            if not cr.col:
                bob=math.sin(self.tick*0.07+cr.bob)*4
                self._draw_carrot(c,cr.x,cr.y+bob)

        # portal
        if self.portal and remaining==0:
            self._draw_portal(c,self.portal.x,self.portal.y)

        # show  carrot 
        if remaining>0 and self.portal:
            px,py=self.portal.x,self.portal.y
            c.create_text(px+Portal.W//2,py-14,
                          text=f"{remaining}🥕",
                          font=("Arial",10,"bold"),fill="#ffffff")

        # manage wolves
        for w in self.wolves:
            self._draw_wolf(c,w)

        # particles
        for p in self.particles:
            alpha=p['life']/p['maxlife']
            sz=max(1,int(4*alpha))
            c.create_oval(p['x']-sz,p['y']-sz,p['x']+sz,p['y']+sz,
                          fill=p['color'],outline="")

        # blinking effect rabbit die
        rb=self.rabbit
        if rb.invuln==0 or (self.tick//4)%2==0:
            self._draw_rabbit(c,rb)

        # show infor
        self._draw_hud(c,idx)

        # overlays
        if   self.state=="menu":     self._draw_menu(c)
        elif self.state=="pause":    self._draw_overlay(c,"⏸  PAUSED","Press Esc to continue\nR = restart level")
        elif self.state=="dead":     self._draw_overlay(c,"💀 GAME OVER",f"Score: {self.score}\n\nPress Enter / Space to retry")
        elif self.state=="levelwin": self._draw_overlay(c,f"🎉 Level {idx+1} Clear!",
                                                        f"Score: {self.score}\n\nPress Enter / Space for next level")
        elif self.state=="win":      self._draw_overlay(c,"🏆 YOU WIN! 🏆",
                                                        f"All 10 levels complete!\nFinal Score: {self.score}\n\nPress Enter to play again")

    # ── individual draw routines ─────────────────────────────────────────────

    def _draw_sun(self,c):
        sx,sy=680,60
        for r in range(55,35,-4):
            alpha=0.12*(55-r)/20
            br=int(255*alpha); col=f"#ffff{br:02x}"
            c.create_oval(sx-r,sy-r,sx+r,sy+r,fill="#FFE066",outline="")
        c.create_oval(sx-32,sy-32,sx+32,sy+32,fill="#FFD700",outline="")
        # rays
        for i in range(12):
            a=math.pi*2*i/12+self.tick*0.005
            c.create_line(sx+38*math.cos(a),sy+38*math.sin(a),
                          sx+52*math.cos(a),sy+52*math.sin(a),
                          fill="#FFD700",width=2)

    def _draw_moon(self,c,glow=False):
        mx,my=680,70
        if glow:
            c.create_oval(mx-45,my-45,mx+45,my+45,fill="#9966CC",outline="")
        c.create_oval(mx-30,my-30,mx+30,my+30,fill="#FFFDE7",outline="")
        c.create_oval(mx-10,my-34,mx+30,my+26,fill=SKY_COLORS[self.level_idx][0],outline="")
        # craters
        for cx2,cy,r in ((mx-12,my+8,4),(mx+8,my-10,3),(mx-5,my-18,2)):
            c.create_oval(cx2-r,cy-r,cx2+r,cy+r,fill="#E0D7B0",outline="")

    def _draw_cloud(self,c,x,y,r,idx):
        if idx in (5,8): return   # no clouds in night/volcano
        col="#ffffff" if idx<6 else "#ccddff"
        for ox,oy,rr in [(0,0,r),(r*0.6,-r*0.3,r*0.7),(-r*0.6,-r*0.3,r*0.7),(r*1.1,r*0.1,r*0.5),(-r*1.1,r*0.1,r*0.5)]:
            c.create_oval(x+ox-rr,y+oy-rr*0.65,x+ox+rr,y+oy+rr*0.65,
                          fill=col,outline="")

    def _draw_scenery(self,c,idx):
        # distant layered hills / buildings
        hill_cols = ["#4a7c3f","#5a8f4b","#3d6b35","#7a5c2e",
                     "#4a6670","#1a1a3e","#7a9baa","#6b3275",
                     "#8b2500","#5b2d8e"]
        hc=hill_cols[idx]
        hc2=hex_lerp(hc,"#000000",0.25)
        pts=[]
        seed=idx*137
        for i in range(0,W+40,20):
            nh=random.Random(seed+i).randint(60,160)
            pts+=[i,H-nh]
        pts=[0,H]+pts+[W,H]
        c.create_polygon(pts,fill=hc2,outline="")
        pts2=[]
        for i in range(0,W+40,20):
            nh=random.Random(seed+i+1000).randint(30,100)
            pts2+=[i,H-nh]
        pts2=[0,H]+pts2+[W,H]
        c.create_polygon(pts2,fill=hc,outline="")

    def _draw_platform(self,c,x,y,gc,idx):
        # top face
        top=hex_lerp(gc,"#ffffff",0.18)
        c.create_rectangle(x,y,x+TILE,y+TILE,fill=gc,outline="")
        c.create_rectangle(x,y,x+TILE,y+6,fill=top,outline="")
        # side shading
        dark=hex_lerp(gc,"#000000",0.3)
        c.create_rectangle(x+TILE-3,y,x+TILE,y+TILE,fill=dark,outline="")
        c.create_line(x,y,x+TILE,y,fill=hex_lerp(top,"#ffffff",0.3),width=1)
        # theme detail
        if idx in (0,1): # grass
            for gx in range(x+4,x+TILE-2,8):
                c.create_line(gx,y,gx+3,y-5,fill="#2E7D32",width=2)
        elif idx==5:  # spooky: purple glow edge
            c.create_rectangle(x,y,x+TILE,y+3,fill="#7B1FA2",outline="")
        elif idx==6:  # ice
            c.create_rectangle(x,y,x+TILE,y+4,fill="#B3E5FC",outline="")
        elif idx==8:  # lava
            if self.tick%40<20:
                c.create_line(x+10,y,x+10,y-4,fill="#FF5722",width=2)

    def _draw_spike(self,c,x,y):
        for i in range(TILE//10):
            bx=x+i*10+2
            c.create_polygon(bx,y+TILE,bx+5,y+6,bx+10,y+TILE,
                             fill="#B0BEC5",outline="#78909C",width=1)

    def _draw_carrot(self,c,x,y):
        # body
        c.create_polygon(x+10,y+2, x+18,y+18, x+2,y+18,
                         fill="#FF6600",outline="#E55200",width=1)
        # leaves
        for lx,ly,lx2,ly2 in [(x+10,y+2,x+5,y-8),(x+10,y+2,x+10,y-10),(x+10,y+2,x+15,y-8)]:
            c.create_line(lx,ly,lx2,ly2,fill="#2E7D32",width=2)
        # highlight
        c.create_oval(x+6,y+5,x+10,y+10,fill="#FF8C42",outline="")

    def _draw_portal(self,c,x,y):
        t=self.tick
        cx2=x+Portal.W//2; cy=y+Portal.H//2
        # outer glow rings
        for r,alpha in [(28,0.15),(22,0.3),(16,0.6)]:
            pulse=r+int(3*math.sin(t*0.1))
            cols=["#00E5FF","#7C4DFF","#E040FB"]
            col=cols[int(t//10)%3]
            c.create_oval(cx2-pulse,cy-pulse*1.3,cx2+pulse,cy+pulse*1.3,
                          fill=col,outline="")
        # center
        c.create_oval(cx2-10,cy-13,cx2+10,cy+13,fill="#ffffff",outline="")
        # star symbol
        for i in range(6):
            a=math.pi*2*i/6+t*0.05
            c.create_line(cx2,cy,cx2+9*math.cos(a),cy+9*math.sin(a),
                          fill="#FFD700",width=2)

    def _draw_wolf(self,c,w):
        x=int(w.x); y=int(w.y)
        d=1 if w.dx>=0 else -1
        def fx(v): return x+Wolf.W//2+(v if d>0 else -v)
        t=w.anim
        # body
        c.create_oval(fx(-12),y+10,fx(12),y+Wolf.H,fill="#616161",outline="#424242")
        # head
        c.create_oval(fx(5),y+2,fx(22),y+18,fill="#757575",outline="#424242")
        # ear
        c.create_polygon(fx(8),y+4,fx(12),y-6,fx(16),y+4,fill="#757575",outline="")
        c.create_polygon(fx(9),y+4,fx(12),y-3,fx(15),y+4,fill="#EF9A9A",outline="")
        # eye
        c.create_oval(fx(13),y+6,fx(17),y+10,fill="#F44336",outline="")
        c.create_oval(fx(14),y+7,fx(16),y+9,fill="#000",outline="")
        # nose / mouth
        c.create_oval(fx(18),y+11,fx(21),y+13,fill="#212121",outline="")
        # legs animate
        leg=int(4*math.sin(t*0.2))
        c.create_line(fx(-6),y+Wolf.H,fx(-6)+leg,y+Wolf.H+8,fill="#616161",width=4)
        c.create_line(fx(4),y+Wolf.H,fx(4)-leg,y+Wolf.H+8,fill="#616161",width=4)
        # tail
        c.create_line(fx(-12),y+20,fx(-22),y+14,fill="#9E9E9E",width=4)

    def _draw_rabbit(self,c,rb):
        x=int(rb.x); y=int(rb.y)
        d=rb.dir
        def fx(v): return x+Rabbit.W//2+(v*d)
        t=rb.anim
        hop=abs(int(3*math.sin(t*0.25))) if abs(rb.dx)>0.5 else 0

        # shadow
        c.create_oval(x+2,y+Rabbit.H-3,x+Rabbit.W-2,y+Rabbit.H+3,
                      fill="#000000",outline="",stipple="gray25")

        # body
        c.create_oval(fx(-11),y+10-hop,fx(11),y+Rabbit.H-2-hop,
                      fill="#F5F5F5",outline="#E0E0E0")
        # head
        c.create_oval(fx(3),y+1-hop,fx(16),y+16-hop,
                      fill="#FFFFFF",outline="#E0E0E0")
        # ears
        ear_sway=int(2*math.sin(t*0.15))
        c.create_polygon(fx(7),y+3-hop,fx(7)+ear_sway,y-14-hop,
                         fx(11)+ear_sway,y-14-hop,fx(12),y+3-hop,
                         fill="#FFFFFF",outline="#BDBDBD")
        c.create_polygon(fx(8),y+3-hop,fx(8)+ear_sway,y-11-hop,
                         fx(10)+ear_sway,y-11-hop,fx(11),y+3-hop,
                         fill="#FFCDD2",outline="")
        c.create_polygon(fx(13),y+3-hop,fx(13)+ear_sway+3,y-12-hop,
                         fx(16)+ear_sway+3,y-12-hop,fx(16),y+3-hop,
                         fill="#FFFFFF",outline="#BDBDBD")
        c.create_polygon(fx(14),y+3-hop,fx(14)+ear_sway+3,y-9-hop,
                         fx(15)+ear_sway+3,y-9-hop,fx(16),y+3-hop,
                         fill="#FFCDD2",outline="")
        # eye
        c.create_oval(fx(11),y+5-hop,fx(15),y+9-hop,fill="#212121",outline="")
        c.create_oval(fx(12),y+5-hop,fx(13),y+7-hop,fill="#FFFFFF",outline="")
        # nose & cheeks
        c.create_oval(fx(14),y+10-hop,fx(16),y+12-hop,fill="#FF80AB",outline="")
        c.create_oval(fx(10),y+10-hop,fx(14),y+13-hop,fill="#FFCDD2",outline="")
        # tail
        c.create_oval(fx(-13),y+12-hop,fx(-7),y+18-hop,fill="#FFFFFF",outline="")
        # legs
        leg=int(5*math.sin(t*0.25))
        c.create_oval(fx(-8),y+Rabbit.H-10+leg,fx(-2),y+Rabbit.H-2+leg,
                      fill="#F5F5F5",outline="#E0E0E0")
        c.create_oval(fx(2),y+Rabbit.H-10-leg,fx(8),y+Rabbit.H-2-leg,
                      fill="#F5F5F5",outline="#E0E0E0")

    def _draw_hud(self,c,idx):
        # semi-transparent bar
        c.create_rectangle(0,0,W,44,fill="#000000",outline="",stipple="gray50")
        # level name
        c.create_text(W//2,12,text=f"Level {idx+1} — {LEVEL_NAMES[idx]}",
                      font=("Arial",13,"bold"),fill="#FFD700",anchor="n")
        # lives
        hearts="❤ "*self.lives+"🖤"*(3-self.lives)
        c.create_text(12,8,text=hearts,font=("Arial",13),fill="#FF4081",anchor="nw")
        # score
        c.create_text(W-12,8,text=f"⭐ {self.score}",
                      font=("Arial",13,"bold"),fill="#FFD700",anchor="ne")
        # carrot progress
        total=len(self.carrots)
        got=sum(1 for cr in self.carrots if cr.col)
        c.create_text(W//2,28,text=f"🥕 {got}/{total}",
                      font=("Arial",11),fill="#FF8C00",anchor="n")

    def _draw_menu(self,c):
        # dark overlay
        c.create_rectangle(0,0,W,H,fill="#000000",stipple="gray50",outline="")
        # title card
        c.create_rectangle(W//2-210,H//2-160,W//2+210,H//2+170,
                           fill="#1B2838",outline="#FFD700",width=3)
        # title
        c.create_text(W//2,H//2-120,text="🐰 BUNNY HOP",
                      font=("Arial",34,"bold"),fill="#FFD700")
        c.create_text(W//2,H//2-80,text="Adventure",
                      font=("Arial",18,"italic"),fill="#FFF9C4")
        # instructions
        lines=[
            ("← → / A D","Move"),
            ("↑ / W / Space","Jump (×2 = double jump)"),
            ("R","Restart level"),
            ("Esc","Pause"),
        ]
        for i,(k,v) in enumerate(lines):
            yy=H//2-42+i*30
            c.create_text(W//2-60,yy,text=k,font=("Arial",12,"bold"),fill="#64B5F6",anchor="e")
            c.create_text(W//2-50,yy,text=v,font=("Arial",12),fill="#E3F2FD",anchor="w")
        # goal
        c.create_text(W//2,H//2+84,
                      text="Collect all 🥕 carrots → reach the ✨ portal!\nAvoid 🐺 wolves and spikes.",
                      font=("Arial",11),fill="#A5D6A7",justify="center")
        # blink start
        if (self.tick//25)%2==0:
            c.create_text(W//2,H//2+140,text="▶  Press ENTER or SPACE to start",
                          font=("Arial",13,"bold"),fill="#FFD700")

    def _draw_overlay(self,c,title,body):
        c.create_rectangle(0,0,W,H,fill="#000000",stipple="gray50",outline="")
        c.create_rectangle(W//2-220,H//2-110,W//2+220,H//2+110,
                           fill="#1B2838",outline="#FFD700",width=3)
        c.create_text(W//2,H//2-70,text=title,
                      font=("Arial",22,"bold"),fill="#FFD700")
        c.create_text(W//2,H//2+10,text=body,
                      font=("Arial",13),fill="#E3F2FD",justify="center")

    # ── main loop ────────────────────────────────────────────────────────────
    def _loop(self):
        self.tick+=1
        self._update()
        self._draw()
        self.root.after(1000//FPS,self._loop)


# ─────────────────────────  entry point  ─────────────────────────────────────
def main():
    root=tk.Tk()
    root.configure(bg="#000")
    game=RabbitGame(root)
    root.mainloop()

if __name__=="__main__":
    main()
