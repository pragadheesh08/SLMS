
from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Response,
    status,
)
from sqlalchemy.orm import Session

from slms.api.v1.entrypoint.models import (
    DeviceCreate,
    DeviceCredentials,
    DeviceResponse,
    DeviceUpdate,
)
from slms.api.v1.entrypoint.service import DeviceService
from slms.db.dependencies import get_db
from slms.db.models.device import DeviceRepository

router = APIRouter(
    prefix="/devices",
    tags=["Devices"],
)


def get_device_service(
    db: Annotated[Session, Depends(get_db)],
) -> DeviceService:
    repository = DeviceRepository(db)
    return DeviceService(repository)


ServiceDependency = Annotated[
    DeviceService,
    Depends(get_device_service),
]


@router.post(
    "/",
    response_model=DeviceCredentials,
    status_code=status.HTTP_201_CREATED,
)
def create_device(
    request: DeviceCreate,
    service: ServiceDependency,
):
    device, api_key = service.create_device(request.type)

    return DeviceCredentials(
        id=device.id,
        type=device.type,
        api_key=api_key,
    )


@router.get(
    "/",
    response_model=list[DeviceResponse],
)
def get_devices(service: ServiceDependency):
    return service.get_devices()


@router.get(
    "/{device_id}",
    response_model=DeviceResponse,
)
def get_device(
    device_id: int,
    service: ServiceDependency,
):
    device = service.get_device(device_id)

    if device is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Device not found",
        )

    return device


@router.patch(
    "/{device_id}",
    response_model=DeviceResponse,
)
def update_device(
    device_id: int,
    request: DeviceUpdate,
    service: ServiceDependency,
):
    if request.type is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Device type cannot be null",
        )

    device = service.update_device(
        device_id,
        request.type,
    )

    if device is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Device not found",
        )

    return device


@router.delete(
    "/{device_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_device(
    device_id: int,
    service: ServiceDependency,
):
    deleted = service.delete_device(device_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Device not found",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
