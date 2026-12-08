from dataclasses import dataclass, field

@dataclass(frozen=True, slots=True)
class TournamentPhaseDto:
    id: int = 0
    registration_time: int = 0
    start_time: int = 0
    cancelled: bool = False

@dataclass(frozen=True, slots=True)
class TournamentDto:
    id: int = 0
    theme_id: int = 0
    name_key: str = ''
    name_key_secondary: str = ''
    schedule: list[TournamentPhaseDto] = field(default_factory=list)