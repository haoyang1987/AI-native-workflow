import bpy, pathlib, time, json
W=pathlib.Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1')
ns=bpy.app.driver_namespace['k2_007_rg1']
s=bpy.context.scene
assert pathlib.Path(bpy.data.filepath)==W/'work/K2_007A01_rerender_rg1.blend'
assert s.render.resolution_x==720 and s.render.resolution_y==900 and s.render.resolution_percentage==100
assert s.render.fps==30 and s.frame_end==480
(W/'out/frames').mkdir(parents=True,exist_ok=True)

def render_batch(start,end):
    assert 1<=start<=end<=480
    tic=time.perf_counter()
    for f in range(start,end+1):
        s.frame_set(f)
        out=W/'out/frames'/f'{f:04d}.png'
        assert not out.exists(),str(out)
        s.render.filepath=str(out)
        bpy.ops.render.render(write_still=True)
        assert out.exists() and out.stat().st_size>1000
    rec={'frame_start':start,'frame_end':end,'frames':end-start+1,'elapsed_sec':time.perf_counter()-tic,'engine':s.render.engine,'resolution':[s.render.resolution_x,s.render.resolution_y]}
    with (W/'qa/render_batches.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(rec)+'\n')
    print(json.dumps(rec))

ns['render_batch']=render_batch
