
import hashlib
import secrets

from slms.db.models.device import Device, DeviceRepository, DeviceType


class DeviceService:

    def __init__(self, repository: DeviceRepository):
        self.repository = repository

    @staticmethod
    def _generate_api_key() -> str:
        return secrets.token_urlsafe(32)

    @staticmethod
    def _hash_api_key(api_key: str) -> str:
        return hashlib.sha256(
            api_key.encode("utf-8")
        ).hexdigest()

    def create_device(
        self,
        device_type: DeviceType = DeviceType.ENTRYPOINT,
    ) -> tuple[Device, str]:

        api_key = self._generate_api_key()
        api_key_hash = self._hash_api_key(api_key)

        device = self.repository.create(
            api_key_hash=api_key_hash,
            device_type=device_type,
        )

        return device, api_key

    def get_device(self, device_id: int) -> Device | None:
        return self.repository.get_by_id(device_id)

    def get_devices(self) -> list[Device]:
        return self.repository.get_all()

    def update_device(
        self,
        device_id: int,
        device_type: DeviceType,
    ) -> Device | None:

        device = self.repository.get_by_id(device_id)

        if device is None:
            return None

        return self.repository.update(
            device,
            device_type=device_type,
        )

    def delete_device(self, device_id: int) -> bool:
        device = self.repository.get_by_id(device_id)

        if device is None:
            return False

        self.repository.delete(device)
        return True

    def authenticate(self, api_key: str) -> Device | None:
        api_key_hash = self._hash_api_key(api_key)

        return self.repository.get_by_api_key_hash(
            api_key_hash
        )
