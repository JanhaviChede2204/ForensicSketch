import torch
from models.cgan import Generator,Discriminator
d='cuda' if torch.cuda.is_available() else 'cpu'
G,D=Generator().to(d),Discriminator().to(d)
print('Device:',d)
print('Generator params:',sum(x.numel() for x in G.parameters()))
print('Discriminator params:',sum(x.numel() for x in D.parameters()))
print('Connect the CelebA DataLoader and full training loop before final training.')
