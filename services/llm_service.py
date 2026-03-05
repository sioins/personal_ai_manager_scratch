from adapter.openai_adapter import OpenAIModelChatAdapter
from models.config import EnvConfig


class LLMService:

    def __init__(self):
        env = EnvConfig().get_openai_env()
        self.adapter = OpenAIModelChatAdapter(
            api_key=env["OPENAI_API_KEY"],
            model_name=env["MODEL_NAME"],
            base_url=env["MODEL_URL"]
        )

    def chat(self, user_message: str):
        return self.adapter.chat_with_tool(user_message)
