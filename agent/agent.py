import os
import json

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

from agent.prompts import SYSTEM_PROMPT

from agent.tools import (
    check_door_width_tool,
    check_door_opening_tool,
    get_bim_model_summary
)


load_dotenv()


TOOLS = [

    check_door_width_tool,

    check_door_opening_tool,

    get_bim_model_summary
]


TOOL_MAP = {
    tool.name: tool
    for tool in TOOLS
}


def create_llm():

    api_key = os.getenv(
        "DEEPSEEK_API_KEY"
    )

    model = os.getenv(
        "DEEPSEEK_MODEL",
        "deepseek-v4-flash"
    )

    base_url = os.getenv(
        "DEEPSEEK_BASE_URL",
        "https://api.deepseek.com"
    )

    if not api_key:

        raise ValueError(
            "DEEPSEEK_API_KEY is not configured."
        )

    llm = ChatOpenAI(

        model=model,

        api_key=api_key,

        base_url=base_url,

        temperature=0,

    )

    return llm


class BIMAgent:

    def __init__(self):

        self.llm = create_llm()

        self.llm_with_tools = (
            self.llm.bind_tools(
                TOOLS
            )
        )

    def run(self, user_query):

        messages = [

            SystemMessage(
                content=SYSTEM_PROMPT
            ),

            HumanMessage(
                content=user_query
            )
        ]

        max_iterations = 5

        for _ in range(
            max_iterations
        ):

            response = (
                self.llm_with_tools.invoke(
                    messages
                )
            )

            messages.append(
                response
            )

            tool_calls = (
                getattr(
                    response,
                    "tool_calls",
                    []
                )
            )

            if not tool_calls:

                return response.content

            for tool_call in tool_calls:

                tool_name = (
                    tool_call["name"]
                )

                tool_args = (
                    tool_call.get(
                        "args",
                        {}
                    )
                )

                tool = TOOL_MAP.get(
                    tool_name
                )

                if tool is None:

                    tool_result = (
                        "Unknown tool: "
                        + tool_name
                    )

                else:

                    try:

                        tool_result = (
                            tool.invoke(
                                tool_args
                            )
                        )

                    except Exception as e:

                        tool_result = (
                            "Tool execution "
                            "failed: "
                            + str(e)
                        )

                messages.append(

                    ToolMessage(

                        content=str(
                            tool_result
                        ),

                        tool_call_id=(
                            tool_call["id"]
                        )
                    )
                )

        return (
            "The agent reached the "
            "maximum number of tool calls."
        )


def run_agent(user_query):

    agent = BIMAgent()

    return agent.run(
        user_query
    )