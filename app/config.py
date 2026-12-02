import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    access_token = os.getenv("WHATSAPP_ACCESS_TOKEN", "")
    phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID", "")
    waba_id = os.getenv("WHATSAPP_BUSINESS_ACCOUNT_ID", "")
    verify_token = os.getenv("WHATSAPP_VERIFY_TOKEN", "")
    app_secret = os.getenv("META_APP_SECRET", "")
    graph_api_version = os.getenv("GRAPH_API_VERSION", "v25.0")

    @property
    def graph_url(self) -> str:
        return f"https://graph.facebook.com/{self.graph_api_version}"

settings = Settings()
