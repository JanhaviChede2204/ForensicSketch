from pathlib import Path
import torch
from torchvision.utils import save_image
from models.cgan import Generator
from .prompt_parser import parse_prompt

DEVICE='cuda' if torch.cuda.is_available() else 'cpu'

def generate(prompt,n=5,seed=42,checkpoint='checkpoints/cgan_generator.pt'):
    attrs,found=parse_prompt(prompt)
    if not Path(checkpoint).exists():
        raise FileNotFoundError('Trained cGAN checkpoint not found. Complete training first.')
    g=Generator().to(DEVICE)
    g.load_state_dict(torch.load(checkpoint,map_location=DEVICE)); g.eval()
    gen=torch.Generator(device=DEVICE).manual_seed(int(seed))
    z=torch.randn((n,128),generator=gen,device=DEVICE)
    a=torch.tensor(attrs,device=DEVICE).unsqueeze(0).repeat(n,1)
    with torch.no_grad(): imgs=g(z,a).cpu()
    out=Path('outputs/generated'); out.mkdir(parents=True,exist_ok=True)
    paths=[]
    for i,img in enumerate(imgs):
        p=out/f'candidate_{i+1}.png'; save_image((img+1)/2,p); paths.append(str(p))
    return paths,found
