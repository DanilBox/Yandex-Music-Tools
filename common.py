import datetime as dt
import json
import sys
from enum import StrEnum
from pathlib import Path
from typing import TYPE_CHECKING

from yandex_music import Track

from base_client import null_client

if TYPE_CHECKING:
    from collections.abc import Sequence

SAVED_FOLDER = Path("tracks")


class TrackType(StrEnum):
    LIKES = "likes"
    DISLIKES = "dislikes"


def get_date_saved_tracks() -> list[str]:
    saved_date = [str(path.name) for path in SAVED_FOLDER.iterdir() if path.is_dir()]
    saved_date.sort()

    return saved_date


def get_tracks_by_date(object_type: str | TrackType, date: str = str(dt.date.today())) -> Sequence[Track]:
    track_file = SAVED_FOLDER / Path(f"{date}/{object_type}-{date}.json")
    if not track_file.exists():
        sys.exit(f"Файла '{track_file.name}' не существует")

    data = json.loads(track_file.read_text())
    if len(data) == 0:
        return []

    tracks: Sequence[Track] = Track.de_list(data, null_client())
    return tracks


def get_parent_save_date(this_date: str = str(dt.date.today())) -> str:
    saved_date = get_date_saved_tracks()

    if this_date not in saved_date:
        sys.exit(f"Дамп '{this_date}' не найден")

    parent_date = saved_date[saved_date.index(this_date) - 1]
    return parent_date


def get_last_save_date() -> str:
    saved_date = get_date_saved_tracks()
    return saved_date[-1]
