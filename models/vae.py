import torch
import torch.nn as nn

class VAE(nn.Module):
    def __init__(self,latent_dim=128):
        super().__init__()
        self.enc=nn.Sequential(
            nn.Conv2d(3,32,4,2,1),nn.ReLU(),
            nn.Conv2d(32,64,4,2,1),nn.ReLU(),
            nn.Conv2d(64,128,4,2,1),nn.ReLU(),
            nn.Conv2d(128,256,4,2,1),nn.ReLU())
        self.mu=nn.Linear(256*8*8,latent_dim)
        self.logvar=nn.Linear(256*8*8,latent_dim)
        self.fc=nn.Linear(latent_dim,256*8*8)
        self.dec=nn.Sequential(
            nn.Unflatten(1,(256,8,8)),
            nn.ConvTranspose2d(256,128,4,2,1),nn.ReLU(),
            nn.ConvTranspose2d(128,64,4,2,1),nn.ReLU(),
            nn.ConvTranspose2d(64,32,4,2,1),nn.ReLU(),
            nn.ConvTranspose2d(32,3,4,2,1),nn.Tanh())
    def forward(self,x):
        h=self.enc(x).flatten(1); mu=self.mu(h); lv=self.logvar(h)
        z=mu+torch.randn_like(mu)*torch.exp(.5*lv)
        return self.dec(self.fc(z)),mu,lv
