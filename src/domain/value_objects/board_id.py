from dataclasses import dataclass


@dataclass(frozen=True)
class BoardId:
    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError("BoardId no puede estar vacío")
