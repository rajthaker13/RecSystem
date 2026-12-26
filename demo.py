"""A small offline version of the project's cosine-similarity approach.

The inputs are fictional video titles and viewing histories. The demo reads no
files, stores no viewer information and contacts no services.
"""

import argparse
from collections import Counter
from math import sqrt

CATALOG = {
    "sketch": "Sketching with pencil",
    "ink": "Drawing with ink",
    "color": "Mixing colors",
    "light": "Light and shadow",
    "camera": "Camera basics",
    "portrait": "Portrait photography",
    "frame": "Framing a photograph",
}
HISTORIES = (
    ("sketch", "ink", "color"),
    ("color", "ink", "sketch", "light"),
    ("camera", "light", "portrait"),
    ("camera", "frame", "portrait"),
    ("frame", "light", "ink"),
)


def cosine(a, b):
    """Cosine similarity of two sparse count vectors, zero for empty inputs."""
    norm = sqrt(sum(n * n for n in a.values()) * sum(n * n for n in b.values()))
    return sum(n * b.get(item, 0) for item, n in a.items()) / norm if norm else 0.0


def recommend(watched, histories=HISTORIES):
    """Accumulate one similarity vote per unseen title from each neighbor."""
    viewer = Counter(watched)
    scores = Counter()
    for history in histories:
        neighbor = Counter(history)
        weight = cosine(viewer, neighbor)
        if weight > 0:
            for item in neighbor.keys() - viewer.keys():
                scores[item] += weight
    return sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "videos",
        nargs="*",
        metavar="VIDEO",
        help="Choose from " + ", ".join(CATALOG),
    )
    watched = parser.parse_args().videos or ["sketch", "ink"]
    for video in watched:
        if video not in CATALOG:
            parser.error(f"Unknown video {video!r}. Choose from {', '.join(CATALOG)}.")
    print("Watched:", ", ".join(CATALOG[v] for v in watched))
    ranked = recommend(watched)
    if not ranked:
        print("No unseen titles with a matching history.")
    for slug, score in ranked:
        print(f"{score:.3f}  {CATALOG[slug]}")


if __name__ == "__main__":
    main()
