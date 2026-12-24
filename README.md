# Text Summarizer

A simple text summarization application built using Hugging Face Transformers and Gradio. It uses a pretrained DistilBART model to generate concise summaries of input text.

## Tech Stack

- Python
- PyTorch
- Hugging Face Transformers
- Gradio

## Model

[sshleifer/distilbart-cnn-12-6](https://huggingface.co/sshleifer/distilbart-cnn-12-6)

The model runs locally on the CPU and performs abstractive text summarization.

## Installation

Create and activate a virtual environment.

```bash
python -m venv .venv
```

**Windows**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

Install the required dependencies.

```bash
pip install -r requirements.txt
```

Download the model weights (approximately 1.22 GB). This step is required only once.

```bash
python download_script.py
```

## Usage

Run the application.

```bash
python text_summarizer.py
```

Open the local URL displayed in the terminal, enter the text you want to summarize, and submit it to generate a summary.

## Limitations

- Long inputs may exceed the model's token limit.
- Generated summaries may contain factual inaccuracies.
- Inference speed depends on the available hardware.