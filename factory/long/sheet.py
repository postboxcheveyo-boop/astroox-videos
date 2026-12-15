import sys, cv2, glob, numpy as np
fs = sys.argv[2:]; out = sys.argv[1]
ims = [cv2.resize(cv2.imread(f), (960, 540)) for f in fs]
while len(ims) % 2: ims.append(np.zeros_like(ims[0]))
for i, f in enumerate(fs): cv2.putText(ims[i], f.split('_')[-1][:-4], (12, 34), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 2)
rows = [np.hstack(ims[i:i + 2]) for i in range(0, len(ims), 2)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
