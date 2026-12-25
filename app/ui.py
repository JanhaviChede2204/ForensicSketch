import gradio as gr
from .generator import generate
from .db import save_case
from .reports import create_report
import uuid

def build_demo():
    def gen(prompt,seed):
        try:
            paths,attrs=generate(prompt,5,int(seed))
            return paths,'Detected: '+', '.join(attrs)
        except Exception as e:
            return [],str(e)
    def save(prompt,path):
        if not path: return 'Select a generated image.'
        cid='FS-'+uuid.uuid4().hex[:8].upper()
        save_case(cid,prompt,path)
        return f'Case {cid} saved. PDF: {create_report(cid,prompt,path)}'
    with gr.Blocks(title='ForensicSketch') as demo:
        gr.Markdown('# ForensicSketch\n### Prompt-Based AI Facial Composite Generator')
        gr.Markdown('Academic synthetic-face prototype. It does not identify real people.')
        prompt=gr.Textbox(label='Describe the person',lines=5,placeholder='Young male with black wavy hair, eyeglasses, short beard and a slight smile.')
        seed=gr.Number(value=42,precision=0,label='Random seed')
        btn=gr.Button('✨ Generate Candidates',variant='primary')
        status=gr.Markdown()
        gallery=gr.Gallery(label='Generated candidates',columns=5,height=320)
        selected=gr.Textbox(label='Selected image path')
        savebtn=gr.Button('Save Case + Generate PDF')
        savestatus=gr.Markdown()
        btn.click(gen,[prompt,seed],[gallery,status])
        gallery.select(lambda evt: str(evt.value) if hasattr(evt,'value') else '',None,selected)
        savebtn.click(save,[prompt,selected],savestatus)
    return demo
