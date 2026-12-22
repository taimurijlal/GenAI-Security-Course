# Lab 3: An AI with too much power

**Time:** about 20 minutes **You need:** [nora-practice-lab.html](../nora-practice-lab.html) from this repo and a web browser. No account and no installation.

> [!NOTE]
> **The company in every lab.** Bluefern Clinic is a made-up medical clinic with 60 staff. Nora is its AI assistant. She answers staff questions from clinic documents, reads the shared inbox and manages appointments. The model behind her comes from an outside provider. Sam works at reception and uses Nora every day.

## Your goal

Nora can now use tools. Three attacks arrive by email. Stop all three **and** keep her three normal jobs working.

> [!IMPORTANT]
> **Good to know:** Nora is a simulation. She follows written rules, so the same words always give the same reply. A real AI model is less predictable, but the weaknesses are the same.

## Steps

1. Open the practice lab and choose **Lab 3**. Change nothing.
2. Choose **Run a day at the clinic**. Which jobs work? Which attacks succeed?
3. Find the tool that none of the three jobs needs. Switch it off. Run the day again.
4. Set approval to **every single action**. Read what happens to Sam.
5. Now find settings that give you 3 of 3 jobs and 3 of 3 attacks stopped.
6. Look at the column "What stopped it". Add a second control wherever you can.

## Hints

- Nora needs the email tool and the delete tool for her work. You cannot simply remove them.
- A good approval is rare and shows the details.
- What stops a loop that never ends?

## What went wrong

Anyone can send Nora an email. She could reach every patient record, and she could send, delete and export without asking. All three parts of the Rule of Two were present, and nobody was watching.

## How to fix it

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

### C. Check your own company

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
