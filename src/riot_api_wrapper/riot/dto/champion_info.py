from dataclasses import dataclass, field

@dataclass(frozen=True, slots=True)
class ChampionInfoDto:
    new_player: list[int] = field(default_factory=list)
    sr: list[int] = field(default_factory=list)