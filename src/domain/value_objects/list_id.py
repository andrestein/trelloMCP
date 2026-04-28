from dataclasses import dataclass


@dataclass(frozen=True)
class ListId:
    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError("ListId no puede estar vacío")
