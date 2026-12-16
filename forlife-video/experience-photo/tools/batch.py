import onnxruntime as ort, numpy as np, sys, os
from PIL import Image
so = ort.SessionOptions(); so.intra_op_num_threads = 4
s = ort.InferenceSession('/tmp/w/sr/mix.onnx', so, providers=['CPUExecutionProvider'])
src, dst = sys.argv[1], sys.argv[2]
for f in sorted(os.listdir(src)):
    if os.path.exists(f'{dst}/{f}'): continue
    im = np.asarray(Image.open(f'{src}/{f}').convert('RGB')).astype(np.float32) / 255
    o = s.run(None, {'input': im.transpose(2, 0, 1)[None]})[0][0]
    Image.fromarray((o.transpose(1, 2, 0).clip(0, 1) * 255 + .5).astype(np.uint8)).save(f'{dst}/{f}', compress_level=1)
