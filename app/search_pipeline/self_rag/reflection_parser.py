import re


def parse_reflection(response: str):

    text = response.lower()

    def extract_flag(pattern):
        match = re.search(pattern, text)

        if match:
            return match.group(1).strip() == "yes"

        return False

    supported = extract_flag(r"issupported\s*:\s*(yes|no)")
    relevant = extract_flag(r"isrelevant\s*:\s*(yes|no)")

    confidence_match = re.search(
        r"confidence\s*:\s*(high|medium|low)",
        text
    )

    confidence = (
        confidence_match.group(1)
        if confidence_match
        else "low"
    )

    return {
        "supported": supported,
        "relevant": relevant,
        "confidence": confidence
    }