from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.database import Base

if TYPE_CHECKING:
    from modules.employee.models import Employee
    from modules.users.models import UserProfile


class FireDepartment(Base):
    """Запись о пожарной части"""

    __tablename__ = "fire_department"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(unique=True)
    address: Mapped[str] = mapped_column(nullable=False)
    number_shifts: Mapped[int] = mapped_column(nullable=False)

    profiles: Mapped[list["UserProfile"]] = relationship(
        back_populates="firedepartment"
    )
    employees: Mapped[list["Employee"]] = relationship(back_populates="firedepartment")

    def __str__(self):
        return self.title
