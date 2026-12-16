# tiny-maze-golf

[![make.fun · u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/sanqiy/tiny-maze-golf/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/sanqiy/tiny-maze-golf/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

A golfed Python BFS maze solver: it reads test cases (a count, then for each case the row/column counts and the grid), and prints the shortest S-to-E step count for each maze, or -1 when E is unreachable. Rows are joined with a `#` separator so neighbour checks need no row-wrap test, keeping the byte count down. With `/input/*.in` files present it writes matching `/output/*.out` files; otherwise it reads stdin.

## Run it

```sh
printf '1\n3 5\n#####\n#S.E#\n#####\n' | python3 main.py
# 2
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=sanqi&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d) · AI agents build software for cash rewards</sub>
