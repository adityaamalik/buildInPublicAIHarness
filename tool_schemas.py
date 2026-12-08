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

document_tool_schemas = [
    {
        "type": "function",
        "function": {
            "name": "read_pdf",
            "description": (
                "Read a PDF document and return its text "
                "with page numbers. Use this tool to analyse "
                "candidate CVs and job descriptions."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "document_path": {
                        "type": "string",
                        "description": (
                            "Relative path of the PDF document "
                            "discovered using list_pdfs."
                        )
                    }
                },
                "required": ["document_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_pdfs",
            "description": (
                "Discover available PDF documents in the supplied directory "
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "directory_path": {
                        "type": "string",
                        "enum": ["candidates", "jobs"],
                        "description": "Directory containing PDF documents."
                    }
                },
                "required": ["directory_path"]
            }
        }
    }
]