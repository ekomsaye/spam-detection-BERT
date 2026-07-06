from transformers import AutoTokenizer, AutoModelForSequenceClassification
import streamlit as st
import torch

MODEL_NAME = "ekomsaye/spam-detection-bert"


@st.cache_resource(show_spinner="Loading Guardian AI...")
def bert_model_loader():
    """
    Downloads the model from Hugging Face the first time only.
    Afterwards it is loaded from the local cache.
    """

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME
    )

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    model.to(device)
    model.eval()

    return tokenizer, model, device