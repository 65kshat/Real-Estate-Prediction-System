## Real Estate AI Assistant
## Standalone Streamlit Chatbot

import json
import random
import numpy as np
import torch
import nltk #type: ignore
import streamlit as st

from nltk.stem.porter import PorterStemmer #type: ignore
from nltk.tokenize import word_tokenize #type: ignore

from Chatbot.model import NeuralNet

st.set_page_config(page_title="AI Assistant", page_icon="🤖", layout="wide")
st.title("🤖 Real Estate AI Assistant")

st.markdown("Ask me anything about the Real Estate Investment Prediction System.")
nltk.download("punkt", quiet=True)
stemmer = PorterStemmer()

MODEL_PATH = r"Models\Chat.pth"
INTENTS_PATH = r"Datasets\intents.json"

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def stem(word):
    return stemmer.stem(word.lower())

def bag_of_words(tokenized_sentence, words):
    sentence_words = [stem(word) for word in tokenized_sentence]
    bag = np.zeros(len(words),  dtype=np.float32)

    for idx, word in enumerate(words):
        if word in sentence_words:
            bag[idx] = 1

    return bag

@st.cache_resource
def load_chatbot():
    data = torch.load(MODEL_PATH, map_location=device)
    model = NeuralNet(data["input_size"], data["hidden_size"], data["output_size"])
    model.load_state_dict(data["model_state"])
    model.to(device)
    model.eval()

    return (model, data["words"], data["tags"])

@st.cache_resource
def load_intents():
    with open(INTENTS_PATH, encoding="utf-8") as file:
        return json.load(file)

model, words, tags = load_chatbot()
intents = load_intents()


if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role":"assistant",

            "content":
            "Hello! I'm your Real Estate AI Assistant. "
            "How can I help you today?"
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


def get_response(sentence):
    tokens = word_tokenize(sentence)
    X = bag_of_words(tokens, words)
    X = torch.from_numpy(X).to(device)
    output = model(X)
    probabilities = torch.softmax(output, dim=0)
    confidence, predicted = torch.max(probabilities, dim=0)
    tag = tags[predicted.item()]

    print("=" * 50)
    print("Question   :", sentence)
    print("Intent     :", tag)
    print("Confidence :", round(confidence.item(), 3))
    print("=" * 50)

    if confidence.item() < 0.75:

        return (
            "I'm not quite sure what you mean. "
            "Could you rephrase your question?"
        )

    for intent in intents["intents"]:

        if intent["tag"] == tag:

            return random.choice(intent["responses"])

    return ("Sorry, I don't know how to answer that yet.")

prompt = st.chat_input("Ask me anything...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    response = get_response(prompt)

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)


## SIDEBAR

with st.sidebar:

    st.header("🤖 Example Questions")

    st.markdown(
        """
        - Tell me about the project
        - Explain crime index
        - Explain investment score
        - Show supported states
        - Dataset statistics
        - How does price prediction work?
        - What property types are available?
        - Help me upload a CSV
        """
    )

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content":
                "Hello! I'm your Real Estate AI Assistant. "
                "How can I help you today?"
            }
        ]

        st.rerun()