#!/usr/bin/env -S uv run --script --upgrade
#
# /// script
# dependencies = ["osxphotos"]
# ///

from osxphotos import PhotosDB
from osxphotos._constants import _UNKNOWN_PERSON
from osxphotos.cli.verbose import verbose_print
from osxphotos.photosalbum import PhotosAlbum


def get_person_photos(person_info):
    """Workaround for bug #1489 in osxphotos, will be fixed in next release"""
    try:
        return person_info.photos
    except KeyError:
        return []


def main():
    """Find top 10 unnamed faces in Photos library and add them to albums."""
    photosdb = PhotosDB(verbose=verbose_print(), rich=True)
    unnamed_persons = [p for p in photosdb.person_info if p.name == _UNKNOWN_PERSON]
    print(f"Found {len(unnamed_persons)} unnamed persons")

    top_10_unnamed = sorted(
        unnamed_persons, key=lambda x: len(get_person_photos(x)), reverse=True
    )[:10]

    for p in top_10_unnamed:
        photos = get_person_photos(p)
        if not photos:
            continue
        album_name = p.uuid
        print(f"Creating album '{album_name}' with {len(photos)} photos")
        album = PhotosAlbum(f"Unnamed people and pets/{album_name}", split_folder="/")
        album.update(photos)


if __name__ == "__main__":
    main()
