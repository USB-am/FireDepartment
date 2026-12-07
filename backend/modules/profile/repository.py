import uuid

from modules.profile.models import UserProfile
from modules.utils.repository import BaseRepository


class UserProfileRepository(BaseRepository[UserProfile, uuid.UUID]):
    model = UserProfile
