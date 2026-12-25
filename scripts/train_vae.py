import torch
from models.vae import VAE
d='cuda' if torch.cuda.is_available() else 'cpu'
m=VAE().to(d)
print('Device:',d,'VAE params:',sum(x.numel() for x in m.parameters()))
print('Connect the CelebA DataLoader and reconstruction+KL training loop before final training.')
