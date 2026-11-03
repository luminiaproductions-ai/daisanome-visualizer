import math
import time
import random
from typing import List, Dict, Any

class SpatialRFRadar:
    """Simulates through-wall spatial RF Doppler synthesis for DaisaNOme."""
    def __init__(self, grid_size: int = 21):
        self.grid_size = grid_size
        self.center = grid_size // 2
        self.targets = [
            {"angle": 45, "distance": 6, "motion": "breathing_respiration", "velocity_cm_s": 0.4},
            {"angle": 210, "distance": 8, "motion": "ambulatory_walking", "velocity_cm_s": 110.0}
        ]

    def render_frame(self, sweep_angle: float) -> str:
        grid = [["·" for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        grid[self.center][self.center] = "▲" # Node // 01 Observer Position

        # Draw concentric range rings
        for r in [4, 7, 9]:
            for a in range(0, 360, 15):
                rad = math.radians(a)
                x = int(self.center + r * math.cos(rad))
                y = int(self.center + r * math.sin(rad))
                if 0 <= x < self.grid_size and 0 <= y < self.grid_size:
                    if grid[y][x] == "·":
                        grid[y][x] = "░"

        # Draw radar sweep beam
        rad_sweep = math.radians(sweep_angle)
        for d in range(1, self.center):
            sx = int(self.center + d * math.cos(rad_sweep))
            sy = int(self.center + d * math.sin(rad_sweep))
            if 0 <= sx < self.grid_size and 0 <= sy < self.grid_size and grid[sy][sx] != "▲":
                grid[sy][sx] = "╱" if (sweep_angle % 180 > 90) else "╲"

        # Render detected through-wall signatures
        for t in self.targets:
            rad_t = math.radians(t["angle"])
            tx = int(self.center + t["distance"] * math.cos(rad_t))
            ty = int(self.center + t["distance"] * math.sin(rad_t))
            if 0 <= tx < self.grid_size and 0 <= ty < self.grid_size:
                grid[ty][tx] = "◉" # Kinetic human presence signature

        lines = ["".join(row) for row in grid]
        return "\n".join(lines)
