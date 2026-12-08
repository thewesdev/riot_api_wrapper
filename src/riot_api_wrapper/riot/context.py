from dataclasses import dataclass

from httpx import AsyncClient

from riot_api_wrapper.riot.enums.api_type import ApiType
from riot_api_wrapper.riot.limits import RiotApiLimits

@dataclass
class RiotApiContext:
    api_type: ApiType
    api_key: str
    limits: list[RiotApiLimits]
    client: AsyncClient

    def __init__(
        self,
        api_type: ApiType = ApiType.PERSONAL,
        api_key: str = '',
        limits: list[RiotApiLimits] = [],
        client: AsyncClient = AsyncClient()
    ):
        self.api_type = api_type
        self.api_key = api_key
        self.limits = limits
        self.client = client