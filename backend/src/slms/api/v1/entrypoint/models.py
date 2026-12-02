
from pydantic import BaseModel, ConfigDict

from slms.db.models.device import DeviceType


class DeviceCreate(BaseModel):
    type: DeviceType = DeviceType.ENTRYPOINT


class DeviceUpdate(BaseModel):
    type: DeviceType | None = None


class DeviceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    type: DeviceType


class DeviceCredentials(DeviceResponse):
    api_key: str
