# Lab 1 notes

| Drill | What I saw | Why |
|---|---|---|
| A: container disappears | `docker ps` empty, `docker ps -a` shows it exited | A container lives only as long as its main process |
| B: wrong file | Python error, exit 2 | Python started but could not open the file |
| B: wrong command | "executable file not found", exit 127 | The command does not exist, so nothing started |
| C: slow stop | 10.2 s, exit 137 | The app is PID 1 and ignores SIGTERM, so Docker kills it after 10 s |
| C: with --init | 0.14 s, exit 143 | A small init process is PID 1, so the app stops on SIGTERM |
| D: COPY before install | 36.8 s, then failed | The changed code layer forced Python to be downloaded again, and the network failed |
| D: COPY last | 2.0 s | The install layer was cached |

Also seen:
- The kernel is the same in the container and on the laptop.
- Image size: 336 MB (video version) vs 174 MB (improved).
