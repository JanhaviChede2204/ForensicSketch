import torch
import torch.nn as nn

class Generator(nn.Module):
    def __init__(self, latent_dim=128, num_attributes=40):
        super().__init__()
        self.attr = nn.Sequential(nn.Linear(num_attributes,128), nn.ReLU(True))
        self.fc = nn.Sequential(nn.Linear(latent_dim+128,512*8*8), nn.BatchNorm1d(512*8*8), nn.ReLU(True))
        self.net = nn.Sequential(
            nn.Unflatten(1,(512,8,8)),
            nn.ConvTranspose2d(512,256,4,2,1), nn.BatchNorm2d(256), nn.ReLU(True),
            nn.ConvTranspose2d(256,128,4,2,1), nn.BatchNorm2d(128), nn.ReLU(True),
            nn.ConvTranspose2d(128,64,4,2,1), nn.BatchNorm2d(64), nn.ReLU(True),
            nn.ConvTranspose2d(64,3,4,2,1), nn.Tanh())
    def forward(self,z,a):
        return self.net(self.fc(torch.cat([z,self.attr(a)],1)))

class Discriminator(nn.Module):
    def __init__(self,num_attributes=40):
        super().__init__()
        self.features=nn.Sequential(
            nn.Conv2d(3,64,4,2,1),nn.LeakyReLU(.2,True),
            nn.Conv2d(64,128,4,2,1),nn.BatchNorm2d(128),nn.LeakyReLU(.2,True),
            nn.Conv2d(128,256,4,2,1),nn.BatchNorm2d(256),nn.LeakyReLU(.2,True),
            nn.Conv2d(256,512,4,2,1),nn.BatchNorm2d(512),nn.LeakyReLU(.2,True))
        self.valid=nn.Conv2d(512,1,8)
        self.attr=nn.Sequential(nn.Flatten(),nn.Linear(512*8*8,256),nn.LeakyReLU(.2,True),nn.Linear(256,num_attributes))
    def forward(self,x):
        h=self.features(x)
        return self.valid(h).view(x.size(0),-1),self.attr(h)
