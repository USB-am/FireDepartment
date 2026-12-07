import uuid
from typing import TYPE_CHECKING, Optional

from sqlalchemy import UUID, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.database import Base

if TYPE_CHECKING:
    from modules.firedepartment.models import FireDepartment
    from modules.users.models import User


class UserProfile(Base):
    """Профиль Пользователя"""

    __tablename__ = "user_profile"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("user.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    call_sign: Mapped[str | None]
    firedepartment_id: Mapped[int | None] = mapped_column(
        ForeignKey("fire_department.id", ondelete="SET NULL")
    )

    firedepartment: Mapped[Optional["FireDepartment"]] = relationship(
        back_populates="profiles"
    )
    user: Mapped["User"] = relationship(back_populates="profile")
