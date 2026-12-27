import asyncio
from pathlib import Path
from typing import Any

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    create_sdk_mcp_server,
    query,
    tool,
)


@tool("count_words", "Count the words in a text file", {"path": str})
async def count_words(args: dict[str, Any]) -> dict[str, Any]:
    path = Path(args["path"])
    if not path.is_file():
        return {"content": [{"type": "text", 
                             "text": f"No such file: {path}"}]}
    text = path.read_text(encoding="utf-8")
    ret = {"content": [
        {
            "type": "text", 
            "text": f"{len(text.split())} words"
        }
    ]}
    return ret


server = create_sdk_mcp_server(name="files", version="1.0.0", tools=[count_words])

async def main():
    options = ClaudeAgentOptions(
        mcp_servers={"files": server},
        allowed_tools=["mcp__files__count_words"],
            max_turns=15,           # stop after this many agent turns
            max_budget_usd=0.50,    # stop when the cost estimate reaches this
            permission_mode="acceptEdits",
    )
    async for message in query(
        prompt="Use the count_words tool on notes.txt and tell me the result.",
        options=options,
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if hasattr(block, "text"):
                    print(block.text)
                elif hasattr(block, "name"):
                    print(f"Tool: {block.name}")
        elif isinstance(message, ResultMessage):
            print(f"Done: {message.subtype}")


asyncio.run(main())
