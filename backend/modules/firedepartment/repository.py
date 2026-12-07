from modules.firedepartment.models import FireDepartment
from modules.utils.repository import BaseRepository


class FireDepartmentRepository(BaseRepository[FireDepartment, int]):
    model = FireDepartment
