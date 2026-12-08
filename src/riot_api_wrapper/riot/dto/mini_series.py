from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class MiniSeriesDto:
    losses: int = 0
    progress: str = ''
    target: int = 0
    wins: int = 0