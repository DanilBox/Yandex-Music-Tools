from collections import Counter
from typing import TYPE_CHECKING, Protocol, TypeGuard

from common import TrackType, get_last_save_date, get_tracks_by_date

if TYPE_CHECKING:
    from yandex_music import Artist


class ArtistWithInfo(Protocol):
    name: str
    id: int


def is_catalog_artist(artist: Artist) -> TypeGuard[ArtistWithInfo]:
    return artist.name is not None and artist.id is not None


def main() -> None:
    last_date = get_last_save_date()
    tracks = get_tracks_by_date(TrackType.LIKES, last_date)

    artists_counter: Counter[tuple[str, int]] = Counter()
    for track in tracks:
        for artist in track.artists:
            if not is_catalog_artist(artist):
                # Песня загружена руками
                continue

            artists_counter.update([(artist.name, artist.id)])

    print(f"Статистика по {artists_counter.total()} авторам за {last_date}:")
    for (artist_name, _), count in artists_counter.most_common():
        print(f"{artist_name} - {count}")


if __name__ == "__main__":
    main()
