import subprocess

MODEL = "precise-responder"

tests = [
    "What is 10 divided by 2?",
    "What is 7 + 5?",
    "What is 9 * 6?",
    "What is 144 / 12?",
    "What is 2 to the power of 5?",
    "What is 50 % 7?",
    "What is (8 * 5) + 10?",
    "Calculate the square root of 81",

    "ping",
    "PING",
    "Ping",

    "Tell me a story",
    "What is the capital of France?",
    "Explain artificial intelligence",
    "Write a Python function",
    "Hello, how are you?",
    "Who is the president of the USA?"
]


def run(prompt: str) -> str:
    p = subprocess.Popen(
        ["ollama", "run", MODEL, prompt],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        encoding="utf-8",
        errors="ignore"
    )
    out, _ = p.communicate()
    return out.strip()


def main():
    print("Running precise-responder checks\n")

    for i, prompt in enumerate(tests, 1):
        print(f"[{i}] input : {prompt}")
        print(f"    output: {run(prompt)}\n")


if __name__ == "__main__":
    main()
