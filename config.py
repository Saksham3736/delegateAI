# Configuration file
import os 
from dotenv import load_dotenv
from google import genai
from elevenlabs import ElevenLabs

# LOAD ENVIRONEMNT
load_dotenv() # reading the env file

# Read API Keys
GENAI_API_KEY = os.getenv("GENAI_API_KEY")

# Elvenelabs requirements
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
ELVENELABS_AGENT_ID = os.getenv('ELVENELABS_AGENT_ID')
ELEVENLABS_PHONE_NUMBER_ID = os.getenv('ELEVENLABS_PHONE_NUMBER_ID')

# Database requirements
MONGODB_USERNAME = os.getenv("MONGODB_USERNAME")
MONGODB_PASSWORD = os.getenv("MONGODB_PASSWORD")
MONGODB_CLUSTER = os.getenv("MONGODB_CLUSTER")
MONGODB_URI = f"mongodb+srv://{MONGODB_USERNAME}:{MONGODB_PASSWORD}@{MONGODB_CLUSTER}"
DB_NAME = 'trcs102'


# Initialisation client
genai_client = genai.Client(api_key=GENAI_API_KEY)
elevenlabs_client = ElevenLabs(api_key=ELEVENLABS_API_KEY)