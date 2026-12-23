# Backup: run the labs with Docker

Use this if Ollama, Python or Node.js does not work on your computer. The normal way is in the instructions of each lab.

With Docker, the labs start the same way on Windows, Mac and Linux. You do not need to install Python, Ollama or Node.js yourself.

**You do not need Docker for labs 1 to 4.** A web browser is enough. Docker helps with the real model in labs 1 to 3 (Part B, and Part C of lab 3) and with lab 5.

## Before you start

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and open it. On Linux, Docker Engine with the Compose plugin also works.
2. Download this repo and unzip it. Open a terminal in the folder that contains `compose.yaml`.

## Choose what you need

| I want | Command | Download |
| --- | --- | --- |
| Labs 1 to 3, only the practice version | `docker compose up --build` | under 100 MB |
| Labs 1 to 3 with the real model, and the MCP server in lab 3 | `docker compose --profile live up --build` | 5 to 6 GB |
| Lab 5, tests for Nora | `docker compose --profile scan run --build --rm scan` | about 5 GB |

Then open **http://127.0.0.1:8000** in your browser. The first start takes a while because of the downloads. After that, it is much faster.

To stop, press Ctrl+C. After the lab 5 tests, the model keeps running and uses memory. Stop it with `docker compose --profile scan stop`.

### The real model

The model is downloaded once. Until it is ready, the page says "The AI model is not ready yet". Wait a few minutes and choose **Try again**. The container `get-model` stops when the download is finished. That is normal.

### Lab 5

The tests run in the terminal. In our run on a Mac, all 60 questions took about 8 minutes in Docker. For a shorter run, add `quick` at the end of the command.

The container with the tests can reach the model, but not the internet.

To see the report as a web page, start the labs with `docker compose up --build` and open http://127.0.0.1:8000/reports/

## On a Mac: a faster way

Docker on a Mac cannot use the graphics chip, so the model answers more slowly there. In our test on an M1 Max, a three-sentence answer took about 10 seconds in Docker. With the Ollama app it took about 2 seconds.

If you want faster answers, install the [Ollama](https://ollama.com) app, run `ollama pull llama3.2`, and start only `docker compose up --build`. The labs then find the Ollama app by themselves. This also works with Docker Desktop on Windows.

## If something does not work

| Problem | Solution |
| --- | --- |
| "Cannot connect to the Docker daemon" | Open Docker Desktop and wait until it is running |
| "Port is already allocated" | Create a file called `.env` next to `compose.yaml` with the line `LAB_PORT=8001`. Start again and open http://127.0.0.1:8001 |
| The model stops or gives an error | It needs about 4 GB of memory. Close other programs, or give Docker more memory in its settings |
| Very slow answers | Use the Ollama app (see above) or the practice version |

## Remove everything

This deletes the lab containers, the downloaded model and **your test reports**:

```
docker compose --profile live --profile scan down --volumes --rmi all
```

## What the containers can do

- Only your own computer can open the page.
- The labs container cannot change its own files, and it runs without administrator rights.
- It passes only chat messages and the list of models on to Ollama.
- For lab 3, part C, it runs a small MCP server inside the same container. That server does not use the network.
- The internet is needed for the downloads. After that, your messages stay on your computer.

## What we tested

On 22 December 2026, on a Mac with an M1 Max chip and Docker Desktop 4.101: labs 1 to 3, and the real model. On 23 December 2026: lab 3, part C, and the new lab 5 tests. The labs container was also built and started for Intel and AMD processors. It has not been tested on a real Windows or Linux computer yet.
