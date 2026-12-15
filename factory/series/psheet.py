"""psheet.py out.jpg frames…: contact sheet for portrait stills, aspect kept (4 per row)."""
import sys, cv2, numpy as np
out, fs = sys.argv[1], sys.argv[2:]
ims = [cv2.resize(cv2.imread(f), (360, 640)) for f in fs]
for i, f in enumerate(fs): cv2.putText(ims[i], f.split('_')[-1][:-4], (8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
