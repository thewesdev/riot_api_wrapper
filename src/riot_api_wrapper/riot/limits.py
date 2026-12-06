from dataclasses import dataclass
from time import monotonic

@dataclass
class RiotApiLimits:
    _usage: int
    _window_start: float
    limit: int
    period: int

    def __init__(self, req_limit: int = 0, period: int = 0):
        self._usage = 0
        self._window_start = monotonic()
        self.limit = req_limit
        self.period = period

    def _reset_usage(self) -> None:
        self._usage = 0
        self._window_start = monotonic()
    
    def _reset_if_expired(self) -> None:
        if monotonic() - self._window_start > self.period:
            self._reset_usage()

    def verify_limit(self) -> bool:
        self._reset_if_expired()
        return self._usage >= self.limit

    def increment_usage(self) -> None:
        self._reset_if_expired()
        self._usage += 1

    def get_usage(self) -> int:
        self._reset_if_expired()
        return self._usage