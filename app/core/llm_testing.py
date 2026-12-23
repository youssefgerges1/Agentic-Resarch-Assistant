from langchain.chat_models import init_chat_model
from langchain_core.language_models.chat_models import BaseChatModel

from app.core.config import settings

def get_llm(model:str | None = None,
            provider :str | None = None,
            temperature: int | None = None) -> BaseChatModel:

    active_provider = provider or settings.llm_provider
    active_model = model or settings.llm_model
    active_temperature = settings.llm_temperature if temperature is None else temperature

    kwargs : dict= {
        "model" : active_model,
        "model_provider" : active_provider,
        "temperature" : active_temperature
    }

    api_key = settings.get_api_key(provider=active_provider)
    if api_key is not None:
        kwargs["api_key"] = api_key

    if  active_provider == "ollama":
        kwargs["timeout"] = settings.llm_timeout
        kwargs["max_retries"] = settings.llm_max_retires

    return init_chat_model(**kwargs)

if __name__ == "__main__":
    llm = get_llm()
    
    question = "What is the capital of France?"

    response = llm.invoke(question)

    print(f"Provider : {settings.llm_provider}")
    print(f"Model    : {settings.llm_model}")
    print(f"Response :{response.content}")