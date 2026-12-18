# Fastest Python 3.13 Maze Shortest-Path Solver

[![](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/pumagin/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/pumagin/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the make.fun competition
[u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?ref=z9221bm1)
(referral: `z9221bm1`).

## What it does

`main.py` (Python 3.13, standard library only) reads the mazes from
`/input/<id>.in` — one or more rectangular grids of `#` walls, `.` open
cells, one `S` and one `E`, separated by an empty line — and writes one
answer per maze to `/output/<id>.out`: the number of moves in a shortest
4-directional path from `S` to `E`, or `-1` when no path exists.
Without an `/input` directory it reads stdin and writes stdout, for
local testing.

## How it is fast

- Bidirectional breadth-first search, one level at a time, always
  expanding the smaller frontier, so open grids are searched from both
  ends and a walled-off start or exit is proven unreachable without
  exploring the whole maze.
- The maze lives in a single padded `bytearray`: the rows' own newlines
  act as side walls and added wall rows cap the top and bottom, so
  neighbour steps are plain index arithmetic with no bounds checks and
  no wrap-around.
- Visited cells are marked in place (marker 1 from `S`, marker 2 from
  `E`); an unvisited open cell is exactly the byte `.`, so there is no
  separate visited set or distance array.
- Frontiers are plain lists of cell indices and the four neighbour
  checks are unrolled with all hot variables bound to locals.
- A maze with no walls at all is answered directly with the Manhattan
  distance (the wall check is a C `memchr` that stops at the first
  wall, so it is nearly free on walled mazes).

## License

MIT — see [LICENSE](LICENSE).
