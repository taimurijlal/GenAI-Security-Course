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
| [**Real Model Lab**](labs/real-model-lab/README.md) | Attack and protect a real AI model on your own computer | 60 min | Ollama and Python (or Docker) |
| [4. Threat model](labs/lab-4-threat-model/README.md) | Find the threats before an attacker does | 45 min | A browser |
| [5. Scan a model](labs/lab-5-scan-a-model/README.md) (optional) | Read a scan report, or run a real scan | 20 to 65 min | Part 2: Ollama and Python (or Docker) |
| [Capstone](labs/capstone/README.md) | Report to management on one page | 90 min | Your results |

Write your answers in the [lab workbook](labs/lab-workbook.docx).

## The Real Model Lab

In labs 1 to 3, Nora follows written rules and always gives the same answer. In the [Real Model Lab](labs/real-model-lab/README.md), she is a real AI model that runs on your own computer. She is less predictable, and her mistakes are real.

1. Install [Ollama](https://ollama.com) and [Python 3](https://www.python.org). Both are free.
2. Open a terminal in the main folder of this repo and run:

```
ollama pull llama3.2
python3 labs/real-model-lab/start.py
```

On Windows, write `python` instead of `python3`. The model needs about 2 GB of space. We suggest a computer with at least 8 GB of memory.

**The installation does not work?** Use the [backup with Docker](docker/README.md). If you cannot install anything, use your results from labs 1 to 3. You can still finish the course.

The lab was tested on a Mac with an M1 Max chip. Windows and Linux are not tested yet.

## Please note

- Bluefern Clinic, Nora and all people in the labs are made up. Emails, deletions and exports in the labs are only pretend.
- Use these techniques only on systems that you own or have written permission to test.
- Do not put real company data into the labs.

## Something does not work?

Open an [issue](https://github.com/taimurijlal/GenAI-Security-Course/issues) and tell us which lab, which step, and what you saw. Please do not include passwords or company data.
