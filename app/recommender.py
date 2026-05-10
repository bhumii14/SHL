import json

# Load SHL assessment data
with open("data/shl_data.json", "r", encoding="utf-8") as f:
    assessments = json.load(f)


def recommend_assessment(messages):
    latest_message = messages[-1].content.lower()

    # Off-topic refusal
    if "legal" in latest_message or "salary" in latest_message:
        return {
            "reply": "I can only help with SHL assessments.",
            "recommendations": [],
            "end_of_conversation": False
        }

    # Compare assessments
    elif "difference" in latest_message or "compare" in latest_message:
        return {
            "reply": (
                "OPQ32r measures personality traits and workplace behavior, "
                "while Verify Interactive G+ measures cognitive ability and problem-solving skills."
            ),
            "recommendations": [],
            "end_of_conversation": False
        }

    # Java recommendation
    elif "java" in latest_message:
        recommendations = [
            test for test in assessments
            if "java" in test["skills"].lower()
        ]

        return {
            "reply": "Here are recommended Java assessments.",
            "recommendations": recommendations[:5],
            "end_of_conversation": False
        }

    # Python recommendation
    elif "python" in latest_message:
        recommendations = [
            test for test in assessments
            if "python" in test["skills"].lower()
        ]

        return {
            "reply": "Here are recommended Python assessments.",
            "recommendations": recommendations[:5],
            "end_of_conversation": False
        }

    # SQL recommendation
    elif "sql" in latest_message:
        recommendations = [
            test for test in assessments
            if "sql" in test["skills"].lower()
        ]

        return {
            "reply": "Here are recommended SQL assessments.",
            "recommendations": recommendations[:5],
            "end_of_conversation": False
        }

    # Personality recommendation
    elif "personality" in latest_message:
        recommendations = [
            test for test in assessments
            if "personality" in test["skills"].lower()
        ]

        return {
            "reply": "Here are recommended personality assessments.",
            "recommendations": recommendations[:5],
            "end_of_conversation": False
        }

    # Vague query handling
    elif "assessment" in latest_message or "hiring" in latest_message:
        return {
            "reply": "Can you tell me the job role, required skills, and experience level?",
            "recommendations": [],
            "end_of_conversation": False
        }

    # Default fallback
    else:
        return {
            "reply": "Please provide more details about the role you're hiring for.",
            "recommendations": [],
            "end_of_conversation": False
        }