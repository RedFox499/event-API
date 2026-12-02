from dotenv import load_dotenv
import os

load_dotenv()
def get_key():
    key = os.getenv("SECRET_KEY")
    if key is None:
        raise ValueError("SECRET_KEY is not set")
    return key

def get_algorithm():
    return os.getenv('ALGORITHM', "HS256")

def get_exp_time():
    return int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES', '30'))
