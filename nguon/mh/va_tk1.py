p='va_dt.py';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("vC4.a>.12?0.:.62;","vC4.a>.12||uKg.x>.5?0.:.62;")
r("uKq2:{value:D.kim&&D.kim.ch||0},","uKq2:{value:D.kim&&D.kim.ch||0},uKg:{value:new THREE.Vector3(D.kim&&D.kim.n||0,D.kim&&D.kim.op||0,D.kim&&D.kim.tr||0)},")
r("uniform float uKq2;uniform vec3 uKc,","uniform float uKq2;uniform vec3 uKg,uKc,")
SH=r'''vec4 oF(vec3 p){vec3 i=floor(p-.5);float a=9.,b=9.;vec3 C=vec3(0.),H=vec3(0.);for(int k=0;k<8;k++){vec3 c=i+vec3(k&1,k>>1&1,k>>2&1);vec3 q=fract(c*vec3(.1031,.103,.0973));q+=dot(q,q.yxz+33.33);q=fract((q.xxy+q.yxx)*q.zyx);vec3 o=c+.5+(q-.5)*.8;float d=distance(p,o);if(d<a){b=a;a=d;C=o;H=q;}else if(d<b)b=d;}return vec4(dot(p-C,normalize(H-.5)),b-a,H.x,a);}'''
r("\nvec3 kimE(vec3 r,float ro){","\n"+SH+"vec3 kimE(vec3 r,float ro){")
r('else if(uLop==10){float chan',"else if(uLop==10&&uKg.x>.5){vec4 v=oF(q*F*vec3(1.,1.12,1.12)+.12*n3(q*3.));id=v.z;h=.5+v.x*.62;kO=1.;kK=(1.-smoothstep(.0,.045,v.y))*ro;rg=.07;}\\\\n else if(uLop==10){float chan")
r("if(vU.x<.001&&vC4.a<.12){float pa=","if(uKg.x<.5&&vU.x<.001&&vC4.a<.12){float pa=")
r("gl_FragColor.rgb=gl_FragColor.rgb*mix(1.,.6,la)+sK*kimE(reflect(-vK,nK),roughnessFactor)*kO*vCS*la;}","if(uKg.x<.5)gl_FragColor.rgb=gl_FragColor.rgb*mix(1.,.6,la)+sK*kimE(reflect(-vK,nK),roughnessFactor)*kO*vCS*la;else{vec3 B=diffuseColor.rgb,rf=refract(-vK,nK,.62),r2=refract(-vK,normalize(nK+.7*(vec3(n3(vO*3.),n3(vO*3.+7.),n3(vO*3.+13.))-.5)),.5);vec3 I=(kimE(rf,.2)*.8+kimE(r2,.1)*.7);float cd=.35+.65*nv;vec3 T=B*I*(1.6+.9*uKg.z)*mix(vec3(1.),B*1.7+.12,cd*.65);if(uKg.y>0.){vec3 op=.5+.5*cos(6.283*(vec3(0.,.33,.67)+nv*1.35+n3(vO*4.5)*1.7+dot(nK,vec3(.3,.5,.2))*.8));T=mix(T,op*op*(.35+.9*I),uKg.y*.62);sK=mix(sK,op,.4*uKg.y);}float fg=.06+.94*fK;vec3 rfl=kimE(reflect(-vK,nK),.02);gl_FragColor.rgb=gl_FragColor.rgb*.24+(T+rfl*fg*1.15+vec3(1.)*pow(max(0.,rfl.g-.55),2.)*.55)*vCS*la+uKc*kK*uKq.z*.7*la;}}")
r("exec(open('/home/claude/mh/va_dt2.py').read())","exec(open('/home/claude/mh/va_dt2.py').read())\nimport os\nif os.environ.get('TK'):\n    p=G+'site/data8.js';s=open(p).read();a='addD17(T,id);';assert s.count(a)==1;s=s.replace(a,a+'addTK(T,id);')\n    b='const addD16=(T,id)=>{';s=s.replace(b,open('/home/claude/mh/dt_tk.txt').read()+b);open(p,'w').write(s)")
open(p,'w').write(s)
