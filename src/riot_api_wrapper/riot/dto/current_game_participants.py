from pydantic import Field

from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.dto.game_customization_object import GameCustomizationObject
from riot_api_wrapper.riot.dto.perks import PerksDto

class CurrentGameParticipantDto(DtoModel):
    champion_id: int = 0
    perks: PerksDto = Field(default_factory=PerksDto)
    profile_icon_id: int = 0
    bot: bool = False
    team_id: int = 0
    puuid: str = ''
    spell1_id: int = 0
    spell2_id: int = 0
    game_customization_objects: list[GameCustomizationObject] = []
