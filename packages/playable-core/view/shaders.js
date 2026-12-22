export const vertex=`#version 300 es
precision highp float;
layout(location=0) in vec3 pos;
layout(location=1) in vec3 nor;
layout(location=2) in vec3 albedo;
layout(location=3) in vec2 uv;
layout(location=4) in float limb;
layout(location=5) in vec4 origin; // xyz, yaw
layout(location=6) in vec4 dims;   // whd, phase
layout(location=7) in vec4 tint;   // rgb, flash
layout(location=8) in vec4 joints;
layout(location=9) in vec4 weights;
uniform vec4 camera; // spanX, spanY, sin/cos pitch
uniform vec4 framing; // vertical centre offset, focusZ, shakeX/Y
uniform float tick;
uniform bool actor;
uniform mat4 bones[64];
out vec3 N, vcolor, world, itint;
out vec2 tex,plane;
out float flash;
out vec2 fieldUV;
void main() {
  vec3 p=pos,n=nor;
  if(actor) {
    mat4 m=weights.x*bones[int(joints.x)]+weights.y*bones[int(joints.y)]+weights.z*bones[int(joints.z)]+weights.w*bones[int(joints.w)];
    p=(m*vec4(p,1)).xyz; n=normalize(mat3(m)*n);
  } else {
    float gait=sin(tick*.22+dims.w)*limb;
    p.z+=gait*.205*(1.-p.y); p.y+=max(0.,gait)*.057*(1.-p.y);
  }
  vec2 dir=vec2(cos(origin.w),sin(origin.w));
  mat2 yaw=mat2(dir.x,-dir.y,dir.y,dir.x);
  vec3 local=p*dims.xyz; local.xz=yaw*local.xz;
  world=origin.xyz+local;
  n=normalize(n/max(abs(dims.xyz),vec3(.00001))); n.xz=yaw*n.xz;
  float dz=world.z-framing.y;
  gl_Position=vec4(2.*world.x/camera.x+framing.z,
    framing.x+2.*(world.y*camera.w-dz*camera.z)/camera.y+framing.w,
    -(world.y*camera.z+dz*camera.w)/120.,1.);
  fieldUV=vec2(pos.x+.5,pos.y); N=n; vcolor=albedo*tint.rgb; itint=tint.rgb; tex=uv; plane=pos.xz; flash=tint.a;
}`;
export const fragment=`#version 300 es
precision highp float;
in vec3 N,vcolor,world,itint;
in vec2 tex,plane;
in float flash;
in vec2 fieldUV;
out vec4 outColor;
uniform sampler2D envmap, atlas;
uniform int mode;
uniform float travel,tick;
uniform vec3 roadTint;
float noise(vec2 p){return fract(sin(dot(p,vec2(53.13,28.73)))*4328.54);}
void main(){
  if(mode==1){
    float r=dot(plane,plane)*4.;
    if(r>=1.)discard;
    outColor=vec4(.036,.083,.102,.32*(1.-smoothstep(.06,1.,r)));return;
  }
  if(mode==5) {
    vec2 edge=min(fieldUV,1.-fieldUV);
    float halo=exp(-11.*min(edge.x,edge.y));
    float scan=pow(max(0.,cos(fieldUV.y*17.-tick*.06)),6.);
    outColor=vec4(mix(vcolor,vec3(.97,1.,1.),halo*.82),.32+halo*.55+scan*.07);return;
  }
  if(mode==4){outColor=vec4(vcolor,1.);return;}
  vec3 n=normalize(N);
  vec3 base=vcolor;
  if(mode==2)base*=texture(atlas,tex).rgb;
  float sun=max(0.,dot(n,normalize(vec3(-.58,.84,.34))));
  vec3 v=normalize(vec3(0.,.79,.62));
  vec3 r=reflect(-v,n);
  vec2 envUV=vec2(.5+atan(r.z,r.x)/6.283185,.5+asin(clamp(r.y,-1.,1.))/3.14159);
  vec3 env=textureLod(envmap,envUV,2.2).rgb;
  float rim=pow(1.-max(.0,dot(n,v)),3.);
  vec3 lit=base*(vec3(.55,.62,.68)+vec3(.71,.64,.54)*sun+env*.20)
          +rim*(vec3(.060,.105,.109)+env*.09);
  if(mode==6){
    vec3 raw=clamp((itint-.48)/.52,0.,1.);
    vec3 tone=mix(raw,roadTint,.55);
    float peak=max(max(tone.r,tone.g),tone.b);
    vec3 lifted=clamp(tone*clamp(.74/max(peak,.001),1.,1.55),0.,1.);
    lit=mix(lit,lifted,.65);
  }
  if(mode==3 || mode==6) {
    vec2 tile=floor((world.xz+vec2(0,travel))*vec2(.91,1.29));
    float grain=noise(tile); vec2 f=fract((world.xz+vec2(0,travel))*vec2(.91,1.29));
    float joint=min(min(f.x,1.-f.x),min(f.y,1.-f.y));
    // Antialiased paving joints are stationary in world space.
    lit*=.96+.085*grain-.09*(1.-smoothstep(0.,max(.014,fwidth(joint)),joint));
  }
  float haze=smoothstep(2.,23.,-world.z);
  vec3 hazeColor=mix(vec3(.52,.63,.66),roadTint,.28);
  lit=mix(lit,hazeColor,haze*.16);
  outColor=vec4(mix(lit,vec3(1.,.96,.82),clamp(flash,0.,1.)),1.);
}`;
