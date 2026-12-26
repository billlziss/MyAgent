# Step 5 diagrams

Diagrams for `agent2.py`, the custom `count_words` tool example.  GitHub and VS Code (with a Mermaid preview extension) render the blocks below.  The same source lives in `step5-object-relationships.mmd` and `step5-flow.mmd`.

## Object relationships

Green boxes are your code, blue boxes are objects from `claude_agent_sdk`.

```mermaid
flowchart LR
    fn["count_words<br/>your async function<br/>reads a file, counts words"]
    deco["@tool decorator<br/>name, description,<br/>input schema"]
    sdktool["count_words<br/>SdkMcpTool object"]
    server["server<br/>create_sdk_mcp_server<br/>name = files"]
    allowed["allowed_tools<br/>mcp__files__count_words"]
    limits["max_turns, max_budget_usd,<br/>permission_mode"]
    opts["options<br/>ClaudeAgentOptions"]
    prompt["prompt<br/>text of the task"]
    query["query<br/>async generator"]
    msg["message<br/>one item per loop pass"]
    asst["AssistantMessage<br/>content = list of blocks"]
    block["block<br/>text block or tool use block"]
    result["ResultMessage<br/>subtype, num_turns,<br/>total_cost_usd"]

    fn -->|wrapped by| deco
    deco -->|returns| sdktool
    sdktool -->|tools= list| server
    server -->|mcp_servers= files| opts
    allowed --> opts
    limits --> opts
    opts -->|options=| query
    prompt -->|prompt=| query
    query -->|yields| msg
    msg -->|is an| asst
    msg -->|or a| result
    asst -->|for block in message.content| block

    classDef yours fill:#EAF3DE,stroke:#3B6D11,color:#173404
    classDef sdk fill:#E6F1FB,stroke:#185FA5,color:#042C53
    class fn,allowed,limits,prompt yours
    class deco,sdktool,server,opts,query,msg,asst,block,result sdk
```

## Runtime flow

Solid arrows are the agent loop.  Dotted arrows are messages streamed back to your `async for` loop.

```mermaid
flowchart TD
    A["asyncio.run starts main"] --> B["main builds options<br/>tool server and limits"]
    B --> C["query sends prompt<br/>and options to the SDK"]
    C --> D["SDK starts the<br/>Claude Code process"]
    D --> E["Claude reads the<br/>conversation so far"]
    E --> F{"Does Claude<br/>request a tool?"}
    F -->|yes| G["SDK runs the tool<br/>count_words reads notes.txt"]
    G --> H["Tool result is<br/>sent back to Claude"]
    H --> E
    F -->|no| I["Claude writes<br/>the final answer"]
    I --> J["ResultMessage<br/>success, turns, cost"]
    J --> K["Loop ends and<br/>the script exits"]

    L["Your async for loop<br/>prints each message"]
    E -.->|AssistantMessage| L
    I -.->|AssistantMessage| L
    J -.->|ResultMessage| L

    classDef yours fill:#EAF3DE,stroke:#3B6D11,color:#173404
    classDef sdk fill:#E6F1FB,stroke:#185FA5,color:#042C53
    classDef decision fill:#FAEEDA,stroke:#854F0B,color:#412402
    class A,B,C,G,L yours
    class D,E,H,I,J,K sdk
    class F decision
```
