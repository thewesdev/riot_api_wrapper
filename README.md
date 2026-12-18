# Riot API Wrapper (LoL Prototype)

This project is an **asynchronous Python wrapper** for the Riot Games public API, focused exclusively on League of Legends (LoL) endpoints. The goal is to serve as a basic prototype to facilitate consuming LoL REST APIs in Python projects.

> **Note:** Some endpoints (such as accounts) may return data from other games, but the wrapper is designed and tested only for the League of Legends ecosystem.

## Features
- Implementation of the main LoL REST endpoints:
  - account-v1
  - champion-mastery-v4
  - champion-v3
  - clash-v1
  - league-exp-v4
  - league-v4
  - lol-challenges-v1
  - lol-status-v4
  - match-v5
  - spectator-v5
  - summoner-v4
- Modular structure, easy to extend.
- Strong typing with Pydantic.
- Asynchronous requests with httpx.

## Limitations
- **Only LoL endpoints are implemented.**
- No dedicated support for other Riot games (TFT, VALORANT, etc).
- Tournament endpoints (including stub) are not implemented, as they are not accessible with a development API key.
- Several other endpoints that require production API keys or special permissions are intentionally not implemented.
- No automated tests.
- Prototype: interface and coverage may change.

## Installation

```bash
pip install -r requirements.txt
```

## Basic usage

```python
from riot_api_wrapper import RiotApi, ApiType

api = RiotApi("YOUR_API_KEY", ApiType.PERSONAL)
# Example async usage:
# await api.accounts.get_account_by_riot_id("nick", "tag")
```

See usage examples in `src/riot_api_wrapper/__init__.py`.

## Requirements
- Python 3.15+
- A valid Riot API Key (https://developer.riotgames.com/)

## Notice
This wrapper is a prototype, made for study and experimentation. It is not recommended for production use without further review and testing.

---

Contributions are welcome!
