from riot_api_wrapper.riot.dto.model import DtoModel

class AccountDto(DtoModel):
    puuid: str = ''
    game_name: str = ''
    tag_line: str = ''