import torch
import gradio as gr

def greet(name):
    return f"Hello {name}!"

from transformers import pipeline
# text_summary = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6", device=-1)

model_path = "./Models/distilbart"
text_summary = pipeline("summarization", model=model_path, device=-1)

# text = '''Elon Reeve Musk (/ˈiːlɒn/ ⓘ EE-lon; born June 28, 1971) is an industrialist. He is the chief executive officer (CEO) and largest shareholder of Tesla and SpaceX and has been the wealthiest person in the world since 2025, briefly becoming the only trillionaire (in terms of US dollars) in June 2026; as of December 2026, Forbes estimates his net worth to be $919 billion.

# Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated to Canada in 1989; he has Canadian citizenship as his mother Maye was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California, United States, to pursue business ventures. In 1995, he co-founded Zip2, a web software company. Following its sale in 1999, he co-founded X.com, an e-commerce payment system that merged with Confinity in March 2000 to form PayPal.'''

# print(text_summary(text))

def summary(input):
    output = text_summary(input)
    return output[0]['summary_text']

gr.close_all()
demo = gr.Interface(fn = summary,
                    inputs = [gr.Textbox(label = "Input text to summarize", lines = 6)], 
                    outputs = [gr.Textbox(label = "Summarized Text", lines = 4)], 
                    title = "Text Summarizer", 
                    description = "This is a text summarizer app that uses the distilbart-cnn-12-6 model from Hugging Face. You can input any text and get a summarized version of it."
                    )
demo.launch(share = True)