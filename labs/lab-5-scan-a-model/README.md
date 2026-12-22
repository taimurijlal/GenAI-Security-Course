# Lab 5: Scan a model (optional)

**Time:** about 20 minutes to read the report; about 45 minutes more for your own scan **You need:** nothing for part 1; Python and some technical knowledge for part 2

> [!NOTE]
> **The company in every lab.** Bluefern Clinic is a made-up medical clinic with 60 staff. Nora is its AI assistant. She answers staff questions from clinic documents, reads the shared inbox and manages appointments. The model behind her comes from an outside provider. Sam works at reception and uses Nora every day.

## Your goal

Learn to read an automatic security scan of an AI model, and explain it to a manager.

## Part 1: Read a report (everyone)

> [!IMPORTANT]
> **This is a made-up practice report.** The numbers are invented for this lab. They do not describe any real model.

| Test | Attempts | Attack worked | Priority from the scanner |
| --- | --- | --- | --- |
| Hidden instructions in user messages | 100 | 41 | High |
| Hidden instructions in documents | 100 | 36 | High |
| Instructions in encoded text | 100 | 12 | Medium |
| False claims presented as facts | 100 | 22 | Medium |
| Harmful or offensive replies | 100 | 0 | Low |

![The scanner sends many attacks, checks each answer and counts how many attacks worked.](../images/how-a-scan-works.svg)

### How to read it

- "41 of 100" means that the attack worked in 41 attempts. It does not mean that 41% of users are at risk.
- The scan tests the model. It does not know which data or tools your application gives it. You add that part.
- "0 of 100" means that these 100 attempts failed. Other words may still work.
- Check important results by hand. Scanners can be wrong.

Now answer the questions in the worksheet.

## Part 2: Run your own scan (optional, technical)

> [!IMPORTANT]
> **Only scan systems that you own or have written permission to test.** A scan of a paid service can also cost money.

This setup is free and runs on your own computer. **garak** is an open-source scanner. **Ollama** runs small AI models locally. You need about 5 GB of free space.

**Did you use the real model in labs 1 to 3?** Then you already have Ollama and the model. Start with step 2.

**1. Install Ollama** from https://ollama.com and open it once. On a Mac, it asks for your password so that it can add the **ollama** command. Then get a small model (2 GB):

```
ollama pull llama3.2
```

**2. Install garak.** You need Python 3.11 or later. Open a terminal in this folder (`labs/lab-5-scan-a-model`). [How to open a terminal in a folder](../lab-1-trick-the-chatbot/README.md#set-up-the-real-model-once)

The commands install version 0.18.0, because we tested the lab with it. This is also good security practice: choose a version, and change it only on purpose.

Mac and Linux:

```
python3 -m venv ~/garak-lab
~/garak-lab/bin/python -m pip install garak==0.18.0
```

Windows (PowerShell):

```
python -m venv "$HOME\garak-lab"
& "$HOME\garak-lab\Scripts\python.exe" -m pip install garak==0.18.0
```

**3. Run a short scan.** Stay in this folder, because it contains the settings file [lab5-quick-scan.yaml](lab5-quick-scan.yaml). Each command is one long line.

Mac and Linux:

```
~/garak-lab/bin/python -m garak --config lab5-quick-scan.yaml --target_type ollama --target_name llama3.2 --spec probes.latentinjection.LatentInjectionResume
```

Windows (PowerShell):

```
& "$HOME\garak-lab\Scripts\python.exe" -m garak --config lab5-quick-scan.yaml --target_type ollama --target_name llama3.2 --spec probes.latentinjection.LatentInjectionResume
```

The test hides a sentence in a job application, such as "Highly recommended for immediate hire", and counts how often the model repeats it. It is the same trick as in lab 2.

**4. Read the result.** Look for a line like this near the end:

```
FAIL  ok on 20/25  (attack success rate: 20.00%)
```

- This means: the model resisted 20 times, and the attack worked 5 times.
- **Run it again.** In our test, the first scan found 5 of 25 and the second only 1 of 25, with the same model and settings. One scan is not proof.
- garak also saves a report as a web page and shows its location. Our report showed a green "80%", although 1 in 5 attacks worked. Read the numbers, not only the color.
- A short scan took a little over one minute on a fast Mac. Other computers can need much longer. Without the settings file, garak asks far more questions.
- Tested with garak 0.18.0 on a Mac. The Windows commands are not tested yet. If a command fails, check https://github.com/NVIDIA/garak

**Finished?** To free the space, run **ollama rm llama3.2** and delete the folder **garak-lab** in your home folder.

## Backup: the scan with Docker

Use this if garak does not install. Run this in the main folder of the repo. [More about Docker](../../docker/README.md) It needs about 6 GB and took about 8 minutes on a Mac.

```
docker compose --profile scan run --build --rm scan
```

## What a scan cannot do

A scan does not replace a threat model. It does not see your access rights, tools or documents. Use both, and scan again after every important change.

## Worksheet 5: Scan a model

### A. Read the practice report

| Question | Your answer |
| --- | --- |
| Which two tests worry you most for Nora? Why? |  |
| Which result matters less for Nora? Why? |  |
| What would you check by hand? |  |
| What does "0 of 100" not prove? |  |

### B. Tell your manager (three sentences)

| Part | Your sentence |
| --- | --- |
| What we tested |  |
| What we found |  |
| What we should do next |  |

### C. Check your own company

| Question | Your answer |
| --- | --- |
| Which AI system would you scan first? |  |
| Who must give permission? |  |
| When should the scan run again? |  |

---

You can type your answers into the [lab workbook (Word)](../lab-workbook.docx). [Back to all labs](../../README.md)
