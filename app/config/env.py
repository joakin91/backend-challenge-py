
from dotenv import load_dotenv
import os

load_dotenv()

class ENV:
    PORT = int(os.getenv("PORT", 3000))
