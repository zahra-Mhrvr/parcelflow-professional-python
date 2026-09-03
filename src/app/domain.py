from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass(frozen=True, slots=True)
class ResourceName:
    value: str

    def __post_init__(self) -> None:
        normalized = self.value.strip()
        if not normalized:
            raise ValueError("Name is required.")
        object.__setattr__(self, "value", normalized)


@dataclass(slots=True)
class Resource:
    name: ResourceName
    id: UUID = uuid4()
