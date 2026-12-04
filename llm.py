import ollama
# from tool_schemas import navigate_tool


# messages = [
#     {
#         "role": "user",
#         "content": "Navigate to https://dev.to"
#     }
# ]

# response= ollama.chat(
#     model,
#     messages,
#     tools=[navigate_tool]
# )

# for tool_call in response.message.tool_calls:
#     print(tool_call.function.name)
#     print(tool_call.function.arguments)

def call_llm(messages: list, tools: list) -> ollama.ChatResponse:
    model = "qwen3.5:latest"
    return ollama.chat(model, messages, tools=tools)