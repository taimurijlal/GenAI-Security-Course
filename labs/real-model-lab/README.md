# The real model app

This folder contains the app for Part B of labs 1 to 3, and the MCP server for lab 3, part C. The instructions are in the labs:

- [Set up the real model (once)](../lab-1-trick-the-chatbot/README.md#set-up-the-real-model-once)
- [Lab 1: Trick the chatbot](../lab-1-trick-the-chatbot/README.md#part-b-the-real-model)
- [Lab 2: Poison a document](../lab-2-poison-a-document/README.md#part-b-the-real-model)
- [Lab 3: An AI with too much power](../lab-3-too-much-power/README.md#part-b-the-real-model)
- [Lab 3, part C: Connect an MCP server](../lab-3-too-much-power/README.md#part-c-connect-an-mcp-server)
- [Backup with Docker](../../docker/README.md)

| File | What it does |
| --- | --- |
| `start.py` | Starts the lab. Run this one |
| `nora-live.html` | The page for labs 1 to 3 |
| `calendar_server.py` | Lab 3, part C: the MCP server, in its normal and its poisoned version |
| `mcp_client.py` | Lab 3, part C: sends Nora's requests to the MCP server |
