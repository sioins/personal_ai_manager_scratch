import os

from dotenv import load_dotenv


class EnvConfig:
    def __init__(self):
        load_dotenv()

    @staticmethod
    def get_openai_env():
        OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
        MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
        URL = os.getenv('URL')
        return {
            "OPENAI_API_KEY": OPENAI_API_KEY,
            "MODEL_NAME": MODEL_NAME,
            "MODEL_URL": URL
        }


if __name__ == '__main__':
    print(EnvConfig().get_openai_env().get('OPENAI_API_KEY'))
