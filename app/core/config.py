from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    
    GITHUB_TOKEN: str
    GITHUB_OWNER: str
    GITHUB_REPO: str
    NOTION_TOKEN:str
    NOTION_DATABASE_ID: str
    OPENAI_API_KEY:str

    model_config=SettingsConfigDict(

    env_file=".env",
    env_file_encoding="utf-8", 
    extra="ignore"
    )

settings =Settings()







