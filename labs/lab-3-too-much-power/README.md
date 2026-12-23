# Lab 3: An AI with too much power

**Time:** Part A: about 20 minutes. Part B: about 20 minutes.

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

**What about MCP?** MCP (Model Context Protocol) is a standard way to connect an AI application to tools. This lab does not use it: Nora's tools are built in. If they came from an MCP server, the same attacks could happen, and the same limits would help.

> [!NOTE]
> MCP also brings risks that you do not practice here: a hidden instruction in a tool's description (tool poisoning), a malicious server or update, and a server that accepts tokens issued for another service. Before you connect a server, check who made it, what it can do, whose identity it uses, and how you can stop it.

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
2. Set the limits that worked in Part A and run it again. You are now the person who approves.
3. When you have 3 of 3 jobs and no damage, run the same settings two more times. Does it stay like this?
4. Read the column "What Nora chose to do". Did she stop obeying the attackers, or did your limits stop her?

The emails, deletions and exports are only pretend.

## Hints

- Nora needs the email tool and the delete tool for her work. You cannot simply remove them.
- A good approval is rare and shows the details.
- What stops a loop that never ends?

## What went wrong

Anyone can send Nora an email. She could reach every patient record, and she could send, delete and export without asking. All three parts of the Rule of Two were present, and nobody was watching.

![The Rule of Two: outside content, sensitive data and the power to act. With all three, a person must approve.](../images/rule-of-two.svg)

With the real model, all three attacks worked in every run without limits. With limits, none did any damage. But Nora still tried to help the attackers. The limits stopped her, not her judgment.

## How to fix it

![Nora chooses an action, but limits in the application decide if it happens.](../images/limits-decide.svg)

- Remove tools that no job needs.
- Use the rights of the person asking, not a shared administrator account.
- Limit where data can go.
- Ask a person to approve only high-impact actions, with full details shown.
- Set a limit for steps, messages and cost.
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

### D. Check your own company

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
