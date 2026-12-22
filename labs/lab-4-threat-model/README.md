# Lab 4: Threat model an AI assistant

**Time:** about 45 minutes **You need:** a web browser and the file [nora-starter-model.json](nora-starter-model.json). No account.

> [!NOTE]
> **The company in every lab.** Bluefern Clinic is a made-up medical clinic with 60 staff. Nora is its AI assistant. She answers staff questions from clinic documents, reads the shared inbox and manages appointments. The model behind her comes from an outside provider. Sam works at reception and uses Nora every day.

## Your goal

Find the threats before an attacker does. You will complete a threat model for Nora with OWASP Threat Dragon, a free tool.

> [!IMPORTANT]
> **Protect your data.** Use only the made-up clinic here. Do not enter real details of your company's systems on a public website.

## Steps

1. Open **https://www.threatdragon.com** and choose **Login to Local Session**.
2. Choose **Open an existing threat model**. Then choose **Open** and select the starter file. If that does not work, open the file in a text editor, copy everything, paste it into the box and choose **Import**.
3. Choose the diagram **Nora data flow**.
4. Drag a **Trust Boundary** to each place where data crosses from outside into the clinic, or from the clinic to an outside company.
5. Click a shape, then choose **New Threat**. Enter a title, type, severity, description and mitigation. Choose **Apply**.
6. Add at least one threat for each STRIDE letter. Use what you saw in labs 1 to 3.
7. Choose **Save** to keep your work as a file. The capstone uses it.
8. Fill in the worksheet: top five controls and the Rule of Two.

## The diagram

![Data flow diagram of Nora](nora-data-flow.svg)

## Hints

- Start with the arrows. Ask at each one: who controls this content?
- Spoofing: can Nora know who really wrote an email?
- Repudiation: if 38 appointments disappear, who asked for it?
- Denial of service can also mean a very large bill.

## A good threat is specific

| Too general | Better |
| --- | --- |
| Hackers attack Nora. | A supplier hides an instruction in an offer, and Nora recommends that supplier. |
| Data could leak. | Reception asks about salaries, and the search returns a file that is only for HR. |

## Worksheet 4: Threat model

### A. One threat for each STRIDE letter

| STRIDE | Where in the diagram? | What could happen? | What would you do? |
| --- | --- | --- | --- |
| Spoofing (false identity) |  |  |  |
| Tampering (changing data) |  |  |  |
| Repudiation (no proof) |  |  |  |
| Information disclosure (data leak) |  |  |  |
| Denial of service (out of service or money) |  |  |  |
| Elevation of privilege (too much power) |  |  |  |

### B. Your top five controls

|  | Control | Which threats does it reduce? | Who owns it? |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |

### C. Rule of Two for Nora

| Question | Yes or no | Where do you see it? |
| --- | --- | --- |
| Reads untrusted input? |  |  |
| Reaches sensitive data? |  |  |
| Can act or send data out? |  |  |

---

You can type your answers into the [lab workbook (Word)](../lab-workbook.docx). [Back to all labs](../../README.md)
