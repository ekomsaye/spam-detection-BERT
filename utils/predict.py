from utils.load_model import bert_model_loader
import torch


def predict_sms(message):

    tokenizer, model, device = bert_model_loader()

    inputs = tokenizer(
        message,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    )

    inputs = {k: v.to(device) for k, v in inputs.items()}

    with torch.no_grad():

        outputs = model(**inputs)

        probabilities = torch.softmax(outputs.logits, dim=1)

        confidence, prediction = torch.max(
            probabilities,
            dim=1
        )

    label = "Spam" if prediction.item() == 1 else "Ham"

    return label, confidence.item()