from dotenv import load_dotenv
import os


# Загрузка переменных окружения
load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
SSH_ADDRES_OR_HOST = os.getenv('SSH_ADDRES_OR_HOST')
SSH_USERNAME = os.getenv('SSH_USERNAME')
SSH_PASSWORD = os.getenv('SSH_PASSWORD')
REMOTE_BIND_ADDRES = os.getenv('REMOTE_BIND_ADDRES')
REMOTE_BIND_ADDRES_HOST = os.getenv('REMOTE_BIND_ADDRES_HOST')
CONNECT_HOST = os.getenv('CONNECT_HOST')
CONNECT_DATABASE = os.getenv('CONNECT_DATABASE')
CONNECT_USER = os.getenv('CONNECT_USER')
CONNECT_PASSWORD = os.getenv('CONNECT_PASSWORD')