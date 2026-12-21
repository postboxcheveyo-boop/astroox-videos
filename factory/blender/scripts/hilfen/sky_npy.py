"""Macht aus sky.exr die Datei sky.npy, die bgr.py braucht. Aufruf: python3 sky_npy.py sky.exr sky.npy"""
import bpy,sys,numpy as np
i=bpy.data.images.load(sys.argv[1]);i.colorspace_settings.name='Non-Color';w,h=i.size
a=np.empty(w*h*4,np.float32);i.pixels.foreach_get(a);np.save(sys.argv[2],a.reshape(h,w,4)[::-1,:,:3])
