from pydantic import Field

from riot_api_wrapper.riot.dto.model import DtoModel

class MetadataTimeLineDto(DtoModel):
    data_version: str = ''
    match_id: str = ''
    participants: list[str] = []

class ParticipantTimeLineDto(DtoModel):
    participant_id: int = 0
    puuid: str = ''

class EventsTimeLineDto(DtoModel):
    timestamp: int = 0
    real_timestamp: int = 0
    type: str = ''

class ChampionStatsDto(DtoModel):
    ability_haste: int = 0
    ability_power: int = 0
    armor: int = 0
    armor_pen: int = 0
    armor_pen_percent: int = 0
    attack_damage: int = 0
    attack_speed: int = 0
    bonus_armor_pen_percent: int = 0
    bonus_magic_pen_percent: int = 0
    cc_reduction: int = 0
    cooldown_reduction: int = 0
    health: int = 0
    health_max: int = 0
    health_regen: int = 0
    lifesteal: int = 0
    magic_pen: int = 0
    magic_pen_percent: int = 0
    magic_resist: int = 0
    movement_speed: int = 0
    omnivamp: int = 0
    physical_vamp: int = 0
    power: int = 0
    power_max: int = 0
    power_regen: int = 0
    spell_vamp: int = 0

class DamageStatsDto(DtoModel):
    magic_damage_done: int = 0
    magic_damage_done_to_champions: int = 0
    magic_damage_taken: int = 0
    physical_damage_done: int = 0
    physical_damage_done_to_champions: int = 0
    physical_damage_taken: int = 0
    total_damage_done: int = 0
    total_damage_done_to_champions: int = 0
    total_damage_taken: int = 0
    true_damage_done: int = 0
    true_damage_done_to_champions: int = 0
    true_damage_taken: int = 0

class PositionDto(DtoModel):
    x: int = 0
    y: int = 0

class ParticipantFrameDto(DtoModel):
    champion_stats: ChampionStatsDto = Field(default_factory=ChampionStatsDto)
    current_gold: int = 0
    damage_stats: DamageStatsDto = Field(default_factory=DamageStatsDto)
    gold_per_second: int = 0
    jungle_minions_killed: int = 0
    level: int = 0
    minions_killed: int = 0
    participant_id: int = 0
    position: PositionDto = Field(default_factory=PositionDto)
    time_enemy_spent_controlled: int = 0
    total_gold: int = 0
    xp: int = 0

class ParticipantFramesDto(DtoModel):
    one: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="1")
    two: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="2")
    tree: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="3")
    four: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="4")
    five: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="5")
    six: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="6")
    seven: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="7")
    eight: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="8")
    nine: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="9")
    ten: ParticipantFrameDto = Field(default_factory=ParticipantFrameDto, alias="10")

class FramesTimeLineDto(DtoModel):
    events: list[EventsTimeLineDto]
    participant_frames: ParticipantFramesDto
    timestamp: int = 0

class InfoTimeLineDto(DtoModel):
    end_of_game_result: str = ''
    frame_interval: int = 0
    game_id: int = 0
    participants: list[ParticipantTimeLineDto] = []
    frames: list[FramesTimeLineDto] = []

class TimelineDto(DtoModel):
    metadata: MetadataTimeLineDto = Field(default_factory=MetadataTimeLineDto)
    info: InfoTimeLineDto = Field(default_factory=InfoTimeLineDto)