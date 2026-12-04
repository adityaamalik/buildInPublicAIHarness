navigate_tool = {
    "type": "function",
    "function": {
        "name": "navigate",
        "description": "Navigate the browser to a given URL.",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "The website URL to navigate to."
                }
            },
            "required": ["url"]
        }
    }
}

scroll_down_tool = {
    "type": "function",
    "function": {
        "name": "scroll_down",
        "description": "Scroll the current browser page down once by a specified number of pixels.",
        "parameters": {
            "type": "object",
            "properties": {
                "pixels": {
                    "type": "integer",
                    "description": "number of pixels to scroll down to."
                }
            },
            "required": ["pixels"]
        }
    }
}

take_screenshot_tool = {
    "type": "function",
    "function": {
        "name": "take_screenshot",
        "description": "Capture and save a screenshot of the current browser viewport.",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "Name of the screenshot file excluding the file extension."
                }
            },
            "required": ["filename"]
        }
    }
}