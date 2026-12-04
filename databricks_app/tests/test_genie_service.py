import json

from services.genie_service import GenieService


def main():

    genie = GenieService()

    print("\nTEST 1: Initial conversation")
    print("=" * 60)

    first_response = genie.ask(
        "How many fictional students and assessment "
        "responses are available in this dataset?"
    )

    print(json.dumps(first_response, indent=2, default=str))

    conversation_id = first_response.get("conversation_id")

    if not conversation_id:
        raise RuntimeError("No conversation ID returned.")

    print("\nTEST 2: Follow-up question")
    print("=" * 60)

    second_response = genie.ask(
        "Which mathematical topic is the most challenging "
        "for these students?",
        conversation_id=conversation_id,
    )

    print(json.dumps(second_response, indent=2, default=str))

    assert (
        second_response.get("conversation_id")
        == conversation_id
    ), "Conversation ID mismatch."

    print("\nMulti-turn conversation test successful.")


if __name__ == "__main__":
    main()
