from app.db.database import Base
from sqlalchemy.orm import Mapped , mapped_column
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key = true)
    full_name: Mapped[str] = mapped_column(nullable = false)
    email: Mapped[str] = mapped_column(
        unique = true,
        nullable = false 
    )

    password_hash: Mapped[str] = mapped_column(nullable = False)

    created_at: Mapped[datetime] = mapped_column(
        default = datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        default = datetime.utcnow,
        onupdate = datetime.utcnow
    )
 

