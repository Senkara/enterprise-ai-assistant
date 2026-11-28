from app.services.openai_services import generate_openai_response
from app.services.anthropic_service import generate_anthropic_response


def generate_response(messages, model, provider="openai"):
    if provider == "openai":
        return generate_openai_response(messages, model)

    elif provider == "anthropic":
        return generate_anthropic_response(messages, model)

    else:
        raise ValueError("Unsupported provider")