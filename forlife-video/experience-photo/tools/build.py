import zipfile, pickle, numpy as np, onnx, sys
from onnx import helper, TensorProto, numpy_helper
def load_pth(p):
    z = zipfile.ZipFile(p); pre = z.namelist()[0].split('/')[0]
    class St:
        def __init__(s, key, dt): s.key, s.dt = key, dt
    def rebuild(st, off, size, stride, *a):
        buf = np.frombuffer(z.read(f'{pre}/data/{st.key}'), st.dt)
        n = int(np.prod(size)) if size else 1
        arr = np.lib.stride_tricks.as_strided(buf[off:], shape=tuple(size), strides=tuple(s * buf.itemsize for s in stride)) if size else buf[off:off+1]
        return np.array(arr)
    class U(pickle.Unpickler):
        def find_class(s, mod, name):
            if name == '_rebuild_tensor_v2': return rebuild
            if name == 'FloatStorage': return np.float32
            if name == 'HalfStorage': return np.float16
            if mod == 'collections' and name == 'OrderedDict':
                import collections; return collections.OrderedDict
            return super().find_class(mod, name)
        def persistent_load(s, pid):
            _, typ, key, loc, n = pid
            return St(key, typ)
    return U(z.open(f'{pre}/data.pkl')).load()
g_ = lambda p: (lambda d: d.get('params', d.get('params_ema', d)))(load_pth(p))
sd = g_(sys.argv[1])
if len(sys.argv) > 4:
    sd2 = g_(sys.argv[3]); a = float(sys.argv[4]); sd = {k: a * sd[k].astype(np.float32) + (1 - a) * sd2[k].astype(np.float32) for k in sd}
keys = sorted({int(k.split('.')[1]) for k in sd}); print(len(keys), keys[-1])
nodes, inits = [], []
x = 'input'; i = 0
for k in keys:
    w = sd[f'body.{k}.weight'].astype(np.float32)
    if w.ndim == 4:
        b = sd[f'body.{k}.bias'].astype(np.float32)
        inits += [numpy_helper.from_array(w, f'w{k}'), numpy_helper.from_array(b, f'b{k}')]
        nodes.append(helper.make_node('Conv', [x, f'w{k}', f'b{k}'], [f'c{k}'], pads=[1, 1, 1, 1])); x = f'c{k}'
    else:
        inits.append(numpy_helper.from_array(w.reshape(-1, 1, 1), f'p{k}'))
        nodes.append(helper.make_node('PRelu', [x, f'p{k}'], [f'a{k}'])); x = f'a{k}'
nodes.append(helper.make_node('DepthToSpace', [x], ['ps'], blocksize=4, mode='CRD'))
inits.append(numpy_helper.from_array(np.array([1, 1, 4, 4], np.float32), 'sc'))
nodes.append(helper.make_node('Resize', ['input', '', 'sc'], ['up'], mode='nearest'))
nodes.append(helper.make_node('Add', ['ps', 'up'], ['output']))
g = helper.make_graph(nodes, 'srvgg', [helper.make_tensor_value_info('input', TensorProto.FLOAT, [1, 3, None, None])],
                      [helper.make_tensor_value_info('output', TensorProto.FLOAT, [1, 3, None, None])], inits)
m = helper.make_model(g, opset_imports=[helper.make_opsetid('', 17)]); m.ir_version = 8
onnx.save(m, sys.argv[2]); print('ok')
