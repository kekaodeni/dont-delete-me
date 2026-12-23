import os,sys,ctypes as ct,numpy as np, math
from pathlib import Path
from PySide6.QtGui import QGuiApplication,QOffscreenSurface,QOpenGLContext,QSurfaceFormat
os.chdir(Path(__file__).resolve().parent.parent)
os.environ.setdefault('QT_OPENGL','desktop')
app=QGuiApplication.instance() or QGuiApplication([])
fmt=QSurfaceFormat();fmt.setVersion(3,3);fmt.setProfile(QSurfaceFormat.CoreProfile)
ctx=QOpenGLContext();ctx.setFormat(fmt)
assert ctx.create()
surf=QOffscreenSurface();surf.setFormat(ctx.format());surf.create();assert ctx.makeCurrent(surf)
I,F,P,U,S=ct.c_int,ct.c_float,ct.c_void_p,ct.c_uint,ct.c_char_p
def gl(name,ret,*args):
    ptr=ctx.getProcAddress(('gl'+name).encode())
    if not ptr: raise RuntimeError(name)
    fun=getattr(ct,'WINFUNCTYPE',ct.CFUNCTYPE)(ret,*args)(int(ptr))
    globals()['gl'+name]=fun;return fun
gl('GetString',S,U)
print('GL:',glGetString(0x1F01),glGetString(0x1F02),flush=True)
gl('GetError',U)
gl('CreateShader',U,U);gl('ShaderSource',None,U,I,P,P);gl('CompileShader',None,U)
gl('GetShaderiv',None,U,U,P);gl('GetShaderInfoLog',None,U,I,P,P);gl('CreateProgram',U)
gl('AttachShader',None,U,U);gl('LinkProgram',None,U);gl('GetProgramiv',None,U,U,P)
gl('GetProgramInfoLog',None,U,I,P,P);gl('UseProgram',None,U)
gl('GetUniformLocation',I,U,S)
for k in range(1,5): gl('Uniform%df'%k,None,I,*[F]*k)
gl('Uniform1i',None,I,I)
gl('GenVertexArrays',None,I,P);gl('BindVertexArray',None,U)
gl('GenTextures',None,I,P);gl('DeleteTextures',None,I,P)
gl('BindTexture',None,U,U);gl('ActiveTexture',None,U);gl('TexParameteri',None,U,U,I)
gl('TexImage2D',None,U,I,I,I,I,I,U,U,P);gl('GenerateMipmap',None,U)
gl('GenFramebuffers',None,I,P);gl('BindFramebuffer',None,U,U);gl('FramebufferTexture2D',None,U,U,U,U,I)
gl('CheckFramebufferStatus',U,U);gl('Viewport',None,I,I,I,I)
gl('Enable',None,U);gl('Disable',None,U);gl('BlendFuncSeparate',None,U,U,U,U)
gl('ClearColor',None,F,F,F,F);gl('Clear',None,U)
gl('DrawArrays',None,U,I,I);gl('ReadPixels',None,I,I,I,I,U,U,P)
gl('GenRenderbuffers',None,I,P);gl('BindRenderbuffer',None,U,U);gl('RenderbufferStorageMultisample',None,U,I,U,I,I)
gl('FramebufferRenderbuffer',None,U,U,U,U);gl('BlitFramebuffer',None,I,I,I,I,I,I,I,I,U,U)
def uid(gen):
    n=U();gen(1,ct.byref(n));return n.value
glBindVertexArray(uid(glGenVertexArrays))
class Program:
    def __init__(self,vs,fs):
        self.p=glCreateProgram();self.loc={}
        for st,code in [(0x8B31,vs),(0x8B30,fs)]:
            sh=glCreateShader(st);src=S(('#version 330 core\n'+code).encode())
            glShaderSource(sh,1,ct.byref(src),None);glCompileShader(sh)
            v=I();glGetShaderiv(sh,0x8B81,ct.byref(v))
            if not v.value:
                s=ct.create_string_buffer(8192);glGetShaderInfoLog(sh,len(s),None,s);raise RuntimeError(s.value)
            glAttachShader(self.p,sh)
        glLinkProgram(self.p);glGetProgramiv(self.p,0x8B82,ct.byref(v))
        if not v.value:
            s=ct.create_string_buffer(8192);glGetProgramInfoLog(self.p,len(s),None,s);raise RuntimeError(s.value)
        self.use()
    def use(self):glUseProgram(self.p)
    def set(self,n,*x):
        if n not in self.loc:self.loc[n]=glGetUniformLocation(self.p,n.encode())
        globals()['glUniform%df'%len(x)](self.loc[n],*x)
TEX=0x0DE1;FBO=0x8D40;COLOR=0x8CE0;RB=0x8D41;RGBA=0x1908;BYTE=0x1401
def texture(w,h,data,fmt=0x8058,mip=True):
    n=uid(glGenTextures);glBindTexture(TEX,n)
    glTexImage2D(TEX,0,fmt,w,h,0,RGBA,BYTE,data)
    glTexParameteri(TEX,0x2801,0x2703 if mip else 0x2601);glTexParameteri(TEX,0x2800,0x2601)
    for k in [0x2802,0x2803]:glTexParameteri(TEX,k,0x812F)
    if data is not None and mip:glGenerateMipmap(TEX)
    return n
class Buffer:
    def __init__(self,w,h,samples=0,fp=False):
        self.w=w;self.h=h;self.n=uid(glGenFramebuffers);self.use()
        f=0x881A if fp else 0x8058
        if samples:
            self.rb=uid(glGenRenderbuffers);glBindRenderbuffer(RB,self.rb)
            glRenderbufferStorageMultisample(RB,samples,f,w,h);glFramebufferRenderbuffer(FBO,COLOR,RB,self.rb)
        else:
            self.tex=texture(w,h,None,f,fp);glFramebufferTexture2D(FBO,COLOR,TEX,self.tex,0)
        assert glCheckFramebufferStatus(FBO)==0x8CD5
    def use(self):
        glBindFramebuffer(FBO,self.n);glViewport(0,0,self.w,self.h)
    def read(self):
        self.use();a=np.empty((self.h,self.w,4),np.uint8)
        glReadPixels(0,0,self.w,self.h,RGBA,BYTE,a.ctypes.data)
        return a
if __name__=='__main__':
    a=Buffer(2560,1600,4,True); b=Buffer(2560,1600);glClearColor(.5,1,0,1);glClear(0x4000)
    print(b.read()[0,0],glGetError())
