from google import genai

from utils.config import GEMINI_API_KEY


client = genai.Client(
    api_key=GEMINI_API_KEY
)


def validate_topics(
    result,
    role,
    experience,
    duration
):

    dimensions = result.get(
        "data",
        {}
    ).get(
        "dimensions",
        []
    )

    topics = []

    for dimension in dimensions:

        for subtopic in dimension.get(
            "subtopics",
            []
        ):

            topics.append(
                subtopic["name"]
            )

    topics_text = "\n".join(topics)

    prompt = f"""
    You are an expert technical interviewer.

    your task is to honestly evaluate whether the generated interview topics are relevant and appropriate.

    SCORING RULES:

    5/5:
    - Highly relevant
    - Strong topic coverage
    - Well balanced
    - Properly aligned with role and experience

    4/5:
    - Mostly good
    - Minor missing concepts
    - Slight imbalance

    3/5:
    - Average relevance
    - Some important topics missing
    - Generic or weak coverage

    2/5:
    - Weak alignment
    - Major missing concepts
    - Poor coverage

    1/5:
    - Irrelevant or incorrect topics

    
    Important:

   - Do not give 5/5 unless fully justified.
   - Deduct marks if:
      - topics are generic
      - role-specific concepts are missing
      - senority mismatch exists
      - duration distribution is unrealistic
      - depth is insufficient


    Input:
    Role: {role}

    Experience: {experience}

    Duration: {duration} minutes

    Generated Topics:
    {result}

   
    Return format:

Role Relevance: X/5 - reason

Experience Fit: X/5 - reason

Skill Coverage: X/5 - reason

Time Allocation: X/5 - reason

Specificity: X/5 - reason

Overall Score: X/25

Final Verdict:
- Excellent
- Good
- Average
- Poor
"""





    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "temperature":0.2
        }
    )

    return response.text