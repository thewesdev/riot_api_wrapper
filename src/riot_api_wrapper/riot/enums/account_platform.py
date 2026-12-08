from enum import Enum

from riot_api_wrapper.riot.enums.account_region import AccountRegionDto

class AccountPlatformDto(str, Enum):
    BR1 = "br1"
    EUN1 = "eun1"
    EUW1 = "euw1"
    JP1 = "jp1"
    KR = "kr"
    LA1 = "la1"
    LA2 = "la2"
    NA1 = "na1"
    OC1 = "oc1"
    TR1 = "tr1"
    RU = "ru"
    PH2 = "ph2"
    SG2 = "sg2"
    TH2 = "th2"
    TW2 = "tw2"
    VN2 = "vn2"

    @property
    def region(self) -> AccountRegionDto:
        return _PLATFORM_TO_REGION[self]

    @property
    def host(self) -> str:
        return f"{self.value}.api.riotgames.com"

_PLATFORM_TO_REGION = {
    AccountPlatformDto.NA1: AccountRegionDto.AMERICAS,
    AccountPlatformDto.BR1: AccountRegionDto.AMERICAS,
    AccountPlatformDto.LA1: AccountRegionDto.AMERICAS,
    AccountPlatformDto.LA2: AccountRegionDto.AMERICAS,
    AccountPlatformDto.OC1: AccountRegionDto.SEA,
    AccountPlatformDto.KR: AccountRegionDto.ASIA,
    AccountPlatformDto.JP1: AccountRegionDto.ASIA,
    AccountPlatformDto.EUN1: AccountRegionDto.EUROPE,
    AccountPlatformDto.EUW1: AccountRegionDto.EUROPE,
    AccountPlatformDto.TR1: AccountRegionDto.EUROPE,
    AccountPlatformDto.RU: AccountRegionDto.EUROPE,
    AccountPlatformDto.PH2: AccountRegionDto.SEA,
    AccountPlatformDto.SG2: AccountRegionDto.SEA,
    AccountPlatformDto.TH2: AccountRegionDto.SEA,
    AccountPlatformDto.TW2: AccountRegionDto.SEA,
    AccountPlatformDto.VN2: AccountRegionDto.SEA
}