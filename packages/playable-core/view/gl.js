export function program(gl,vs,fs) {
  function compile(type,text) {
    const s=gl.createShader(type);
    gl.shaderSource(s,text);gl.compileShader(s);
    if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));
    return s;
  }
  const prog=gl.createProgram();
  const vert=compile(gl.VERTEX_SHADER,vs),frag=compile(gl.FRAGMENT_SHADER,fs);
  gl.attachShader(prog,vert);gl.attachShader(prog,frag);gl.linkProgram(prog);
  gl.deleteShader(vert);gl.deleteShader(frag);
  if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(prog));
  return prog;
}
export function buffer(gl,values) {
  const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,values,gl.STATIC_DRAW);return b;
}
export function attr(gl,index,count,stride,offset,instance=false) {
  gl.enableVertexAttribArray(index);gl.vertexAttribPointer(index,count,gl.FLOAT,false,stride,offset);
  if(instance)gl.vertexAttribDivisor(index,1);
}
// Sample a procedural studio sky and key/fill panels over roughness-dependent
// reflection lobes. Each mip prefilters incident light in *direction space*.
export function environment(gl) {
  const texture=gl.createTexture();
  gl.bindTexture(gl.TEXTURE_2D,texture);
  const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  const unit=v=>{const l=Math.hypot(...v)||1;return v.map(x=>x/l)};
  const key=unit([-.58,.84,.34]), fill=unit([.68,.21,-.63]);
  for(let mip=0;mip<=6;mip++){
    const w=Math.max(1,64>>mip),h=Math.max(1,32>>mip),px=new Uint8Array(w*h*4);
    for(let y=0;y<h;y++)for(let x=0;x<w;x++){
      const az=((x+.5)/w-.5)*2*Math.PI,el=((y+.5)/h-.5)*Math.PI;
      const n=[Math.cos(az)*Math.cos(el),Math.sin(el),Math.sin(az)*Math.cos(el)];
      const rgb=[0,0,0],samples=mip?20:1;
      for(let k=0;k<samples;k++){
        const u=(k+.5)/samples,sy=1-2*u,sr=Math.sqrt(1-sy*sy),sa=k*2.39996;
        const d=unit(n.map((v,i)=>v+(mip/6)**2*[sr*Math.cos(sa),sy,sr*Math.sin(sa)][i]));
        const sky=.5*d[1]+.5,sun=Math.pow(Math.max(0,dot(d,key)),36),bounce=Math.pow(Math.max(0,dot(d,fill)),10);
        [40+95*sky+155*sun+16*bounce,50+102*sky+128*sun+65*bounce,54+123*sky+84*sun+83*bounce].forEach((v,i)=>rgb[i]+=v/samples);
      }
      px.set([...rgb.map(v=>Math.min(255,v)),255],(y*w+x)*4);
    }
    gl.texImage2D(gl.TEXTURE_2D,mip,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,px);
  }
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  return texture;
}
