// Installed once in the capture page. All extra framebuffer work is studio-only.
// Preserve the game's WebGL state; never round-trip through a 2D canvas.
export function installCapture() {
  const canvas = document.querySelector('canvas');
  const gl = canvas.getContext('webgl2');
  if (!gl) throw new Error('Video Studio requires a WebGL2 canvas');
  const w = canvas.width,
    h = canvas.height,
    outW = w / 4,
    outH = h * 1.5;
  if (!Number.isInteger(outW) || h % 2)
    throw new Error('NV12 capture requires width divisible by 4 and even height');
  const capability = [
    gl.BLEND,
    gl.DEPTH_TEST,
    gl.CULL_FACE,
    gl.SCISSOR_TEST,
    gl.STENCIL_TEST,
    gl.DITHER,
    gl.RASTERIZER_DISCARD,
  ];
  function save() {
    const active = gl.getParameter(gl.ACTIVE_TEXTURE);
    gl.activeTexture(gl.TEXTURE0);
    return {
      active,
      texture: gl.getParameter(gl.TEXTURE_BINDING_2D),
      sampler: gl.getParameter(gl.SAMPLER_BINDING),
      vao: gl.getParameter(gl.VERTEX_ARRAY_BINDING),
      read: gl.getParameter(gl.READ_FRAMEBUFFER_BINDING),
      draw: gl.getParameter(gl.DRAW_FRAMEBUFFER_BINDING),
      program: gl.getParameter(gl.CURRENT_PROGRAM),
      mask: gl.getParameter(gl.COLOR_WRITEMASK),
      viewport: gl.getParameter(gl.VIEWPORT),
      pack: gl.getParameter(gl.PIXEL_PACK_BUFFER_BINDING),
      alignment: gl.getParameter(gl.PACK_ALIGNMENT),
      enabled: capability.map((cap) => gl.isEnabled(cap)),
    };
  }
  function restore(s) {
    gl.bindTexture(gl.TEXTURE_2D, s.texture);
    gl.bindSampler(0, s.sampler);
    gl.activeTexture(s.active);
    gl.bindVertexArray(s.vao);
    gl.useProgram(s.program);
    gl.colorMask(...s.mask);
    gl.viewport(...s.viewport);
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, s.read);
    gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, s.draw);
    gl.bindBuffer(gl.PIXEL_PACK_BUFFER, s.pack);
    gl.pixelStorei(gl.PACK_ALIGNMENT, s.alignment);
    capability.forEach((cap, i) => {
      if (s.enabled[i]) gl.enable(cap);
      else gl.disable(cap);
    });
  }
  const initial = save();
  function target(width, height) {
    const tex = gl.createTexture(),
      fb = gl.createFramebuffer();
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, width, height);
    for (const p of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER])
      gl.texParameteri(gl.TEXTURE_2D, p, gl.LINEAR);
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
    if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE)
      throw new Error('Invalid capture FBO');
    return { tex, fb };
  }
  const source = target(w, h),
    nv12 = target(outW, outH),
    vao = gl.createVertexArray(),
    program = gl.createProgram();
  function shader(type, code) {
    const s = gl.createShader(type);
    gl.shaderSource(s, code);
    gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    gl.attachShader(program, s);
  }
  shader(
    gl.VERTEX_SHADER,
    `#version 300 es
    void main(){ vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2); gl_Position=vec4(p*2.-1.,0.,1.); }`,
  );
  shader(
    gl.FRAGMENT_SHADER,
    `#version 300 es
    precision highp float; precision highp int;
    uniform sampler2D src; uniform ivec2 size; out vec4 bytes;
    float luma(ivec2 p){return (16.+219.*dot(texelFetch(src,p,0).rgb,vec3(.2126,.7152,.0722)))/255.;}
    vec2 chroma(vec2 p){vec3 c=texture(src,p/vec2(size)).rgb;
      return (vec2(128.)+224.*vec2(dot(c,vec3(-.114572,-.385428,.5)),dot(c,vec3(.5,-.454153,-.045847))))/255.;}
    void main(){int x=int(gl_FragCoord.x)*4, y=int(gl_FragCoord.y);
      if(y<size.y){int r=size.y-1-y; bytes=vec4(luma(ivec2(x,r)),luma(ivec2(x+1,r)),luma(ivec2(x+2,r)),luma(ivec2(x+3,r)));}
      else {float cy=float(size.y-2*(y-size.y)-1);bytes=vec4(chroma(vec2(float(x+1),cy)),chroma(vec2(float(x+3),cy)));}}`,
  );
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(program));
  gl.useProgram(program);
  gl.uniform2i(gl.getUniformLocation(program, 'size'), w, h);
  gl.uniform1i(gl.getUniformLocation(program, 'src'), 0);
  restore(initial);
  const raw = new Uint8Array(w * h * 1.5),
    words = new Int32Array(raw.buffer);
  const previous = new Int32Array(words.length);
  const packets = new Int32Array(words.length + 32);
  let initialized = false;
  // Moving geometry changes only strips and silhouettes on consecutive frames.
  // Every packet contains an absolute word offset, count, and replacement words.
  function pack() {
    let i = 0,
      out = 0;
    if (initialized) {
      while (i < words.length) {
        while (i < words.length && words[i] === previous[i]) i++;
        if (i === words.length || out >= words.length - 12) break;
        const start = i++;
        while (
          i < words.length &&
          (words[i] !== previous[i] || words[i + 1] !== previous[i + 1] || words[i + 2] !== previous[i + 2])
        )
          i++;
        const count = i - start;
        if (out + count + 2 >= words.length) {
          i = start;
          break;
        }
        packets[out++] = start;
        packets[out++] = count;
        if (count <= 16) for (let j = start; j < i; j++) packets[out++] = words[j];
        else {
          packets.set(words.subarray(start, i), out);
          out += count;
        }
      }
    }
    previous.set(words);
    if (initialized && i === words.length && out < words.length - 12) {
      return [true, new Uint8Array(packets.buffer, 0, out * 4)];
    }
    initialized = true;
    return [false, raw];
  }
  const slots = Array.from({ length: 4 }, () => {
    const buffer = gl.createBuffer();
    gl.bindBuffer(gl.PIXEL_PACK_BUFFER, buffer);
    gl.bufferData(gl.PIXEL_PACK_BUFFER, raw.byteLength, gl.STREAM_READ);
    return buffer;
  });
  gl.bindBuffer(gl.PIXEL_PACK_BUFFER, initial.pack);
  function enqueue(slot) {
    const start = performance.now(),
      state = save();
    for (const cap of capability) gl.disable(cap);
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, null);
    gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, source.fb);
    gl.blitFramebuffer(0, 0, w, h, 0, 0, w, h, gl.COLOR_BUFFER_BIT, gl.NEAREST);
    gl.bindFramebuffer(gl.FRAMEBUFFER, nv12.fb);
    gl.colorMask(true, true, true, true);
    gl.viewport(0, 0, outW, outH);
    gl.bindTexture(gl.TEXTURE_2D, source.tex);
    gl.bindSampler(0, null);
    gl.bindVertexArray(vao);
    gl.useProgram(program);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.pixelStorei(gl.PACK_ALIGNMENT, 4);
    gl.bindBuffer(gl.PIXEL_PACK_BUFFER, slot);
    gl.readPixels(0, 0, outW, outH, gl.RGBA, gl.UNSIGNED_BYTE, 0);
    restore(state);
    return performance.now() - start;
  }
  const url = URL.createObjectURL(
    new Blob(
      [
        `
    onmessage=async({data:{id,buffer}})=>{
      try{
        const input=new Blob([buffer]).stream();
        const zipped=await new Response(input.pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer();
        postMessage({id,bytes:new Uint8Array(zipped).toBase64()});
      }catch(error){postMessage({id,error:String(error)})}
    }`,
      ],
      { type: 'text/javascript' },
    ),
  );
  let serial = 0;
  const workers = slots.map(() => {
    const worker = new Worker(url),
      pending = new Map();
    worker.onmessage = ({ data }) => {
      const job = pending.get(data.id);
      pending.delete(data.id);
      if (data.error) job.reject(Error(data.error));
      else job.resolve(data.bytes);
    };
    worker.onerror = (event) => {
      for (const job of pending.values()) job.reject(Error(event.message));
      pending.clear();
    };
    return (payload) =>
      new Promise((resolve, reject) => {
        const id = ++serial,
          buffer = payload.slice().buffer;
        pending.set(id, { resolve, reject });
        worker.postMessage({ id, buffer }, [buffer]);
      });
  });
  URL.revokeObjectURL(url);
  window.__captureBatch = (count) => {
    if (count < 1 || count > slots.length) throw new RangeError('Frame batch is out of range');
    const records = [],
      jobs = [];
    for (let i = 0; i < count; i++) {
      const start = performance.now();
      window.__STUDIO__.stepFixed(1 / 60);
      const simMs = performance.now() - start;
      records.push({ simMs, gpuReadMs: enqueue(slots[i]) });
    }
    // Queue independent GPU transfers before waiting on any one buffer.
    gl.flush();
    const savedPack = gl.getParameter(gl.PIXEL_PACK_BUFFER_BINDING);
    for (let i = 0; i < count; i++) {
      const start = performance.now();
      gl.bindBuffer(gl.PIXEL_PACK_BUFFER, slots[i]);
      gl.getBufferSubData(gl.PIXEL_PACK_BUFFER, 0, raw);
      const read = performance.now();
      const [packed, payload] = pack(),
        record = records[i];
      record.packed = packed;
      if (payload.length > 32768) {
        jobs.push(
          workers[i](payload).then((bytes) => {
            record.compressed = true;
            record.bytes = bytes;
          }),
        );
      } else record.bytes = payload.toBase64();
      record.packMs = performance.now() - read;
      records[i].gpuReadMs += read - start;
    }
    gl.bindBuffer(gl.PIXEL_PACK_BUFFER, savedPack);
    return Promise.all(jobs).then(() => records);
  };
}

export function decodeFrame(frame, raw) {
  const data = frame.payload;
  if (!frame.packed) {
    if (data.byteLength !== raw.length) throw new Error('Truncated raw frame');
    data.copy(raw);
    return;
  }
  const src = new Int32Array(data.buffer, data.byteOffset, data.length / 4);
  const dst = new Int32Array(raw.buffer, raw.byteOffset, raw.length / 4);
  let i = 0;
  while (i < src.length) {
    const at = src[i++],
      n = src[i++];
    if (at < 0 || !(n > 0) || at + n > dst.length || i + n > src.length)
      throw new Error('Invalid delta frame packet');
    if (n <= 16) for (let j = 0; j < n; j++) dst[at + j] = src[i + j];
    else dst.set(src.subarray(i, i + n), at);
    i += n;
  }
}
