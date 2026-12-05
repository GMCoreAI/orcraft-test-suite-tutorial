from __future__ import annotations

import re

#: The maze sizes the manual flows offer, each as width x height.
MAZE_SIZES = ("5 x 8", "10 x 12", "20 x 16")


def parse_maze_size(text: str) -> tuple[int, int] | None:
	"""The width and height a size such as "12 x 9" names, or None when the text is not a size."""
	match = re.fullmatch(r"\s*(\d+)\s*[xX]\s*(\d+)\s*", text)
	if match is None:
		return None
	width, height = int(match.group(1)), int(match.group(2))
	if width < 1 or height < 1:
		return None
	return width, height
