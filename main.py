from browser_tools import navigate, scroll_down, take_screenshot
from playwright.sync_api import sync_playwright
from llm import call_llm
from tool_schemas import navigate_tool, scroll_down_tool, take_screenshot_tool

tools = [navigate_tool, scroll_down_tool, take_screenshot_tool]

messages = [
    {
        "role": "user",
        "content": "Navigate to https://dev.to, scroll down twice by 600 pixels each time, and take a screenshot."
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
    max_iterations = 5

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
            selected_function = available_tools[function_name]

            returned_value = selected_function(page, **arguments)
            print(returned_value)

            tool_message = {
                "role": "tool",
                "tool_name": function_name,
                "content": returned_value
            }

            messages.append(tool_message)
        if iteration == max_iterations:
            print("Maximum iterations reached, more iterations are not allowed")

    


