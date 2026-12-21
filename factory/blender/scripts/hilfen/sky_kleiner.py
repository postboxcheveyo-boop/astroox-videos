"""Verkleinert sky.exr (verlustarm, DWAA). Aufruf: python3 sky_kleiner.py EIN.exr AUS.exr"""
import bpy,sys
s=bpy.context.scene;i=bpy.data.images.load(sys.argv[1]);i.colorspace_settings.name='Linear Rec.709'
f=s.render.image_settings;f.file_format='OPEN_EXR';f.color_mode='RGB';f.color_depth='16';f.exr_codec='DWAA'
i.save_render(sys.argv[2],scene=s)
