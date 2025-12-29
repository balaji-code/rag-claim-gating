from dotenv import load_dotenv
load_dotenv()
from examples import EXAMPLES
from gate import answer_is_allowed
from contradiction import has_contradiction
from synthesize import synthesize_answer
from entailment import entails
import os
print("KEY LOADED:", bool(os.getenv("OPENAI_API_KEY")))
def run():
    for i, ex in enumerate(EXAMPLES, 1):
        allowed = answer_is_allowed(ex["answer"], ex["context"])

        print(f"\nExample {i}")
        print("Question:", ex["question"])
        print("Answer:", ex["answer"])

        print("Answerability result:", allowed)
        if allowed:
            contradictory = has_contradiction(
                ex["answer"],
                ex["context"]
            )
            print("Contradiction result:", contradictory)
            if not contradictory:
                entailed = entails(ex["answer"], ex["context"])
                print("Entailment result:", entailed)

                if not entailed:
                    print("Final output: I don't know")
                else:
                    result = synthesize_answer(ex["answer"], ex["context"])
                    if result == "I don't know":
                        print("Final output: I don't know")
                    else:
                        print(f"Final output: {result}")
            else:
                print("Final output: I don't know")
        else:
            print("Final output: I don't know")

        

if __name__ == "__main__":
    run()