from dataclasses import dataclass


@dataclass(frozen=True)
class CardId:
    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError("CardId no puede estar vacío")
