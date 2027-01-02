# Lab 2 notes: Django

| Drill | What I saw | Why |
|---|---|---|
| A: wrong address | Container Up, curl "connection reset" | App listened on 127.0.0.1, which is the container itself. Use 0.0.0.0 |
| B: wrong port mapping | Container Up, same curl error | -p 8002:9000, but the app listens on 8000 |
| C: port in use | "port is already allocated" | A laptop port can be used once. Change the left side of -p |
| D: missing package | Build OK, then ModuleNotFoundError at start | The build never runs the app |
| E: ENTRYPOINT vs CMD | `ls` fails, `--entrypoint ls` works | Extra words replace CMD and go to ENTRYPOINT |

Remember:
- `-p laptop:container`. EXPOSE is only a label.
- Same curl error, two causes: compare `docker port` with the "Listening at" log line.
- SECRET_KEY is passed in at run time, never written in the code or image.
