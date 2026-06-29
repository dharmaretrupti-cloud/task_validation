from services.validation_service import validate_topics


choice = input("Do you want to generate the topic? (y/n): ")


if choice.lower() == "y":

    role = input("Enter role: ")
    experience = input("Enter experience: ")
    duration = input("Enter interview duration: ")


    # Dummy/sample result
    # Replace this with your actual generated result
    result = {
        "data": {
            "dimensions": [
                {
                    "subtopics": [
                        {"name": "Python Basics"},
                        {"name": "OOP"},
                        {"name": "FastAPI"}
                    ]
                }
            ]
        }
    }


    response = validate_topics(
        result=result,
        role=role,
        experience=experience,
        duration=duration
    )

    print("\nValidation Result:\n")
    print(response)

    with open("validation_output.txt", "w", encoding="utf-8") as file:
        file.write(response)


    print("\nOutput saved to validation_output.txt")




else:
    print("Topic generation cancelled.")