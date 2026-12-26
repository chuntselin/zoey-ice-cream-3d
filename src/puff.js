/* ========== 把平面的形狀變成立體公仔：每個形狀鼓成圓圓的一塊，再算一次柔光、接觸陰影和反光 ==========
 只吃「形狀清單」，不碰畫布，所以網頁、背景工作和建置工具用的是同一份。
 形狀：{t:'f'|'s', p:[[ [x,y],… ],…], w 線寬, b 1=方塊, c 顏色, a 透明度, k 裁切}。回傳 L（光，乘上去）和 H（反光，加上去） */
const PUFF=(()=>{const F=Float32Array,{sqrt,abs,min,max,floor,ceil,hypot,exp,PI,cos,sin,tan}=Math;
/* 肥皂膜：形狀裡面解 ∇²u=-1，開根號就是鼓起來的樣子；先粗後細 */
function sor(m,u,w,h,n){const om=1.86;for(let k=0;k<n;k++)for(let p=0;p<2;p++)for(let y=1;y<h-1;y++)for(let x=1+((y+p)&1),i=y*w+x;x<w-1;x+=2,i+=2)if(m[i])u[i]+=om*(.25*(u[i-1]+u[i+1]+u[i-w]+u[i+w]+1)-u[i])}
function film(m,w,h){const u=new F(w*h);if(w<40||h<40){sor(m,u,w,h,90);return u}
 const W=(w+1)>>1,H=(h+1)>>1,M=new Uint8Array(W*H);for(let y=1;y<H-1;y++)for(let x=1;x<W-1;x++){const a=min(2*x+1,w-1),b=min(2*y+1,h-1);M[y*W+x]=m[2*y*w+2*x]+m[2*y*w+a]+m[b*w+2*x]+m[b*w+a]>=2?1:0}
 const U=film(M,W,H);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x;if(!m[i])continue;let a=max(0,(x-.5)*.5),b=max(0,(y-.5)*.5);const X=min(a|0,W-2),Y=min(b|0,H-2),j=Y*W+X;a-=X;b-=Y;u[i]=4*((U[j]*(1-a)+U[j+1]*a)*(1-b)+(U[j+W]*(1-a)+U[j+W+1]*a)*b)}
 sor(m,u,w,h,14);return u}
/* 到邊緣的距離（像素） */
function dist(m,w,h){const d=new F(w*h),B=1e6,a=1,b=1.4142;for(let i=0;i<w*h;i++)d[i]=m[i]?B:0;
 for(let y=1;y<h-1;y++)for(let x=1,i=y*w+1;x<w-1;x++,i++)if(d[i])d[i]=min(d[i],d[i-1]+a,d[i-w]+a,d[i-w-1]+b,d[i-w+1]+b);
 for(let y=h-2;y>0;y--)for(let x=w-2,i=y*w+w-2;x>0;x--,i--)if(d[i])d[i]=min(d[i],d[i+1]+a,d[i+w]+a,d[i+w+1]+b,d[i+w-1]+b);return d}
/* 多邊形（不為零就算裡面）和粗線，畫成 0/1 */
function poly(m,w,h,P){const E=[];for(const p of P)for(let i=0;i<p.length;i++){const a=p[i],b=p[(i+1)%p.length];if(a[1]!==b[1])E.push(a[1]<b[1]?[a[1],b[1],a[0],(b[0]-a[0])/(b[1]-a[1]),1]:[b[1],a[1],b[0],(a[0]-b[0])/(a[1]-b[1]),-1])}
 if(!E.length)return;let y0=1e9,y1=-1e9;for(const e of E){y0=min(y0,e[0]);y1=max(y1,e[1])}
 for(let y=max(0,ceil(y0-.5));y<=min(h-1,floor(y1-.5));y++){const Y=y+.5,X=[];for(const e of E)if(Y>=e[0]&&Y<e[1])X.push([e[2]+(Y-e[0])*e[3],e[4]]);X.sort((a,b)=>a[0]-b[0]);let n=0;for(let i=0;i<X.length-1;i++){n+=X[i][1];if(n)for(let x=max(0,ceil(X[i][0]-.5)),e=min(w-1,floor(X[i+1][0]-.5));x<=e;x++)m[y*w+x]=1}}}
function wire(m,w,h,P,r){for(const p of P)for(let i=0;i<p.length;i++){const a=p[max(0,i-1)],b=p[i],dx=b[0]-a[0],dy=b[1]-a[1],l=dx*dx+dy*dy;for(let y=max(0,floor(min(a[1],b[1])-r));y<=min(h-1,ceil(max(a[1],b[1])+r));y++)for(let x=max(0,floor(min(a[0],b[0])-r));x<=min(w-1,ceil(max(a[0],b[0])+r));x++){const X=x+.5-a[0],Y=y+.5-a[1],t=l?max(0,min(1,(X*dx+Y*dy)/l)):0,u=X-t*dx,v=Y-t*dy;if(u*u+v*v<=r*r)m[y*w+x]=1}}}
/* 光從一個方向掃過去：前面有東西擋住就是暗的 */
function sweep(Z,V,S,w,h,dx,dy,dz,soft,bias){const l=hypot(dx,dy);if(l<1e-3){V.fill(1);return}const sx=dx>0?1:-1,sy=dy>0?1:-1,LOW=-1e6,q=1/soft;
 if(abs(dx)>=abs(dy)){const t=dy/abs(dx),sl=dz/l*sqrt(1+t*t),t0=floor(t),f=t-t0,g=1-f;for(let k=0;k<w;k++){const x=sx>0?w-1-k:k,X=x+sx,ok=X>=0&&X<w;for(let y=0;y<h;y++){const i=y*w+x;let s=LOW;if(ok){const a=y+t0;if(a>=0&&a<h-1)s=S[a*w+X]*g+S[(a+1)*w+X]*f-sl;else if(a>=0&&a<h)s=S[a*w+X]-sl}const z=Z[i],d=(s-z-bias)*q;V[i]=d<=0?1:d>=1?0:1-d;S[i]=z>s?z:s}}}
 else{const t=dx/abs(dy),sl=dz/l*sqrt(1+t*t),t0=floor(t),f=t-t0,g=1-f;for(let k=0;k<h;k++){const y=sy>0?h-1-k:k,Y=y+sy,ok=Y>=0&&Y<h;for(let x=0;x<w;x++){const i=y*w+x;let s=LOW;if(ok){const a=x+t0;if(a>=0&&a<w-1)s=S[Y*w+a]*g+S[Y*w+a+1]*f-sl;else if(a>=0&&a<w)s=S[Y*w+a]-sl}const z=Z[i],d=(s-z-bias)*q;V[i]=d<=0?1:d>=1?0:1-d;S[i]=z>s?z:s}}}}
const nrm=v=>{const l=hypot(...v);return v.map(q=>q/l)},KEY=nrm([-.52,-.62,.60]),HALF=nrm([KEY[0],KEY[1],KEY[2]+1]);
/* 一個大柔光（左上）加上四面八方的天光；下面是地板反上來的暖光 */
function lamps(nd,nk){const D=[],sky=[1.04,1.04,1.05],hor=[1.04,1.01,1],flo=[1,.92,.87],sp=.86,kp=.30;let A=0;for(let k=0;k<nd;k++){const z=.05+.95*(k+.5)/nd,a=(k+.5)*2.399963,r=sqrt(1-z*z),d=[r*cos(a),r*sin(a),z];A+=z;let t=max(0,min(1,.5-d[1]*.5));t=t*t*(3-2*t);D.push([d,[0,1,2].map(j=>t>.5?hor[j]+(sky[j]-hor[j])*(t*2-1):flo[j]+(hor[j]-flo[j])*t*2)])}for(const q of D)q[1]=q[1].map(v=>v*sp/A);
 const u=nrm([KEY[1],-KEY[0],0]),v=[KEY[1]*u[2]-KEY[2]*u[1],KEY[2]*u[0]-KEY[0]*u[2],KEY[0]*u[1]-KEY[1]*u[0]];for(let k=0;k<nk;k++){const r=tan(24*PI/180)*sqrt((k+.5)/nk),a=(k+.5)*2.399963;D.push([nrm([0,1,2].map(j=>KEY[j]+u[j]*r*cos(a)+v[j]*r*sin(a))),[1,.97,.93].map(q=>q*kp/nk)])}return D}
const LAMP={};
function blur(a,w,h,s){/* 三次方框模糊，很接近高斯 */const r=max(1,Math.round(sqrt(s*s*4+1)/2-.5)),b=new F(w*h);for(let k=0;k<3;k++){for(let y=0;y<h;y++){let q=0;const o=y*w,n=2*r+1;for(let x=-r;x<=r;x++)q+=a[o+max(0,min(w-1,x))];for(let x=0;x<w;x++){b[o+x]=q/n;q+=a[o+min(w-1,x+r+1)]-a[o+max(0,x-r)]}}for(let x=0;x<w;x++){let q=0;const n=2*r+1;for(let y=-r;y<=r;y++)q+=b[max(0,min(h-1,y))*w+x];for(let y=0;y<h;y++){a[y*w+x]=q/n;q+=b[min(h-1,y+r+1)*w+x]-b[max(0,y-r)*w+x]}}}return a}
const alpha=c=>{const m=/rgba\([^,]+,[^,]+,[^,]+,\s*([\d.]+)/.exec(c);return m?+m[1]:1};
/* 規則：這一塊要鼓多高、是自己一塊還是貼在下面那塊上面 */
const RULE={
 toy(q,i,hd){const r=i.R;if(i.c<=.9)return q.t==='s'?{z:r*.95}:{z:.86*r};const inh=hd&&abs(i.x-hd[0])<hd[2]*1.1&&abs(i.y-hd[1])<hd[2];if(inh&&abs(i.x-hd[0])<7&&i.y>hd[1]-4){if(r>=12)return{on:1,z:.5*r};if(r>2.5)return{on:1,z:.75*r}}if(q.t==='s')return{on:1,z:r>=6?r*.95:0};return{on:1,z:r>5?min(.1*r,1.8):0}},
 prop(q,i){const r=i.R;if(i.c<=.9)return q.t==='s'?{z:r*.95}:q.b?{z:min(9,r*.7),pc:.8}:{z:min(.8*r,34),pc:.7};if(q.t==='s')return{on:1,z:r*.8};return{on:1,z:q.b?min(4.5,.35*r):min(.55*r,9)}}};
function bake(job){const{Q,C=[],box:[bx,by,bw,bh],S,kind='toy',hd=null,q=1,ground=0}=job,w=ceil(bw*S),h=ceil(bh*S),N=w*h,Z=new F(N),GX=new F(N),GY=new F(N),I=new Uint8Array(N),tr=p=>p.map(v=>[(v[0]-bx)*S,(v[1]-by)*S]),CM=[];let any=0;
 const clipM=k=>{if(CM[k])return CM[k];const m=new Uint8Array(N);poly(m,w,h,C[k].p.map(tr));if(C[k].up!==null&&C[k].up!==undefined){const u=clipM(C[k].up);for(let i=0;i<N;i++)m[i]&=u[i]}return CM[k]=m};
 for(const s of Q){if(s.t!=='f'&&s.t!=='s'||alpha(s.c)*s.a<.6)continue;const P=s.p.map(tr);let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const p of P)for(const v of p){x0=min(x0,v[0]);y0=min(y0,v[1]);x1=max(x1,v[0]);y1=max(y1,v[1])}const lw=s.t==='s'?s.w*S/2:0;x0=max(0,floor(x0-lw)-2);y0=max(0,floor(y0-lw)-2);x1=min(w,ceil(x1+lw)+3);y1=min(h,ceil(y1+lw)+3);const W=x1-x0,H=y1-y0;if(W<4||H<4)continue;
  const m=new Uint8Array(W*H),P2=P.map(p=>p.map(v=>[v[0]-x0,v[1]-y0]));if(s.t==='f')poly(m,W,H,P2);else wire(m,W,H,P2,max(.7,lw));if(s.k!==null&&s.k!==undefined){const k=clipM(s.k);for(let y=0;y<H;y++)for(let x=0;x<W;x++)m[y*W+x]&=k[(y+y0)*w+x+x0]}
  for(let x=0;x<W;x++)m[x]=m[(H-1)*W+x]=0;for(let y=0;y<H;y++)m[y*W]=m[y*W+W-1]=0;let n=0,c=0,sx=0,sy=0;for(let y=0,i=0;y<H;y++)for(let x=0;x<W;x++,i++)if(m[i]){n++;sx+=x;sy+=y;if(I[(y+y0)*w+x+x0])c++}if(n<6)continue;any=1;
  const D=dist(m,W,H);let R=0;for(let i=0;i<W*H;i++)if(D[i]>R)R=D[i];const inf={c:c/n,R:R/S,x:(sx/n+x0)/S+bx,y:(sy/n+y0)/S+by},r=RULE[kind](s,inf,hd),rz=r.z*S,hh=new F(W*H);
  if(rz>0){if(s.b){const e=min(R,R<12*S?R*.55:9*S);for(let i=0;i<W*H;i++)if(m[i]){const t=max(0,1-D[i]/e);hh[i]=rz*sqrt(1-t*t)}}else{const u=film(m,W,H);let mx=1e-6;for(let i=0;i<W*H;i++)if(u[i]>mx)mx=u[i];for(let i=0;i<W*H;i++)if(m[i])hh[i]=rz*sqrt(max(0,u[i]/mx))}}
  let z0=0;if(!r.on&&c>0){const B=[];for(let y=0,i=0;y<H;y++)for(let x=0;x<W;x++,i++)if(m[i]&&D[i]<=1.6){const j=(y+y0)*w+x+x0;if(I[j])B.push(Z[j])}if(B.length>4){B.sort((a,b)=>a-b);z0=B[floor((B.length-1)*(r.pc||.55))]}}
  for(let y=1;y<H-1;y++)for(let x=1,i=y*W+1;x<W-1;x++,i++)if(m[i]){const j=(y+y0)*w+x+x0,gx=(hh[i+1]-hh[i-1])*.36+(hh[i+1-W]-hh[i-1-W]+hh[i+1+W]-hh[i-1+W])*.07,gy=(hh[i+W]-hh[i-W])*.36+(hh[i+W-1]-hh[i-W-1]+hh[i+W+1]-hh[i-W+1])*.07;if(r.on){Z[j]+=hh[i];GX[j]+=gx;GY[j]+=gy}else{Z[j]=z0+hh[i];GX[j]=gx;GY[j]=gy;I[j]=1}}}
 if(!any)return null;
 const NX=new F(N),NY=new F(N),NZ=new F(N),L=[new F(N),new F(N),new F(N)],V=new F(N),SH=new F(N),cq=v=>max(-9,min(9,v)),bo=[.74,.64,.58];for(let i=0;i<N;i++){const a=-cq(GX[i]),b=-cq(GY[i]),l=1/sqrt(a*a+b*b+1);NX[i]=a*l;NY[i]=b*l;NZ[i]=l}
 const nd=q>1?84:52,nk=q>1?36:20,LP=LAMP[nd]||(LAMP[nd]=lamps(nd,nk)),[LR,LG,LB]=L;
 for(const[d,c]of LP){sweep(Z,V,SH,w,h,d[0],d[1],d[2],2.2*S,.5*S);for(let i=0;i<N;i++)if(I[i]){const e=NX[i]*d[0]+NY[i]*d[1]+NZ[i]*d[2];if(e<=0)continue;const v=V[i],u=1-v;LR[i]+=e*c[0]*(v+u*bo[0]);LG[i]+=e*c[1]*(v+u*bo[1]);LB[i]+=e*c[2]*(v+u*bo[2])}}
 for(let i=0;i<N;i++)if(I[i]){const e=(1-NZ[i])*.31;LR[i]+=e*.50;LG[i]+=e*.44;LB[i]+=e*.44}
 /* 材質裡面透一點光（紅色透得最遠），邊緣外面也補滿，貼到圖上才不會有黑邊 */
 const norm=new F(N),O=new Uint8ClampedArray(N*8);for(const[j,k]of[[0,1.6],[1,1],[2,.8]]){for(let i=0;i<N;i++)norm[i]=I[i];blur(norm,w,h,2.2*S*k);const a=L[j],b=new F(N);for(let i=0;i<N;i++)b[i]=I[i]?a[i]:0;blur(b,w,h,2.2*S*k);for(let i=0;i<N;i++){const s=norm[i]>1e-3?b[i]/norm[i]:1;if(I[i])a[i]=a[i]*.35+s*.65;else{const t=min(1,norm[i]*6);a[i]=1+(s-1)*t}}}
 for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i++){let H=0;const m=(LR[i]+LG[i]+LB[i])/3;if(I[i]){const s=max(0,NX[i]*HALF[0]+NY[i]*HALF[1]+NZ[i]*HALF[2]);H=s**18*.10*max(0,min(1,(m-.6)*2))+max(0,1-NZ[i])**1.6*max(0,min(1,.75-NY[i]*.5))*.24*min(1,m*1.2)}
  const o=i*4,p=o+N*4;O[o]=LR[i]*255;O[o+1]=LG[i]*255;O[o+2]=LB[i]*255;O[o+3]=255;const e=max(0,m-1)*.5+H;O[p]=O[p+1]=O[p+2]=e*255;O[p+3]=255}
 return{w,h,px:O}}
return{bake,RULE}})();
if(typeof module!=='undefined')module.exports=PUFF;
