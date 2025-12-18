from examples import EXAMPLES
from gate import answer_is_allowed

def run():
    for i, ex in enumerate(EXAMPLES, 1):
        allowed = answer_is_allowed(ex["answer"], ex["context"])

        print(f"\nExample {i}")
        print("Question:", ex["question"])
        print("Answer:", ex["answer"])
        print("Allowed:", allowed)

        if not allowed:
            print("→ I don't know")

if __name__ == "__main__":
    run()