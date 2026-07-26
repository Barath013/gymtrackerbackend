from motor.motor_asyncio import AsyncIOMotorClient
from settings.settings import MONGO_URI,DATABASE_NAME

Client = AsyncIOMotorClient(MONGO_URI)
db = Client[DATABASE_NAME]