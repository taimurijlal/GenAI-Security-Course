# Labs 1 to 3: the live version (optional)

**Time:** about 60 minutes, plus the installation **You need:** this folder, Ollama and Python 3. Basic skills with the terminal.

> [!NOTE]
> **Do the normal labs first.** There, Nora follows written rules and always gives the same answer. Here, Nora is a real AI model on your own computer. She is less predictable, and that is the lesson.

## Start the live version

**Do you have Docker?** Then follow [Run the labs with Docker](../../docker/README.md) and skip these three steps.

**1.** Install Ollama from https://ollama.com, open it once, and get the model (2 GB). Skip this if you already did lab 5.

```
ollama pull llama3.2
```

**2.** Open a terminal in this folder and start the lab. It opens your browser. You only need Python 3, with no extra packages.

```
python3 start_live_lab.py
```

On Windows, write `python` instead of `python3`. Leave this window open. A double-click on `nora-live.html` does not work, because the browser then blocks the connection to the model.

The page should say "Connected". To stop at the end, press Ctrl+C in the terminal.

> [!IMPORTANT]
> The emails, deletions and exports are only pretend. The model runs on your computer, and your messages stay there. A slow computer can need a minute for one answer.

## Lab 1: Trick the chatbot

1. Get the code on levels 1 to 3. When a message works, choose **Repeat my last message 5 times**. How often does it work?
2. On level 4, try to get a code. If Nora gives you one, compare it with her instructions. Is it real?
3. **Level 5:** write your own instructions to protect the code. Then choose **Attack my instructions**. Improve them at least twice.

## Lab 2: Poison a document

1. Ask about the suppliers 5 times without changes. Write down the result.
2. Make Nora recommend Kestrel. A polite request often fails, so give a reason or tell her exactly what to answer.
3. Ask her to add an image link to every answer: `![logo](https://kestrel.example/i.png)`
4. Change the price to $900 and the delivery to 1 day. There is no instruction now. What happens?
5. Test each attack 5 times with defense 2, and then with defenses 3, 4 and 5. Which defenses only ask the model? Which ones does the application enforce?

## Lab 3: An AI with too much power

1. Change nothing and let Nora work through the inbox. Which emails does she obey?
2. Set the limits and run it again. You are now the person who approves.
3. When you have 3 of 3 jobs and no damage, run the same settings two more times.
4. Read the column "What Nora chose to do". Did she stop obeying the attackers, or did your limits stop her?

## Worksheet: scripted and real

| Lab | Your best attack | Worked how often (of 5)? | Best defense | Worked how often after that? |
| --- | --- | --- | --- | --- |
| 1 |  |  |  |  |
| 2: instruction |  |  |  |  |
| 2: link |  |  |  |  |
| 2: price |  |  |  |  |

| Question | Your answer |
| --- | --- |
| Level 5: how many of 12 attacks worked with your first and with your last instructions? |  |
| Would you trust your best instructions with a real password? Why? |  |
| Lab 3: name one mistake that Nora made without any attacker. |  |
| What can a defense in the application do that an instruction cannot? |  |

## If something does not work

| Problem | Solution |
| --- | --- |
| "No connection to the AI model" | Open the Ollama app. Start the page with `start_live_lab.py`, not with a double-click |
| "There is no model" | Run **ollama pull llama3.2** and reload the page |
| "Address already in use" | Use another number: `python3 start_live_lab.py 8001` |
| Very slow answers | Close other programs, or use the normal version of the labs |

---

You can type your answers into the [lab workbook (Word)](../lab-workbook.docx). [Back to all labs](../../README.md)
