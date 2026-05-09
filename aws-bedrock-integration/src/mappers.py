from .models import ModelRequest, Message, Content, InferenceConfig
def to_model_request(prompt_text: str) -> ModelRequest:
    message = Message(role="user", content=[Content(text=f"Please analyze the sentiment of the following text and classify it as positive, negative, or neutral. Also provide a confidence score between 0 and 1. Text: {prompt_text}")])
    inference_config = InferenceConfig(maxTokens=512, temperature=0.7)
    return ModelRequest(messages=[message], inferenceConfig=inference_config)

