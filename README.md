# 🐰 Bunny Hop Adventure

A beautiful 10-level Python platformer starring **Bunny** — collect carrots, dodge wolves, reach the portal!

## Requirements

- **Python 3.13+** (uses only built-in `tkinter` — zero pip installs)
- On Linux, if tkinter is missing: `sudo apt install python3-tk`

## Run

```bash
python rabbit_adventure.py
```

## Controls

| Key | Action |
|-----|--------|
| ← → / A D | Move left / right |
| ↑ / W / Space | Jump |
| ↑ / W / Space (in air) | Double jump |
| R | Restart current level |
| Esc | Pause |

## How to Play

1. **Collect all 🥕 carrots** on the level
2. Once all carrots are collected, the **✨ portal** activates — jump into it!
3. Avoid **🐺 wolves** and **spike traps** (grey triangles)
4. Falling off the screen costs a life
5. You have **3 lives** — lose them all and it's Game Over
6. Complete all **10 levels** to win!

## Scoring

| Action | Points |
|--------|--------|
| Collect a carrot | +10 |
| Complete a level | +50 |
| Life bonus (per life remaining) | +20 |

## Levels

| # | Name | Theme |
|---|------|-------|
| 1 | Sunny Meadow | Bright blue sky, green hills |
| 2 | Breezy Hills | Light clouds, rolling terrain |
| 3 | Cloudy Cliffs | Overcast, rocky ledges |
| 4 | Autumn Forest | Orange sunset, brown earth |
| 5 | Rainy Valley | Stormy grey skies, puddles |
| 6 | Spooky Caves | Dark purple night, wolves lurk |
| 7 | Frozen Tundra | Icy blue, slippery ground |
| 8 | Sky Ruins | Twilight gradient, crumbling stone |
| 9 | Volcano Peak | Fiery orange, lava vents |
| 10 | Rainbow Castle | Purple galaxy, the final challenge! |

## Features

- 🎨 Beautiful layered parallax backgrounds with hills, stars, sun/moon
- 🌤 Animated clouds, sun rays, twinkling stars (night levels)
- 🐇 Fully animated rabbit (ears, legs, tail, hop effect)
- 🐺 Animated wolf enemies that patrol platforms
- ✨ Glowing animated portal with colour-cycle effect
- 🥕 Bobbing carrot collectibles with particle burst on pickup
- 💥 Particle effects on jump and death
- 🎮 Double-jump mechanic
