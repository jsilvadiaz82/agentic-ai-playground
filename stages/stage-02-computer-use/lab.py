"""Stage 02: Computer Use & GUI Automation (Set-of-Mark + X/Y mapping).

Run: python3 stages/stage-02-computer-use/lab.py
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DomElement:
    tag: str
    label: str
    x: int
    y: int
    width: int
    height: int


MOCK_DOM = [
    DomElement("input", "Username", 120, 80, 220, 36),
    DomElement("input", "Password", 120, 130, 220, 36),
    DomElement("button", "Sign In", 120, 190, 120, 40),
    DomElement("a", "Export Legacy CSV", 420, 260, 180, 32),
]


def apply_set_of_mark(elements: list[DomElement]) -> dict[int, DomElement]:
    """Assign numeric marks [1], [2], ... so a vision model can reference elements cleanly."""
    return {idx: el for idx, el in enumerate(elements, start=1)}


def compute_click_center(el: DomElement) -> tuple[int, int]:
    return (el.x + el.width // 2, el.y + el.height // 2)


def screenshot_changed(before_hash: str, after_hash: str) -> bool:
    return before_hash != after_hash


def run_demo(target_label: str = "Export Legacy CSV") -> tuple[int, tuple[int, int], bool]:
    marks = apply_set_of_mark(MOCK_DOM)
    for mark_id, el in marks.items():
        if el.label.lower() == target_label.lower():
            coords = compute_click_center(el)
            changed = screenshot_changed("frame_001_dashboard", "frame_002_download_started")
            return mark_id, coords, changed
    raise ValueError(f"Element not found: {target_label}")


if __name__ == "__main__":
    marks = apply_set_of_mark(MOCK_DOM)
    print("Set-of-Mark Overlay:")
    for mark_id, el in marks.items():
        print(f"  [{mark_id}] <{el.tag}> {el.label} -> center {compute_click_center(el)}")
    mark, coords, changed = run_demo()
    print(f"\nClicked mark [{mark}] at {coords} | Screenshot diff detected: {changed}")
