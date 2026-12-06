from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class AccountDto:
    puuid: str = ''
    game_name: str = ''
    tag_line: str = ''