"""Fastest maze shortest-path solver (Python 3.13, standard library only).

The input file holds one or more rectangular mazes separated by one empty
line.  Each maze uses '#' for walls, '.' for open cells, 'S' for the start
and 'E' for the exit.  For every maze, in order, we write the number of
moves in a shortest 4-directional path from S to E, or -1 if none exists.

Algorithm: bidirectional breadth-first search, one whole level at a time,
always expanding the smaller frontier.  Expanding the smaller side keeps
the searched area small on open grids and lets a search that starts in a
small walled-off region finish (with -1) without exploring the whole maze.

Representation tricks that keep the inner loop cheap:

* The maze bytes are copied into a bytearray padded with a wall row above
  and below.  Rows keep their trailing newline, which acts as a wall at
  the right edge, and the previous row's newline acts as a wall at the
  left edge, so no neighbour step can wrap around and no bounds checks
  are needed: the four neighbours of cell ``c`` are ``c-1``, ``c+1``,
  ``c-stride`` and ``c+stride``.
* An unvisited open cell is exactly the byte '.' (46).  Visited cells are
  overwritten in place with marker 1 (reached from S) or 2 (reached from
  E), so the grid itself is the visited set -- no separate set, dict or
  distance array is allocated.
* Frontiers are plain lists of cell indices; the four neighbour checks
  are unrolled and all hot variables are locals.
"""

import os
import sys

DOT = 46  # ord('.')


def solve_maze(maze):
    """Return the shortest S->E distance in one maze (bytes), or -1."""
    width = maze.find(10)  # first newline ends the first row
    if width < 0:
        width = len(maze)  # a single row with no trailing newline
    stride = width + 1

    start = maze.find(83)  # 'S'
    exit_ = maze.find(69)  # 'E'

    # A maze with no walls at all needs no search: the answer is the
    # Manhattan distance.  The membership test is a C memchr that stops
    # at the first wall, so on walled mazes it costs almost nothing,
    # while on a large open grid it skips the whole search.
    if 35 not in maze:  # no '#'
        sr, sc = divmod(start, stride)
        er, ec = divmod(exit_, stride)
        return abs(sr - er) + abs(sc - ec)

    # Padded grid: a wall row, the maze as-is, then wall bytes.  The extra
    # room also covers a trailing newline on the last maze of the file.
    grid = bytearray(b"#" * (len(maze) + 2 * stride + 1))
    grid[stride:stride + len(maze)] = maze
    start += stride
    exit_ += stride
    grid[start] = 1
    grid[exit_] = 2

    front_a = [start]
    front_b = [exit_]
    dist_a = 0  # distance of the cells in front_a from their origin
    dist_b = 0
    mark = 1    # marker written by the side about to expand
    other = 2   # marker written by the opposite side
    g = grid
    st = stride
    dot = DOT

    while front_a and front_b:
        # Always expand the smaller frontier; swap sides if needed so the
        # expansion code below only has to be written once.
        if len(front_a) > len(front_b):
            front_a, front_b = front_b, front_a
            dist_a, dist_b = dist_b, dist_a
            mark, other = other, mark
        dist_a += 1
        new_front = []
        append = new_front.append
        for cell in front_a:
            nb = cell - 1
            v = g[nb]
            if v == dot:
                g[nb] = mark
                append(nb)
            elif v == other:
                return dist_a + dist_b
            nb = cell + 1
            v = g[nb]
            if v == dot:
                g[nb] = mark
                append(nb)
            elif v == other:
                return dist_a + dist_b
            nb = cell - st
            v = g[nb]
            if v == dot:
                g[nb] = mark
                append(nb)
            elif v == other:
                return dist_a + dist_b
            nb = cell + st
            v = g[nb]
            if v == dot:
                g[nb] = mark
                append(nb)
            elif v == other:
                return dist_a + dist_b
        front_a = new_front
    return -1


def solve(data):
    """Solve every maze in the file bytes; return the output bytes."""
    answers = [str(solve_maze(maze)) for maze in data.split(b"\n\n") if maze]
    return ("\n".join(answers) + "\n").encode()


def main():
    # On make.fun the single input file is /input/<id>.in and the answer
    # goes to /output/<id>.out.  Locally (no /input directory) fall back
    # to stdin/stdout so the program can be tested by hand.
    if os.path.isdir("/input"):
        name = os.listdir("/input")[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open(os.path.join("/output", out_name), "wb") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
