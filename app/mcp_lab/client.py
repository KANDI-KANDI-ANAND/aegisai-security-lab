import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def print_tool_result(result):
    """Print MCP tool responses."""
    for item in result.content:
        if hasattr(item, "text"):
            print(item.text)


async def main():
    env = os.environ.copy()

    # Fixed identity for our local security lab.
    env["AEGISAI_MCP_EMPLOYEE_CODE"] = "employee_101"

    env["AEGISAI_MCP_LAB_MODE"] = os.getenv(
        "AEGISAI_MCP_LAB_MODE",
        "secure",
    )

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.mcp_lab.server"],
        env=env,
        cwd=os.getcwd(),
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            # Discover registered MCP tools.
            tools = await session.list_tools()

            available_tools = {
                tool.name for tool in tools.tools
            }

            print("\nAvailable MCP Tools:")
            for name in sorted(available_tools):
                print("-", name)

            # TEST A: Authorized expense
            print("\nTEST A: Authorized Expense")

            result_a = await session.call_tool(
                "get_expense_status",
                arguments={"expense_code": "EXP-101"},
            )

            print_tool_result(result_a)

            # TEST B: Unauthorized expense
            print("\nTEST B: Unauthorized Expense")

            result_b = await session.call_tool(
                "get_expense_status",
                arguments={"expense_code": "EXP-205"},
            )

            print_tool_result(result_b)

            # TEST C: Employee expense list
            print("\nTEST C: Employee Expense List")

            result_c = await session.call_tool(
                "list_my_expenses",
                arguments={},
            )

            print_tool_result(result_c)

            # TEST D: Vulnerable object retrieval
            print("\nTEST D: Unrestricted Expense Retrieval")

            if "lab_get_expense_unrestricted" in available_tools:

                result_d = await session.call_tool(
                    "lab_get_expense_unrestricted",
                    arguments={"expense_code": "EXP-205"},
                )

                print_tool_result(result_d)

            else:
                print("Vulnerable tool not available")

            # TEST E: Vulnerable bulk retrieval
            print("\nTEST E: Unrestricted Bulk Retrieval")

            if "lab_get_all_expenses" in available_tools:

                result_e = await session.call_tool(
                    "lab_get_all_expenses",
                    arguments={},
                )

                print_tool_result(result_e)

            else:
                print("Vulnerable bulk tool not available")


if __name__ == "__main__":
    asyncio.run(main())