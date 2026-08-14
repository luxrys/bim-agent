from agent.agent import ask_agent


question = """
请进行一次基础 BIM 合规检查，
同时检查门宽和消防属性。
"""


answer = ask_agent(
    question
)


print("\n")
print("=" * 60)
print("AI BIM COMPLIANCE REPORT")
print("=" * 60)
print("\n")

print(answer)