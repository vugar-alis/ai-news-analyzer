from typing import Protocol


class LLM(Protocol):
    def generate(self, prompt: str) -> str: ...


class FakeLLM:
    def generate(self, prompt: str) -> str:
        return f"AI response to: {prompt}"


class AnotherLLM:
    def generate(self, prompt: str) -> str:
        return f"Another AI says: {prompt}"


class FakeTestLLM:
    def __init__(self):
        self.last_prompt = ""

    def generate(self, prompt: str) -> str:
        self.last_prompt = prompt
        return "Test response"


class NewsAgent:
    def __init__(self, llm: LLM):
        self.llm = llm

    def summarize(self, title: str) -> str:
        prompt = f"Summarize this news: {title}"
        return self.llm.generate(prompt)


llm = FakeTestLLM()
agent = NewsAgent(llm)

result = agent.summarize("OpenAI releases a new model")
print(result)
print(llm.last_prompt)
