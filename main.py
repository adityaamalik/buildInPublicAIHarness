from browser_tools import navigate, scroll_down, take_screenshot
from playwright.sync_api import sync_playwright
from llm import call_llm
from tool_schemas import navigate_tool, scroll_down_tool, take_screenshot_tool
from prompts import BROWSER_AGENT_SYSTEM_PROMPT

tools = [navigate_tool, scroll_down_tool, take_screenshot_tool]

messages = [
    {
        "role": "system",
        "content": BROWSER_AGENT_SYSTEM_PROMPT
    },
    {
        "role": "user",
        "content": "Navigate to dev.to, scroll down twice and take a screenshot."
    }
]

available_tools = {
    "navigate": navigate,
    "scroll_down": scroll_down,
    "take_screenshot": take_screenshot
}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=1000)
    page = browser.new_page()

    iteration = 0
    max_iterations = 10

    while iteration < max_iterations:
        iteration+=1
        print(f"Current iteration: {iteration}")
        llm_response = call_llm(messages, tools)
        
        messages.append(llm_response.message)
        if not llm_response.message.tool_calls:
            print(llm_response.message.content)
            break
        for tool_call in llm_response.message.tool_calls:
            function_name = tool_call.function.name
            arguments = tool_call.function.arguments
            selected_function = available_tools.get(function_name)

            if not selected_function:
                tool_error_message = {
                    "role": "tool",
                    "tool_name": function_name,
                    "content": "Requested tool doesn't exist."
                }

                messages.append(tool_error_message)
                continue

            try:
                returned_value = selected_function(page, **arguments)
            except Exception as e:
                returned_value = (
                    f"Tool '{function_name} failed: "
                    f"{type(e).__name__}: {e}"
                )

            print(returned_value)

            tool_message = {
                "role": "tool",
                "tool_name": function_name,
                "content": returned_value
            }

            messages.append(tool_message)
        if iteration == max_iterations:
            print("Maximum iterations reached, more iterations are not allowed")

    


