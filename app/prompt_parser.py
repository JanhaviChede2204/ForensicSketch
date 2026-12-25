import numpy as np

ATTRIBUTES = [
"5_o_Clock_Shadow","Arched_Eyebrows","Attractive","Bags_Under_Eyes","Bald",
"Bangs","Big_Lips","Big_Nose","Black_Hair","Blond_Hair","Blurry","Brown_Hair",
"Bushy_Eyebrows","Chubby","Double_Chin","Eyeglasses","Goatee","Gray_Hair",
"Heavy_Makeup","High_Cheekbones","Male","Mouth_Slightly_Open","Mustache",
"Narrow_Eyes","No_Beard","Oval_Face","Pale_Skin","Pointy_Nose",
"Receding_Hairline","Rosy_Cheeks","Sideburns","Smiling","Straight_Hair",
"Wavy_Hair","Wearing_Earrings","Wearing_Hat","Wearing_Lipstick",
"Wearing_Necklace","Wearing_Necktie","Young"]

PHRASES={
"black hair":"Black_Hair","blond hair":"Blond_Hair","brown hair":"Brown_Hair",
"wavy hair":"Wavy_Hair","straight hair":"Straight_Hair",
"glasses":"Eyeglasses","eyeglasses":"Eyeglasses","spectacles":"Eyeglasses",
"smiling":"Smiling","smile":"Smiling","young":"Young","male":"Male","man":"Male",
"mustache":"Mustache","moustache":"Mustache","goatee":"Goatee",
"earrings":"Wearing_Earrings","necklace":"Wearing_Necklace","necktie":"Wearing_Necktie",
"hat":"Wearing_Hat","big nose":"Big_Nose","pointy nose":"Pointy_Nose",
"oval face":"Oval_Face","bushy eyebrows":"Bushy_Eyebrows","arched eyebrows":"Arched_Eyebrows",
"rosy cheeks":"Rosy_Cheeks","narrow eyes":"Narrow_Eyes","chubby":"Chubby",
"double chin":"Double_Chin","bald":"Bald","bangs":"Bangs",
"high cheekbones":"High_Cheekbones","short beard":"No_Beard","no beard":"No_Beard"}

def parse_prompt(prompt):
    text=prompt.lower()
    v=np.zeros(40,dtype=np.float32); found=[]
    for phrase,attr in PHRASES.items():
        if phrase in text:
            i=ATTRIBUTES.index(attr); v[i]=1.; found.append(attr)
    return v,sorted(set(found))
