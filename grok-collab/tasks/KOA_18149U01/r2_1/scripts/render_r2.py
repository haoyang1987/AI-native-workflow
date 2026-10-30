import bpy, os, sys
ROOT=os.environ.get('KOA_ROOT',r'C:\Users\Administrator\koa_18149u01')
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
blend=args[0]; outdir=args[1]
bpy.ops.wm.open_mainfile(filepath=blend, load_ui=False)
sc=bpy.context.scene
sc.render.resolution_x=1280; sc.render.resolution_y=720; sc.render.resolution_percentage=100
sc.render.fps=30; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGB'
try: sc.render.engine='BLENDER_EEVEE_NEXT'
except Exception:
    try: sc.render.engine='BLENDER_EEVEE'
    except Exception: pass
if hasattr(sc,'eevee'):
    try: sc.eevee.taa_render_samples=8
    except Exception: pass
os.makedirs(outdir,exist_ok=True)
sc.render.filepath=os.path.join(outdir,'frame_')
print('RENDER_START',blend,sc.frame_start,sc.frame_end,sc.render.resolution_x,sc.render.resolution_y)
bpy.ops.render.render(animation=True)
print('FULL_FRAMES_DONE',sc.frame_end-sc.frame_start+1)
