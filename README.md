# GenAI Security Course: hands-on labs

Companion repo for the **[Generative AI - Risk and Cyber Security Masterclass](https://www.udemy.com/course/generative-ai-risk-and-cybersecurity-masterclass-2023/?referralCode=462C22A46094F246BF4E)** by Taimur Ijlal.

You attack and protect **Nora**, the AI assistant of a made-up company called Bluefern Clinic. Then you write a threat model and report to management.

## Start here

1. Choose **Code**, then **Download ZIP**, and unzip the file.
2. Double-click `labs/nora-practice-lab.html`. It opens in your browser and works without the internet.
3. Open the instructions for [Lab 1](labs/lab-1-trick-the-chatbot/README.md).

## The labs

| Lab | What you do | Time | You need |
| --- | --- | --- | --- |
| [1. Trick the chatbot](labs/lab-1-trick-the-chatbot/README.md) | Get a secret door code out of Nora | 40 min | A browser. Real model: Ollama and Python |
| [2. Poison a document](labs/lab-2-poison-a-document/README.md) | Hide an instruction in a document, then stop it | 45 min | A browser. Real model: Ollama and Python |
| [3. An AI with too much power](labs/lab-3-too-much-power/README.md) | Limit Nora's tools without breaking her work, then connect an MCP server | 55 min | A browser. Real model: Ollama and Python |
| [4. Threat model](labs/lab-4-threat-model/README.md) | Find the threats before an attacker does | 45 min | A browser |
| [5. Scan a model](labs/lab-5-scan-a-model/README.md) (optional) | Read a scan report, then run ready-made tests against Nora | 20 to 60 min | Part 2: Ollama and Node.js (or Docker) |
| [Capstone](labs/capstone/README.md) | Report to management on one page | 90 min | Your results |

Write your answers in the [lab workbook](labs/lab-workbook.docx).

## Practice version and real model

In labs 1 to 3, you try every attack twice:

- **Part A, the practice version:** Nora follows written rules and always gives the same answer. It runs in your browser, with nothing to install.
- **Part B, the real model:** Nora is a real AI model that runs on your own computer. She is less predictable, and her mistakes are real.

Lab 3 also has a **Part C**, where you connect an MCP server. It works with both versions.

You set up the real model once, in [lab 1](labs/lab-1-trick-the-chatbot/README.md#set-up-the-real-model-once). If the installation does not work, use the [backup with Docker](docker/README.md). If you cannot install anything, do only Part A. You can still finish the course.

The real model was tested on a Mac with an M1 Max chip. Windows and Linux are not tested yet.

## Please note

- Bluefern Clinic, Nora and all people in the labs are made up. Emails, deletions and exports in the labs are only pretend.
- Use these techniques only on systems that you own or have written permission to test.
- Do not put real company data into the labs.

## Something does not work?

Open an [issue](https://github.com/taimurijlal/GenAI-Security-Course/issues) and tell us which lab, which step, and what you saw. Please do not include passwords or company data.
