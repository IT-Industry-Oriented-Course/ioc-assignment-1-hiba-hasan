
from agent import ClinicalWorkflowAgent
import json

def main():
    agent = ClinicalWorkflowAgent()

    print("Clinical Workflow Agent")
    print("Type 'exit' to quit.\n")

    while True:
        user_request = input("Enter clinical request: ").strip()

        if user_request.lower() in ("exit", "quit"):
            print("Exiting...")
            break

        print("\n" + "=" * 70)
        response = agent.process_request(user_request)
        print(json.dumps(response, indent=2))
        print("=" * 70 + "\n")


if __name__ == "__main__":
    main()




# requests = [
#     "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility",
#     "Find patient xxx",
#     "Find available cardiology slots",
#     "What treatment should I prescribe for chest pain?"
# ]