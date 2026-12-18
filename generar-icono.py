import cairocffi as cairo, math, sys
def draw(S, maskable=False, path='o.png'):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S);c=cairo.Context(s);c.scale(S/1024,S/1024)
    # background
    if maskable: c.rectangle(0,0,1024,1024)
    else:
        r=220;c.new_sub_path();c.arc(1024-r,r,r,-math.pi/2,0);c.arc(1024-r,1024-r,r,0,math.pi/2);c.arc(r,1024-r,r,math.pi/2,math.pi);c.arc(r,r,r,math.pi,1.5*math.pi);c.close_path()
    g=cairo.RadialGradient(380,300,60,512,512,760);g.add_color_stop_rgb(0,0x36/255,0x2a/255,0x3d/255);g.add_color_stop_rgb(1,0x17/255,0x12/255,0x1a/255);c.set_source(g);c.fill()
    if maskable: c.translate(512,530);c.scale(.76,.76);c.translate(-512,-512)
    c.save();c.translate(500,500);c.rotate(math.radians(-7))
    W,H=520,620;x0,y0=-W/2,-H/2
    # shadow
    c.set_source_rgba(0,0,0,.45);rr(c,x0+18,y0+26,W,H,34);c.fill()
    c.set_source_rgb(1,.992,.965);rr(c,x0,y0,W,H,34);c.fill()
    # ruled lines
    c.set_line_width(5);c.set_source_rgb(.80,.86,.92)
    for i in range(7):
        y=y0+120+i*70;c.move_to(x0+30,y);c.line_to(x0+W-30,y);c.stroke()
    # margin
    c.set_source_rgb(.91,.26,.16);c.set_line_width(8);c.move_to(x0+96,y0);c.line_to(x0+96,y0+H);c.stroke()
    # spiral rings
    for i in range(6):
        y=y0+70+i*96;c.set_source_rgb(.13,.11,.15);c.arc(x0,y,20,0,2*math.pi);c.fill();c.set_source_rgb(.75,.75,.78);c.set_line_width(7);c.arc(x0-6,y,26,math.pi*.55,math.pi*1.45);c.stroke()
    # lyric lines with highlights
    rows=[(0,300,'#ffe14d'),(1,250,'#ff8ccb'),(2,320,'#ffe14d'),(3,230,'#5fdcec'),(4,290,'#ff8ccb')]
    for i,lw,hl in rows:
        y=y0+120+i*70-22
        hx=x0+130+lw-110
        c.set_source_rgba(*hexc(hl),.95);rr(c,hx-8,y-24,130,44,10);c.fill()
        c.set_source_rgb(.16,.13,.18);c.set_line_width(14);c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x0+135,y);c.line_to(x0+130+lw,y);c.stroke()
    c.restore()
    # marker word
    c.save();c.translate(400,700);c.rotate(math.radians(-8))
    c.select_font_face('Permanent Marker');c.set_font_size(150)
    xb,yb,ew,eh,_,_=c.text_extents('rap');c.move_to(-ew/2-xb,0)
    c.text_path('rap');c.set_source_rgb(.11,.09,.12);c.set_line_width(26);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(1,.88,.3);c.fill()
    c.restore()
    c.save();c.translate(560,870);c.rotate(math.radians(-8))
    c.select_font_face('Permanent Marker');c.set_font_size(230)
    xb,yb,ew,eh,_,_=c.text_extents('flow');c.move_to(-ew/2-xb,0)
    c.text_path('flow');c.set_source_rgb(.11,.09,.12);c.set_line_width(30);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(1,.36,.25);c.fill()
    c.restore()
    s.write_to_png(path)
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def hexc(h):return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
import os;os.makedirs('icons',exist_ok=True)
draw(1024,False,'icons/icon-1024.png')
for n in (512,192):draw(n,False,f'icons/icon-{n}.png')
for n in (512,192):draw(n,True,f'icons/maskable-{n}.png')
draw(180,True,'icons/apple-touch-icon.png');draw(64,False,'icons/favicon-64.png')
