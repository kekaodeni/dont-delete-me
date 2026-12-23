from device import *
from math import sin,cos,pi,exp,sqrt
W,H=2560,1600
VS='''
uniform vec4 cam,lens,geom,rot,shape;
uniform vec4 bend,extra;
out vec2 uv;
out vec3 point;out vec3 world;
out float focus;
const vec2 qu[6]=vec2[](vec2(0,0),vec2(1,0),vec2(0,1),vec2(1,0),vec2(1,1),vec2(0,1));
mat2 spin(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
void main(){
 int n=int(shape.w);int id=gl_VertexID/6;
 uv=(vec2(id%n,id/n)+qu[gl_VertexID%6])/float(n);
 vec2 h=uv-.5;
 vec3 p=vec3(h*geom.zw,0.);
 int m=int(shape.x);
 if(m==1||m==2||m==7){
    float a=bend.x;float b=bend.y;
    float fold=shape.y;
    if(m!=2){
       float stop=fold*.772;
       float cnt=max(1.,ceil(stop*float(n)));
       float row=uv.y*float(n);
       uv.y=row<=cnt?stop*row/cnt:stop+(1.-stop)*(row-cnt)/(float(n)-cnt);
       uv.x*=1.-fold+min(fold,uv.y/.772);
       h=uv-.5;p.xy=h*geom.zw;
    }
    float v=uv.y;
    if(m==2){
      vec2 tri=vec2(1.-fold+uv.x*uv.y*fold,fold*.772*uv.y);
      uv=tri;
      float height=max(0.,tri.y-(tri.x-1.+fold)*.772);
      vec2 pinch=vec2(1.-fold+fold*uv.y*.12,0.);
      h=tri-.5;
      p.xy=h*geom.zw;
      float flick=bend.w;
      p.z+=(height*1.23*flick+.003)*geom.z;
      p.xy+=height*flick*vec2(.33,-.22)*geom.z;
      p.z+=.021*min(1.,fold*5.)*geom.z*sin(3.14*min(height/(fold*.772),1.));
      v=tri.y;
    }
    // A curved sheet, including torsion, transverse buckling and a lagging lower lip.
    float sag=sin(3.14159*v);
    float curl=h.x*h.x;
    p.x+=geom.z*(b*(v*v-.22)*.24+sin(3.14159*v)*bend.z*.068);
    p.y+=geom.w*(.068*a*(h.x*h.x*3.-.2)+.11*b*h.x*h.y);
    p.z+=geom.z*(a*(.32*sag-.125)+b*h.x*h.y*.79+(.21+bend.z*.28)*curl
              +.057*sin(6.28*v+b)*h.x+ .08*bend.z*smoothstep(.74,1.,v));
 }
 if(m==12){
    // Named area of a worksheet. The grid buckles towards the function result.
    vec2 diff=p.xy+geom.xy-vec2(1142.,707.);
    float dist=length(diff*vec2(.7,1.));
    float pull=bend.x*exp(-dist*dist/118000.);
    p.xy-=diff*.43*pull;
    p.z-=pull*123.;
    p.z+=bend.y*sin(dist*.029-bend.z)*exp(-dist/500.);
 }
 if(m==13||m==14){
    // Flexible galley or a single typeset line. Bend a subdivided sheet about its spine.
    float h1=sin(uv.x*3.141593),h2=sin(uv.y*3.141593);
    float b=sin(uv.x*6.28318+bend.z);
    p.z+=h1*bend.x+h2*bend.y;
    p.y+=h1*bend.w+b*h1*bend.x*.23;
    p.x+=bend.y*.23*h2;
 }
 if(m==17||m==20){
   // A travelling curl rolls up a leaf from the foot towards its header.
   float v=uv.y;
   float s=uv.x*3.14159;
   float a=bend.y;
   float phase=(v-.5)*a;
   float sy=(a<.002) ? (v-.5)*(1.-phase*phase/6.) : sin(phase)/a;
   float lift=2.*sin(.5*a*v)*sin(.5*a*(1.-v))/max(.000001,a);
   p.y=sy*geom.w+bend.z*sin(s)+bend.w*h.x*v;
   p.z+=lift*geom.w+bend.x*sin(s)*(.4+.6*v);
 }
 if(m==15){
   float q=uv.x;
   float d=mix(q/max(.001,bend.x),(1.-q)/max(.001,1.-bend.x),step(bend.x,q));
   p.y+=d*bend.y+sin(q*3.14159)*(bend.w+sin(q*9.4247)*bend.z);
 }
 p.yz=spin(rot.x)*p.yz;p.xz=spin(rot.y)*p.xz;p.xy=spin(rot.z)*p.xy;
 p+=vec3(geom.xy,rot.w);world=p;p-=vec3(cam.xy,0);
 p.xz=spin(lens.y)*p.xz;p.yz=spin(lens.x)*p.yz;p.xy=spin(lens.z)*p.xy;
 point=p;float w=max(.09,1.-p.z*cam.z/cam.w);
 gl_Position=vec4(p.xy*cam.z/vec2(800,500),0.,w);
 focus=clamp(abs(p.z-lens.w)*shape.z,0.,5.);
}'''
FS='''
in vec2 uv;in vec3 point;in vec3 world;in float focus;
uniform sampler2D map;
uniform vec4 shape,paint,bend;
uniform vec4 extra;
layout(location=0,index=0)out vec4 outC;
layout(location=0,index=1)out vec4 mixer;
float rnd(vec2 v){vec3 p=fract(vec3(v.xyx)*vec3(.1031,.11369,.13787));p+=dot(p,p.yzx+19.19);return fract((p.x+p.y)*p.z);}
void main(){
 vec2 tc=uv;int m=int(shape.x);
 float fold=shape.y;
 if(m==6)tc.y=min(.973,tc.y+extra.x);
 if(m==12||m==13||m==14)tc=extra.xy+tc*extra.zw;
 vec4 tex=texture(map,tc);
 vec3 col=tex.rgb;
 float a=tex.a;
 if(m==1||m==2||m==7){
    if(m==2)a=1.;
    vec3 raw=cross(dFdx(point),dFdy(point));
    vec3 n=raw*inversesqrt(max(dot(raw,raw),.0000001));
    if(n.z<0.)n=-n;
    float light=clamp(dot(n,normalize(vec3(-.67,-.71,.92))),-.45,1.);
    float fiber=rnd(floor(tc*vec2(540,780)))-.5;
    float noise=.022*fiber+.017*(rnd(floor(uv*vec2(620,2220)))-.5);
    // A pixel centre can lie outside a nearly edge-on triangle while one
    // of its MSAA samples is covered. Edge-light is a finite distance field.
    float edge=abs(min(min(uv.x,uv.y),min(1.-uv.x,1.-uv.y)));
    if(m==2){
       vec2 l=vec2((uv.x-(1.-fold))/fold,uv.y/(fold*.772));
       col=mix(vec3(.975,.953,.863),vec3(.65,.67,.66),clamp(l.y-l.x,0.,1.)*.84);
       col+=.13*exp(-30.*abs(l.x-l.y))-.12*exp(-8.*abs(l.x-l.y-.19));
       col+=.14*exp(-abs(l.x)*23.);
    }else{
       float xd=uv.x-(1.-fold),yd=uv.y-fold*.772;
       float pen=length(max(vec2(-xd,yd),0.));
       float shadow=exp(-39.*pen)*smoothstep(-.018,.06,uv.y)*(1.-smoothstep(-.02,.06,xd-fold))*smoothstep(.001,.1,fold);
       col*=1.-.43*shadow;
       col+=.18*exp(-edge*440.)-.09*exp(-abs(edge-.009)*236.);
    }
    col=col*(.808+light*.285)+noise+vec3(.023,.014,.001);
    if(m==7)col=vec3(.54,.57,.55)*(.9+light*.14);
 }
 if(m==12||m==13||m==14||m==17){
    vec3 normalVec=cross(dFdx(point),dFdy(point));
    vec3 n=normalVec*inversesqrt(max(dot(normalVec,normalVec),1e-12));
    float b=dot(n*sign(n.z),normalize(vec3(-.39,-.56,.9)));
    col*=.739+.326*b;
    if(m==17){col+=.091*exp(-abs(uv.x)*42.)-.074*exp(-abs(uv.y)*48.);col*=1.-.119*exp(-abs(1.-uv.x)*18.);}
    if(m!=14){col+=.009*(rnd(floor(tc*vec2(2940,3740)))-.5);}
    if(m==13){
      col*=1.-.121*exp(-abs(1.-uv.y)*32.);
      col+=.071*exp(-abs(uv.y)*65.);
    }
 }

 if(m==16){
    vec2 size=extra.xy;
    vec2 q=uv*size;vec2 d=min(q,size-q);
    if(min(d.x,d.y)>2.8)discard;
    float u=(d.x<d.y ? (q.x>size.x*.5?q.y:-q.y) : (q.y<size.y*.5?q.x:-q.x));
    if(mod(u-extra.z*54.,16.)<8.)col=vec3(.97,.99,.83);
 }
 if(m==18){
    vec2 p=(uv-.5)*vec2(1.93,1.22);
    float t=extra.x;
    col=mix(vec3(.029,.062,.172),vec3(.045,.324,.422),.56+.37*sin(3.8*p.x-2.68*p.y));
    col+=vec3(.17,.32,.29)*exp(-5.*dot(p+vec2(.59,.49),p+vec2(.59,.49)));
    for(int i=0;i<9;i++){
        float j=float(i),k=j*.125;
        float theta=.92-j*.184+.046*sin(t*.44+j*.32);
        float c=cos(theta),s=sin(theta);
        vec2 v=p+vec2(.10-.185*k,.028-.068*k);
        vec2 q=vec2(c*v.x+s*v.y,c*v.y-s*v.x)/vec2(1.1-.65*k,.59-.421*k);
        q.y+=.41*sin(q.x*2.7+.5+.086*sin(t*.4))-.15*q.x;
        float r=length(q), a=atan(q.y,q.x);
        float d=r-1.+.225*sin(2.*a+j*.3+.1*sin(t*.3));
        float f=clamp(.5+.52*sin(a*2.-k*3.3+.2),0.,1.);
        vec3 lo=mix(vec3(.025,.057,.165),vec3(.025,.147,.295),f);
        vec3 hi=mix(vec3(.236,.396,.806),vec3(.137,.817,.842),f);
        float sun=.5+.5*cos(a*3.+j*.68-.45);
        float w=sin(a*2.+k*2.8+.17*t)*.139+.252;
        float edge=exp(-abs(d)*42.);
        float l=exp(-abs(d-w)*7.);
        float arc=sin(84.*log(1.+max(0.,d))+a);
        float hair=sin(305.*log(1.+max(0.,d))+2.*a);
        vec3 layer=mix(lo,hi,(.08+.89*sun)*(.47*exp(-abs(d)*3.)+.57*l+.45*edge));
        layer+=vec3(.48,.64,.67)*pow(l,3.)*pow(sun,2.);
        layer+=vec3(.21,.33,.38)*exp(-220.*abs(d-.046))*sun;
        layer+=vec3(.81,.562,.347)*exp(-abs(d)*148.)*(.21+.79*sun);
        float gold=pow(max(0.,cos(a+2.2-j*.493)),9.)*(.27+.73*sun);
        layer+=vec3(.92,.473,.18)*exp(-abs(d)*15.)*gold;
        layer+=vec3(.93,.753,.54)*exp(-abs(d)*86.)*(.18+.52*gold);
        layer+=vec3(.095,.165,.194)*exp(-abs(d-.094)*20.)*sun;
        layer+=.026*(.71*arc+.29*hair)*sun*exp(-d*2.);
        float top=smoothstep(-.002,.002,d)*(1.-smoothstep(.32,1.12,d));
        col=mix(col*(1.-.26*exp(-abs(d)*6.)*(1.-top)),layer,top*(.79+.21*edge));
    }
    col+=vec3(.053,.112,.099)*exp(-2.*dot(p,p));
    col+=.014*(rnd(floor(uv*vec2(3210.,2050.)))-.5);
 }
 if(m==3){
   float g=pow(max(0.,1.-abs(uv.x*.6+uv.y*.4-extra.x)*5.),2.);
   col+=g*vec3(.095,.1,.125);
   if(extra.y>.0)col=mix(col,vec3(.993,.991,.966)+g*.028-.044*uv.x,1.-smoothstep(extra.y*1.4-.32,extra.y*1.4+.08,uv.y+.08*sin(uv.x*13.)));
 }
 if(m==4){float l=length((uv-.5)*2.);
    a=pow(max(0.,1.-l*l),2.5);
 }
 if(m==5){
   vec2 p=abs(uv-.5)*2.;
   float d=length(max((p-extra.xy)/(vec2(1.)-extra.xy),vec2(0.)));
   a=1.-smoothstep(.0,1.,d);
 }
 if(m==6){
    float s=sin(point.y*3.8);
    float amt=extra.y;col*=1.+.034*(s-1.)*amt;
    col+=amt*vec3(.024,.062,.042)*pow(max(0.,1.-distance(uv,vec2(.48,.45))),2.);
 }
 if(m==8){if(uv.x>extra.x || uv.x<extra.y)discard;}
 if(m==21){
    float edge=(uv.x-.5)*.95+.04*(uv.y-.5)+.5-(1.06*extra.x-.03);
    float right=smoothstep(-.009,.009,edge);
    a*=extra.y>.5?1.-right:right;
    col+=vec3(.32,.26,.16)*exp(-abs(edge)*65.);
 }
 if(m==22){
    float y=(world.y-520.)/280.;
    float u=(world.x-995.)/484.+.5;
    float edge=u-.107*y+.045*sin(y*8.-.41)+.019*sin(20.*y);
    a*=smoothstep(-.01,.01,edge-(1.34*extra.x-.17));
 }
 if(m==19){
    // Both layers use the very same moving, frayed contact patch.
    float y=uv.y-.5;
    float fiber=.008*sin(94.*y)+.0045*sin(178.*y+sin(152.*uv.x))+.003*sin(y*571.);
    float nearEdge=uv.x+.105*y+.056*sin(y*7.5)+.03*sin(19.*y)+fiber;
    float farEdge=uv.x-.107*y+.045*sin(y*8.-.41)+.019*sin(20.*y)+fiber;
    float first=1.-smoothstep(-.011,.011,farEdge-(1.34*extra.x-.17));
    float tear=smoothstep(-.022,.019,nearEdge-(1.19-1.38*extra.y));
    if(extra.z<.5) a*=first;
    else {a*=tear;col+=vec3(.77,.72,.62)*exp(-abs(nearEdge-(1.19-1.38*extra.y)) * 139.);}
 }
 if(m==10){
     if(uv.x>extra.x||uv.x<extra.y||uv.y>extra.z||uv.y<extra.w)discard;
 }
 if((m==1||m==2||m==7)&&extra.x>0.){
     // Under the ragged lip, the printed sheet travels away from the lens.
     float v=(world.y+extra.z)+.101*(world.x+extra.w);
     if(v>extra.x) discard;
     col*=1.-.8*smoothstep(extra.y,extra.x,v);
 }
 if(m==9){
    vec2 p=uv-vec2(.5);
    float t=extra.x;float r=length(vec2(p.x,p.y*1.19));
    float f=atan(p.y,p.x);
    float rough=sin(f*8.+.25)*.031+sin(f*19.+t*2.)*.014+sin(f*13.-.43)*.018;
    if(r>t*(.47+rough)) discard;
 }
 if(a<.001)discard;
 outC=vec4(col*paint.rgb,focus);
 mixer=vec4(a*paint.a);
}'''
POST_VS='''
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}'''
POST_FS='''
uniform sampler2D map;uniform vec4 look;in vec2 uv;out vec4 color;
float rng(vec2 v){vec3 p=fract(vec3(v.xyx)*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
void main(){
 vec4 tex=textureLod(map,uv,0.);
 float r=length((uv-.5)*vec2(1.06,1.));
 float blur=clamp(tex.a+smoothstep(.37,.79,r)*look.x,0.,3.7);
 vec3 c=textureLod(map,uv,blur).rgb;
 if(blur>1.0){
   vec2 b=vec2(1./2560.,1./1600.)*exp2(blur)*.41;
   c=.36*c+.16*(textureLod(map,uv+b,blur).rgb+textureLod(map,uv-b,blur).rgb+
               textureLod(map,uv+vec2(b.x,-b.y),blur).rgb+textureLod(map,uv+vec2(-b.x,b.y),blur).rgb);
 }
 float glint=pow(max(0.,1.-length((uv-vec2(.2,-.27))*vec2(1.,1.28))),2.);
 c+=vec3(.07,.092,.099)*glint;
 c*=1.-.24*smoothstep(.24,.8,r);
 float noise=rng(gl_FragCoord.xy)-.5;
 c+=.011*noise;
 c=mix(c,c*vec3(.92,1.04,.99)+vec3(.008,.014,.012),look.y);
 color=vec4(c,1.);
}'''
shader=Program(VS,FS);post=Program(POST_VS,POST_FS)
first=Buffer(W,H,8,True);mid=Buffer(W,H,0,True);last=Buffer(W,H)
images={};dof=0;grade=(0,0)
def image(key,arr):
    h,w=arr.shape[:2]
    if key in images:glDeleteTextures(1,ct.byref(U(images[key])))
    arr=np.ascontiguousarray(arr)
    images[key]=texture(w,h,arr.ctypes.data)
image('solid',np.full((4,4,4),255,np.uint8))
def rgb(s):
    if isinstance(s,str):
        st=s.strip('#');return tuple(int(st[i:i+2],16)/255 for i in (0,2,4))
    return s
def begin():
    first.use();glClearColor(.028,.057,.074,0);glClear(0x4000)
    glEnable(0x0BE2);glBlendFuncSeparate(0x8589,0x88FB,0x8589,0x88FB)
    shader.use()
def camera(x=800,y=500,zoom=1,rx=0,ry=0,rz=0,foc=0,ap=.001,edge=.25,night=0,fl=2050):
    global dof,grade
    shader.set('cam',x,y,zoom,fl);shader.set('lens',rx,ry,rz,foc);dof=ap;grade=(edge,night)
def draw(name,x,y,z,w,h,r=0,rx=0,ry=0,mode=0,alpha=1,tint=(1,1,1),extra=(0,0,0,0),bend=(0,0,0,0),fold=.296):
    if alpha<=.0001 or min(w,h)<.001:return
    glBindTexture(TEX,images[name])
    n=46 if mode in (1,2,7) else (41 if mode in (12,17,20) else (16 if mode in (13,14) else (70 if mode==15 else 1)))
    shader.set('geom',x,y,w,h);shader.set('rot',rx,ry,r,z)
    shader.set('paint',*rgb(tint),alpha);shader.set('shape',mode,fold,dof,n)
    shader.set('extra',*extra);shader.set('bend',*bend)
    glDrawArrays(4,0,n*n*6)
def rect(x,y,z,w,h,color,alpha=1,r=0,**kw):draw('solid',x,y,z,w,h,r,alpha=alpha,tint=color,**kw)
def shade(x,y,z,w,h,strength=.6,r=0,kind='101827'):
    rect(x,y,z,w,h,kind,strength,r,mode=4)
def panel(name,x,y,z,w,h,r=0,rx=0,ry=0,shadow=21,alpha=1,**kw):
    if shadow:
        d=shadow*2.7;W=w+d;H=h+d
        rect(x+shadow*.33,y+shadow*.68,z-2,W,H,'020916',.45*alpha,r,mode=5,rx=rx,ry=ry,extra=(max(.1,(w-d*.64)/W),max(.1,(h-d*.64)/H),0,0))
    draw(name,x,y,z,w,h,r,rx,ry,alpha=alpha,**kw)
def finish():
    glDisable(0x0BE2)
    glBindFramebuffer(0x8CA8,first.n);glBindFramebuffer(0x8CA9,mid.n)
    glBlitFramebuffer(0,0,W,H,0,0,W,H,0x4000,0x2600)
    last.use();post.use();post.set('look',*grade,0,0)
    glBindTexture(TEX,mid.tex);glGenerateMipmap(TEX);glDrawArrays(4,0,3)
    a=last.read();err=glGetError()
    if err:raise RuntimeError(hex(err))
    return a
