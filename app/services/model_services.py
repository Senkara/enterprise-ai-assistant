SUPPORTED_MODELS = {
    "openai":["gpt-4o-mini","gpt-4o"],
    "anthropic":["claude-sonnet-4-6"]
}
def get_supported_models():
    return SUPPORTED_MODELS

def is_model_supported(provider,model):
    return model in SUPPORTED_MODELS.get(provider,[])