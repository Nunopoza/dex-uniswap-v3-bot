import json
from dotenv import load_dotenv
import os


def load_config():
    load_dotenv()
    with open('config/config.example.json') as f:
        return json.load(f)
