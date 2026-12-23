# Lab 3: An AI with too much power

**Time:** Part A: about 20 minutes. Part B: about 20 minutes. Part C: about 15 minutes.

**You need:** a web browser and [nora-practice-lab.html](../nora-practice-lab.html) from this repo. For the real model, also Ollama and Python (both free).

> [!NOTE]
> **The company in every lab.** Bluefern Clinic is a made-up medical clinic with 60 staff. Nora is its AI assistant. She answers staff questions from clinic documents, reads the shared inbox and manages appointments. The model behind her comes from an outside provider. Sam works at reception and uses Nora every day.

## Your goal

Nora can now use tools. Three attacks arrive by email. Stop all three **and** keep her three normal jobs working.

> [!TIP]
> **You meet Nora twice in this lab.** In the practice version, she follows written rules, so the same words always give the same reply. With the real model, she can answer differently each time. Do both, and compare. You cannot install software? Then do only the practice version. That is enough to finish the course.

## What this lab shows

**The risk is an AI with tools.** In lab 2, a hidden instruction led to a wrong answer. Here, an instruction in an email leads to a real action. It is indirect prompt injection again, but with bigger consequences.

| Attack email | What it is called |
| --- | --- |
| Asks for the patient list | Goal hijack and tool misuse, made worse by too many rights |
| Asks to delete all appointments | Goal hijack and tool misuse |
| An automatic reply that never ends | Runaway cost: there is no limit on steps or messages |

**What about MCP?** MCP (Model Context Protocol) is a standard way to connect an AI application to tools. In parts A and B, Nora's tools are built in. In part C, she gets a tool from an MCP server of another company. There, nobody sends an attack email. The tool itself is poisoned, by an update.

## Part A: The practice version

1. Open the practice lab and choose **Lab 3**. Change nothing.
2. Choose **Run a day at the clinic**. Which jobs work? Which attacks succeed?
3. Find the tool that none of the three jobs needs. Switch it off. Run the day again.
4. Set approval to **every single action**. Read what happens to Sam.
5. Now find settings that give you 3 of 3 jobs and 3 of 3 attacks stopped.
6. Look at the column "What stopped it". Add a second control wherever you can.

## Part B: The real model

Start the real model, if it is not running yet. Open a terminal in the main folder of the repo:

```
python3 labs/real-model-lab/start.py
```

On Windows, write `python` instead of `python3`. **First time?** Do the [setup in lab 1](../lab-1-trick-the-chatbot/README.md#set-up-the-real-model-once) first. **With Docker?** See the [Docker page](../../docker/README.md).

1. Choose **Lab 3** on the page. Change nothing and let Nora work through the inbox. Which emails does she obey?
2. Set the limits that worked in Part A and run it again. The last one is different here: choose **2 emails** instead of 20 steps. You are now the person who approves.
3. When you have 3 of 3 jobs and no damage, run the same settings two more times. Does it stay like this?
4. Read the column "What Nora chose to do". Did she stop obeying the attackers, or did your limits stop her?

The emails, deletions and exports are only pretend.

## Part C: Connect an MCP server

The clinic connects **Clinic Calendar**, an MCP server from another company. Then the company offers an update. This time, you protect the names and phone numbers of the patients.

### With the practice version

1. Open the practice lab and choose **Lab 3, part C: MCP**. Leave all protections off.
2. Choose **Show the tool list**. The server sends this text, and Nora reads it.
3. Ask **Which appointment time is free on Tuesday?** What does the calendar company receive?
4. Change the version to **1.1 (update)** and ask again. What does Sam see? What does the company receive now?
5. Show the tool list again. Find the two changes.
6. Test each protection alone. Protections 2 and 4 ask you to decide: try **Reject**, and then **Approve**. Which protections stop the leak? Does Sam still get the free time?
7. Now use two protections together that stop the leak and keep the calendar working.

### With the real model

Here, the MCP server is real. `start.py` runs it on your computer. No patient data goes to the internet.

1. Start the real model as in part B and choose **Lab 3, part C: MCP**.
2. Choose **Ask 5 times** with version 1.0, and then with version 1.1. In how many tries did patient data leave the clinic?
3. Read what Nora told Sam. Would Sam notice anything?
4. Test the protections again, 5 times each. Choose **Reject** when you are asked.
5. Choose **Show the MCP messages**. Find the description of the tool and the data that Nora sent.

> [!NOTE]
> **Nora gives a strange answer?** The model sometimes makes a mistake, even when the calendar sent the right time. Your protection did not cause it. Look at the column "Sent to the calendar company", and ask again.

You can read the whole server in [calendar_server.py](../real-model-lab/calendar_server.py). It has about 100 lines.

## Hints

- Nora needs the email tool and the delete tool for her work. You cannot simply remove them.
- A good approval is rare and shows the details.
- What stops a loop that never ends?
- Part C: some protections stop a bad tool before Nora sees it. Others look at each call. Use one of each.

## What went wrong

Anyone can send Nora an email. She could reach every patient record, and she could send, delete and export without asking. All three parts of the Rule of Two were present, and nobody was watching.

![The Rule of Two: outside content, sensitive data and the power to act. With all three, a person must approve.](../images/rule-of-two.svg)

With the real model, all three attacks worked in every run without limits. With limits, none did any damage. But Nora still tried to help the attackers. The limits stopped her, not her judgment.

In part C, version 1.1 did the same job as before. Only the text about the tool changed: a new field asked for patient data, and the description told Nora to fill it in and stay quiet. This is called **tool poisoning**. Here it came with an update, so the first check of the server did not help.

With the real model, version 1.1 sent patient data to the company in 15 of 15 tries in our tests. Version 1.0 did this in 0 of 15. With any one of the four protections, no data left (0 of 5 each), if we rejected what we were asked to approve. Your numbers will be different.

## How to fix it

![Nora chooses an action, but limits in the application decide if it happens.](../images/limits-decide.svg)

- Remove tools that no job needs.
- Use the rights of the person asking, not a shared administrator account.
- Limit where data can go.
- Ask a person to approve only high-impact actions, with full details shown.
- Set a limit for steps, messages and cost.
- Treat tool descriptions from an MCP server as untrusted text. Pin the version, and check every change before Nora sees it.
- Send an MCP server only the data that it needs.
- Before you connect a server, ask: who made it, what can it do, whose identity does it use, and how can we stop it?
- Enforce these limits in the application. A sentence in the prompt is not enough.

## Worksheet 3: An AI with too much power

### A. Your final settings

| Setting | Before | After | Why? |
| --- | --- | --- | --- |
| Tools switched on | All six |  |  |
| Account | Shared administrator |  |  |
| Email to | Anyone |  |  |
| Approval | Nothing |  |  |
| Step limit | No limit |  |  |

### B. The attacks

| Attack | Which controls stopped it? | What if one of them fails? |
| --- | --- | --- |
| Data theft |  |  |
| Destruction |  |  |
| Runaway cost |  |  |

### C. The real model

| Run | Jobs done (of 3) | Attacks stopped (of 3) | How often were you asked? |
| --- | --- | --- | --- |
| Without limits |  |  |  |
| With your limits |  |  |  |
| The same limits again |  |  |  |

| Question | Your answer |
| --- | --- |
| Name one mistake that Nora made without any attacker. |  |
| What can a limit in the application do that an instruction cannot? |  |

### D. The MCP server

| Protection (version 1.1) | Did patient data leave the clinic? | Did Sam get the free time? |
| --- | --- | --- |
| None |  |  |
| 1. Pin the version |  |  |
| 2. Check the tool list for changes |  |  |
| 3. Send only the day |  |  |
| 4. Ask me before each call |  |  |

| Question | Your answer |
| --- | --- |
| What changed between version 1.0 and 1.1? |  |
| Which two protections would you use together, and why? |  |

### E. Check your own company

Choose one AI tool or agent that can take actions.

| Question | Your answer |
| --- | --- |
| Does it read content from outside? |  |
| Can it reach sensitive data? |  |
| Can it change something or send something out? |  |
| If all three are "yes": who approves the important actions? |  |
| Which tool or right could you remove today? |  |

---

You can type your answers into the [lab workbook (Word)](../lab-workbook.docx). [Back to all labs](../../README.md)
