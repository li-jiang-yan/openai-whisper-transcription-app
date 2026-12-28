import gradio as gr
import whisper

model = whisper.load_model('turbo')


def transcribe(file):
    return model.transcribe(file)['text']


demo = gr.Interface(fn=transcribe, inputs=['file'], outputs=['text'])

demo.launch()
