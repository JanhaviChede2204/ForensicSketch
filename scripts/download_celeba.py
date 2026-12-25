from pathlib import Path
p=Path('data/raw/celeba'); p.mkdir(parents=True,exist_ok=True)
print('Created',p.resolve())
print('Place img_align_celeba/ and list_attr_celeba.txt here using an authorized CelebA source.')
