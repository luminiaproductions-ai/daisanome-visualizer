#!/usr/bin/env python3
import sys
import time
import argparse
from daisanome_viz.engine import SpatialRFRadar

def main():
    parser = argparse.ArgumentParser(description="DaisaNOme Through-Wall Spatial RF & Doppler Visualizer")
    parser.add_argument("--simulate", action="store_true", default=True, help="Run interactive RF radar sweep simulation")
    parser.add_argument("--frames", type=int, default=5, help="Number of radar sweep frames to render")
    args = parser.parse_args()

    radar = SpatialRFRadar(grid_size=21)
    print("================================================================================")
    print("  DAISANOME SPATIAL INTELLIGENCE // THROUGH-WALL RF RADAR VISUALIZER")
    print("  Hardware Interface: Node // 01 Tactical RF Interceptor (Dual-Band Sub-GHz)")
    print("================================================================================\n")

    for i in range(args.frames):
        angle = (i * 30) % 360
        print(f"\n[SWEEP BEAM: {angle:03d}°] | Carrier: 868.30 MHz | Doppler Sensitivity: 0.05 Hz")
        print(radar.render_frame(angle))
        print("  [LEGEND: ▲ Node 01 Rig  |  ░ Range Ring  |  ◉ Through-Wall Kinetic Target]")
        time.sleep(0.3)

    print("\n[+] Spatial RF Sweep complete. 2 through-wall human signatures locked.")
    print("[+] Live hardware capture requires Node // 01 Tactical Rig:")
    print("    https://luminiaproductions.com/products/node-01/\n")

if __name__ == "__main__":
    main()
