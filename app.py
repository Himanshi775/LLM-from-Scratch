from flask import Flask, request, jsonify, render_template
import torch
import ollama
from transformers import GPT2LMHeadModel, GPT2Tokenizer

try:
    import ollama
    ollama_available = True
except ImportError:
    ollama = None
    ollama_available = False

app = Flask(__name__)

# Load the fine-tuned GPT-2 model
model_name = "gpt2-medium"
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = GPT2LMHeadModel.from_pretrained(model_name).to(device)
try:
    checkpoint = torch.load("gpt2-medium355M-sft.pth", map_location=device)
    if isinstance(checkpoint, dict):
        if "model_state_dict" in checkpoint:
            checkpoint = checkpoint["model_state_dict"]
        elif "state_dict" in checkpoint:
            checkpoint = checkpoint["state_dict"]
    model.load_state_dict(checkpoint)
    print("Loaded fine-tuned checkpoint successfully.")
except Exception as e:
    print("Warning: could not load fine-tuned checkpoint:", e)
    print("Falling back to base GPT-2 medium model.")
model.eval()
tokenizer = GPT2Tokenizer.from_pretrained(model_name)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    prompt = data['prompt']
    model_type = data.get('model', 'gpt2')  # Default to GPT-2
    if model_type == 'gpt2':
        inputs = tokenizer(prompt, return_tensors='pt').to(device)
        gen_kwargs = {
            'max_new_tokens': 120,
            'do_sample': True,
            'temperature': 0.8,
            'top_p': 0.92,
            'top_k': 50,
            'repetition_penalty': 1.2,
            'pad_token_id': tokenizer.eos_token_id,
        }
        with torch.no_grad():
            outputs = model.generate(**inputs, **gen_kwargs)
        response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    elif model_type == 'llama3':
        if not ollama_available:
            response = "Llama3 is unavailable because the Python 'ollama' package is not installed. Install it with 'pip install ollama'."
        else:
            try:
                response = ollama.generate(model='llama3', prompt=prompt)['response']
            except Exception as e:
                response = f"Error with Llama3: {str(e)}. Make sure Ollama is running and Llama3 is pulled."
    else:
        response = "Unknown model selected."
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)