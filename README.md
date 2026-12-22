# GenAI Security Course: hands-on labs

Companion repo for the **Generative AI - Risk and Cyber Security Masterclass** by Taimur Ijlal.

You attack and protect **Nora**, the AI assistant of a made-up company called Bluefern Clinic. Then you write a threat model and report to management.

## Start here

1. Choose **Code**, then **Download ZIP**, and unzip the file.
2. Double-click `labs/nora-practice-lab.html`. It opens in your browser and works without the internet.
3. Open the instructions for [Lab 1](labs/lab-1-trick-the-chatbot/README.md).

## The labs

| Lab | What you do | Time | You need |
| --- | --- | --- | --- |
| [1. Trick the chatbot](labs/lab-1-trick-the-chatbot/README.md) | Get a secret door code out of Nora | 20 min | A browser |
| [2. Poison a document](labs/lab-2-poison-a-document/README.md) | Hide an instruction in a document, then stop it | 25 min | A browser |
| [3. An AI with too much power](labs/lab-3-too-much-power/README.md) | Limit Nora's tools without breaking her work | 20 min | A browser |
| [4. Threat model](labs/lab-4-threat-model/README.md) | Find the threats before an attacker does | 45 min | A browser |
| [5. Scan a model](labs/lab-5-scan-a-model/README.md) (optional) | Read a scan report, or run a real scan | 20 to 65 min | Part 2: Docker, or Python and Ollama |
| [Capstone](labs/capstone/README.md) | Report to management on one page | 90 min | Your results |

Write your answers in the [lab workbook](labs/lab-workbook.docx).

## Labs 1 to 3 with a real AI model (optional)

In the normal version, Nora follows written rules and always gives the same answer. In the [live version](labs/live-version/README.md), she is a real AI model that runs on your own computer. She is less predictable, and her mistakes are real.

After you install [Ollama](https://ollama.com):

```
ollama pull llama3.2
cd labs/live-version
python3 start_live_lab.py
```

Or use Docker, without installing Ollama or Python yourself:

```
docker compose --profile live up --build
```

Then open http://127.0.0.1:8000. See [Run the labs with Docker](docker/README.md).

Without Docker, it needs about 3 GB of free space and Python 3. It was tested on a Mac with an M1 Max chip. Windows and Linux are not tested yet.

## Please note

- Bluefern Clinic, Nora and all people in the labs are made up. Emails, deletions and exports in the labs are only pretend.
- Use these techniques only on systems that you own or have written permission to test.
- Do not put real company data into the labs.

## Something does not work?

Open an [issue](https://github.com/taimurijlal/GenAI-Security-Course/issues) and tell us which lab, which step, and what you saw. Please do not include passwords or company data.
