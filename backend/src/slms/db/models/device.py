from enum import StrEnum

from sqlalchemy import Enum as SAEnum, select
from sqlalchemy import String
from sqlalchemy.orm import Mapped, Session, mapped_column

from slms.db.base import Base


class DeviceType(StrEnum):
    ENTRYPOINT = "entrypoint"


class Device(Base):
    __tablename__ = "device"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    api_key_hash: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    type: Mapped[DeviceType] = mapped_column(
        SAEnum(
            DeviceType,
            native_enum=False,
            values_callable=lambda enum: [e.value for e in enum],
            create_constraint=True,
            name="user_role",
        ),
        nullable=False,
        default=DeviceType.ENTRYPOINT,
    )


class DeviceRepository:

    def __init__(self, session: Session):
        self.session = session

    def create(
        self,
        api_key_hash: str,
        device_type: DeviceType = DeviceType.ENTRYPOINT,
    ) -> Device:
        device = Device(
            api_key_hash=api_key_hash,
            type=device_type,
        )

        self.session.add(device)
        self.session.flush()

        return device

    def get_by_id(self, device_id: int) -> Device | None:
        stmt = select(Device).where(Device.id == device_id)
        return self.session.scalar(stmt)

    def get_by_api_key_hash(self, api_key_hash: str) -> Device | None:
        stmt = select(Device).where(
            Device.api_key_hash == api_key_hash
        )
        return self.session.scalar(stmt)

    def get_all(self) -> list[Device]:
        stmt = select(Device)
        return list(self.session.scalars(stmt).all())

    def update(
        self,
        device: Device,
        *,
        device_type: DeviceType | None = None,
    ) -> Device:
        if device_type is not None:
            device.type = device_type

        self.session.flush()
        return device

    def delete(self, device: Device) -> None:
        self.session.delete(device)
        self.session.flush()
     
        