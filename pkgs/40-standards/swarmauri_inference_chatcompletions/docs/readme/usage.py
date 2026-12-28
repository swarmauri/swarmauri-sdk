from swarmauri_inference_chatcompletions import ChatCompletionsClient


async def ask(http_client):
    api = ChatCompletionsClient(http_client)
    return await api.acomplete(
        {
            "model": "qwen3",
            "messages": [{"role": "user", "content": "Summarize this task."}],
        }
    )
