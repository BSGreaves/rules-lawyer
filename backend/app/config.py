from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    anthropic_api_key: str = ""
    openai_api_key: str = ""
    cohere_api_key: str = ""
    langfuse_public_key: str = ""
    langfuse_secret_key: str = ""
    langfuse_host: str = "https://cloud.langfuse.com"

    llm_model: str = "claude-sonnet-4-6"
    embedding_model: str = "text-embedding-3-small"
    chroma_path: str = "../data/chroma"
    pdf_path: str = "../data/pdfs"


settings = Settings()
