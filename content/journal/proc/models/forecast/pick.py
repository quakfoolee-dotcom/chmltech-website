import numpy as np
r=np.random.default_rng(11)
for st in ('CA_1','TX_2','WI_3'):
    z=dict(np.load(st+'.npz')); n=len(z['y']); k=np.sort(r.choice(n,1000,False)); np.save(f'pick_{st}.npy',k)
