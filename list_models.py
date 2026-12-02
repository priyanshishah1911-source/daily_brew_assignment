# list_models.py: prints every model your Groq key can use.
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ["GROQ_API_KEY"])
for model in client.models.list().data:
    print(model.id)