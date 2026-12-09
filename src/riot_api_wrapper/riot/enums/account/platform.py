from enum import Enum

from riot_api_wrapper.riot.enums.account.region import AccountRegion

class AccountPlatform(str, Enum):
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
    def region(self) -> AccountRegion:
        return _PLATFORM_TO_REGION[self]

    @property
    def host(self) -> str:
        return f"{self.value}.api.riotgames.com"

_PLATFORM_TO_REGION = {
    AccountPlatform.NA1: AccountRegion.AMERICAS,
    AccountPlatform.BR1: AccountRegion.AMERICAS,
    AccountPlatform.LA1: AccountRegion.AMERICAS,
    AccountPlatform.LA2: AccountRegion.AMERICAS,
    AccountPlatform.OC1: AccountRegion.SEA,
    AccountPlatform.KR: AccountRegion.ASIA,
    AccountPlatform.JP1: AccountRegion.ASIA,
    AccountPlatform.EUN1: AccountRegion.EUROPE,
    AccountPlatform.EUW1: AccountRegion.EUROPE,
    AccountPlatform.TR1: AccountRegion.EUROPE,
    AccountPlatform.RU: AccountRegion.EUROPE,
    AccountPlatform.PH2: AccountRegion.SEA,
    AccountPlatform.SG2: AccountRegion.SEA,
    AccountPlatform.TH2: AccountRegion.SEA,
    AccountPlatform.TW2: AccountRegion.SEA,
    AccountPlatform.VN2: AccountRegion.SEA
}