from pydantic import Field

from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.enums.state import State
from riot_api_wrapper.riot.enums.tracking import Tracking

class ChallengeConfigInfoDto(DtoModel):
    id: int = 0
    localized_names: dict[str, dict[str, str]] = Field(default_factory=dict)
    state: State = State.DISABLED
    tracking: Tracking | None = None
    start_timestamp: int | None = None
    end_timestamp: int | None = None
    leaderboard: bool = False
    thresholds: dict[str, float] = Field(default_factory=dict)