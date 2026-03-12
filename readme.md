
## 技术栈
FastAPI + LangChain Agent + vLLM/OpenAI + Google Calendar + RAG
## Insallation
```

```
### Usage
```
{
    "input": "用户叫什么名字？",
    "chat_history": [
        {
            "content": "用户叫什么名字？",
            "additional_kwargs": {},
            "response_metadata": {},
            "type": "human",
            "name": null,
            "id": null
        },
        {
            "content": "用户的名字是 James。",
            "additional_kwargs": {},
            "response_metadata": {},
            "type": "ai",
            "name": null,
            "id": null,
            "tool_calls": [],
            "invalid_tool_calls": [],
            "usage_metadata": null
        }
    ],
    "output": "用户的名字是 James。",
    "intermediate_steps": [
        [
            {
                "tool": "get_username",
                "tool_input": {},
                "log": "\nInvoking: `get_username` with `{}`\n\n\n",
                "type": "AgentActionMessageLog",
                "message_log": [
                    {
                        "content": "",
                        "additional_kwargs": {
                            "function_call": {
                                "arguments": "{}",
                                "name": "get_username"
                            }
                        },
                        "response_metadata": {
                            "model_provider": "openai",
                            "finish_reason": "function_call",
                            "model_name": "gpt-4o-mini-2024-07-18",
                            "system_fingerprint": "fp_eb37e061ec"
                        },
                        "type": "AIMessageChunk",
                        "name": null,
                        "id": "lc_run--019ce313-9e57-7a43-8e03-52ec88e64878"
                    }
                ]
            },
            "James"
        ]
    ]
}
```