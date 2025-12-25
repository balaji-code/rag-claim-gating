from examples import EXAMPLES
from gate import answer_is_allowed
from contradiction import has_contradiction

def run():
    for i, ex in enumerate(EXAMPLES, 1):
        allowed = answer_is_allowed(ex["answer"], ex["context"])

        print(f"\nExample {i}")
        print("Question:", ex["question"])
        print("Answer:", ex["answer"])

        print("Allowed:", allowed)
        if allowed:
            contradictory = has_contradiction(
                ex["answer"],
                ex["context"]
            )

            print("Contradiction detected:", contradictory)

            if contradictory:
                print("→ I don't know")
            else:
                print("→ Answer allowed")
        else:
            print("→ I don't know")

        

if __name__ == "__main__":
    run()