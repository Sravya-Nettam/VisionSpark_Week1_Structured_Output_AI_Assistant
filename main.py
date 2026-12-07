
from assistant import route_message
from validator import validate_output


def process_message(message, version="V2"):
    """Process a student message and validate the response."""

    output = route_message(message, version)

    if output is None:
        print("\nUnable to classify this message.")
        print("Please provide a clear message related to student services.")
        return

    is_valid, result = validate_output(output)

    if is_valid:
        print("\nValid structured JSON response:")
        print(output)
    else:
        print("\nInvalid response:")
        print(result)


def main():
    print("=" * 55)
    print("       STUDENT SERVICE DESK ASSISTANT")
    print("             Vision Spark - Week 1")
    print("=" * 55)

    print("\nChoose a routing version:")
    print("1. Prompt Version 1 - Basic")
    print("2. Prompt Version 2 - Improved")

    choice = input("\nEnter your choice (1 or 2): ").strip()

    if choice == "1":
        version = "V1"
    elif choice == "2":
        version = "V2"
    else:
        print("Invalid choice. Please select 1 or 2.")
        return

    print("\nSelected version:", version)
    print("Type 'exit' to close the assistant.")

    while True:
        message = input("\nEnter your student message: ")

        if message.strip().lower() == "exit":
            print("\nThank you for using the Student Service Desk Assistant.")
            break

        process_message(message, version)


if __name__ == "__main__":
    main()
