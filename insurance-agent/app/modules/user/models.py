
from app.common.models import Base, CreateAtMixin, UpdateAtMixin
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import BIGINT
class Users(Base, CreateAtMixin, UpdateAtMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        BIGINT,
        primary_key=True,
    )
