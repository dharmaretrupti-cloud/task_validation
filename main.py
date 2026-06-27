from services.aceint_service import generate_topics

from services.validation_service import (
    validate_topics
)


def main():

    role = input(
        "Enter Role: "
    )

    experience = input(
        "Enter Experience Level: "
    )

    duration = int(
        input(
            "Enter Interview Duration: "
        )
    )

    result = generate_topics(
        role,
        experience,
        duration
    )

    validation = validate_topics(
        result,
        role,
        experience,
        duration
    )

    print("\n==========================")
    print("VALIDATION RESULT")
    print("==========================\n")

    print(validation)


if __name__ == "__main__":
    main()