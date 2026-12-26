# the land of the map seen from above, five kinds, lying (L) and standing (P). a unit of the game is a centimetre
def noisy(c1,c2,sc=2.2):
    k=bpy.data.materials.new('n');k.use_nodes=True;n=k.node_tree;L=n.links.new;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.92;b.inputs['Sheen Weight'].default_value=.25;t=n.nodes.new('ShaderNodeTexCoord');N=n.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=sc;N.inputs['Detail'].default_value=3;L(t.outputs['Object'],N.inputs['Vector']);r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.38;r.color_ramp.elements[1].position=.62;r.color_ramp.elements[0].color=hx(c1);r.color_ramp.elements[1].color=hx(c2);L(N.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
    M2=n.nodes.new('ShaderNodeTexNoise');M2.inputs['Scale'].default_value=sc*7;L(t.outputs['Object'],M2.inputs['Vector']);q=n.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.3;q.inputs['Distance'].default_value=.03;L(M2.outputs[0],q.inputs['Height']);L(q.outputs[0],b.inputs['Normal']);return k
PM=math.radians(52)
def slab(rx,ry,z0,z1,mt,seed=1.,bv=.05,k=1.):
    """a blob with round edges; ry is given as it looks in the picture"""
    cu=bpy.data.curves.new('b','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';H_=(z1-z0)/2;cu.extrude=max(.001,H_-bv);cu.bevel_depth=bv;cu.bevel_resolution=5;n=22;q=cu.splines.new('BEZIER');q.bezier_points.add(n-1);q.use_cyclic_u=True;cu.resolution_u=10
    for j in range(n):
        a=TAU*j/n;ex=(1+.05*math.sin(j*2.3+seed)),(1+.09*math.sin(j*1.7+seed*2));p=q.bezier_points[j];p.co=(math.cos(a)*rx*ex[0]*k,math.sin(a)*ry*ex[1]*k/math.sin(PM),0);p.handle_left_type=p.handle_right_type='AUTO'
    return link('b',cu,mt,(0,0,z0+H_))
TH=dict(green=(('#a5dc7c','#b9e692'),('#f7e2b0','#fbedc8')),desert=(('#f3cf8c','#f9dea4'),('#e9b983','#f2cb9a')),snow=(('#eaf3fb','#ffffff'),('#b9d9ee','#cfe6f5')),tropic=(('#8fd67f','#a8e294'),('#fbe6b4','#fdf0cc')),savanna=(('#e0cf7a','#ecdc92'),('#e6b67c','#f0c793')))
def deco(th,x,y,i,big):
    """one ornament; x, y as seen in the picture"""
    Y=y/math.sin(PM);z=.24
    def f():
        if th=='green':[lambda:tree(x,Y,.86,[('#7cc970','#94d886'),('#ffc0d6','#ffd3e2'),('#8fd67f','#a6e294')][i%3],i,'#ff8a7a' if i%3==2 else None),lambda:bush(x,Y,.17,('#7cc970','#94d886'),['#ff9fbc','#ffffff'],i),lambda:[flower(x+.10*math.cos(a),Y+.12*math.sin(a),['#ff8fab','#ffd34d','#ffffff'][j%3],.10,1.4) for j,a in enumerate((0,2.1,4.2))]][0 if big else 1+i%2]()
        elif th=='desert':[lambda:cactus(x,Y,.62,['#6fbf80','#82cc90'][i%2],['#ff8fab','#ffd34d'][i%2]),lambda:rock(x,Y,.11,'#e6ab78',i),lambda:pot(x,Y,.75,['#e8835f','#5fb8b0'][i%2],'#fff3df')][(0 if i%3 else 2) if big else 1]()
        elif th=='snow':[lambda:pine(x,Y,.86,'#7fb8a5','#ffffff',i),lambda:egg((x,Y,0),(.16,.12,.08),m('#ffffff')),lambda:crystal(x,Y,.42,['#bfe6ff','#d9d0ff'][i%2],4,i,.15),lambda:snowman(x,Y,.58)][(0 if i%3 else 3) if big else 1+i%2]()
        elif th=='tropic':[lambda:small(.48,x,Y,lambda:palm(0,0,1.9,.3-.6*(i%2),i)),lambda:bigleaf(x,Y,.30,seed=i),lambda:[flower(x+.10*math.cos(a),Y+.12*math.sin(a),['#ff8fab','#ffb35c','#c4a5f7'][j%3],.10,1.4) for j,a in enumerate((0,2.1,4.2))]][0 if big else 1+i%2]()
        else:[lambda:small(.48,x,Y,lambda:acacia(0,0,1.45,('#93c060','#a9d272'),i)),lambda:tuft(x,Y,'#dcb95f',.15,i),lambda:rock(x,Y,.11,'#e0a878',i)][0 if big else 1+i%2]()
    on(z,f)
def mapland(th,o):
    P_=o=='P';A,B=(4.55,2.44) if not P_ else(2.62,4.55)
    @toy(f'm_{th}{o}',*((10.4,3.35,2.95) if not P_ else(6.4,5.45,5.05)),pitch=52.,catch=False,light=lambda:(sky(((-1,'#f6dccb'),(-.02,'#fff0e4'),(.05,'#f3f3fb'),(1,'#e6eef8')),.74),sun((.46,.50,-.90),1.95,'#ffefd6',11)))
    def _():
        g_,s_=TH[th];slab(A,B,-.30,.10,noisy(*s_),1.,.10,1.045);slab(A,B,.02,.24,noisy(*g_),1.,.08,.955);q=RG(5);S_=[]
        for i in range(34):
            a=TAU*(i+.5)/34;c,s=math.cos(a),math.sin(a);x,y=c*A*.86,s*B*.84;top=(s>.55) if not P_ else s>.2;big=i%2==0 and(abs(c)>.32 or P_)
            if not P_ and s>.6 and abs(c)<.34:continue
            if not P_ and c>.62 and s>.25:continue
            if P_ and c<-.2 and .0<s<.75:continue
            S_.append((y,x,i,big))
        for y,x,i,big in sorted(S_,reverse=True):deco(th,x+q.uniform(-.06,.06),y,i,big)
        for i in range(12):a=TAU*(i+.3)/12;x,y=math.cos(a)*A*1.0,math.sin(a)*B*1.0;on(.10,lambda:rock(x,y/math.sin(PM),.055+.03*sr(i),['#d9d0c4','#c9c0b6'][i%2] if th!='snow' else '#d9edf9',i))
for th in TH:
    for o in 'LP':mapland(th,o)
