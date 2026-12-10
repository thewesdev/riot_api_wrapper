from riot_api_wrapper.riot.dto.model import DtoModel

class PlayerClientPreferencesDto(DtoModel):
    banner_accent: str = ''
    title: str = ''
    challenge_ids: list[int] = []
    crest_border: str = ''
    prestige_crest_border_level: int = 0