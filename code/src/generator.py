import json
from pathlib import Path
from .models import TestCase

PROMPT_PATH = Path(__file__).resolve().parents[1] / "prompts" / "test_generation_v1.txt"

def build_prompt(requirement_id, user_story, acceptance_criteria, categories, count):
    template = PROMPT_PATH.read_text(encoding="utf-8")
    return template.format(
        requirement_id=requirement_id,
        user_story=user_story.strip(),
        acceptance_criteria=acceptance_criteria.strip(),
        categories=", ".join(categories),
        count=count,
    )

def generate_demo_cases(requirement_id, user_story, acceptance_criteria, categories, count):
    """Deterministic local provider for MVP/demo use; no external API required."""
    text = (user_story + " " + acceptance_criteria).lower()
    cases = []
    requested = categories or ["Positive", "Negative", "Boundary", "Edge"]
    templates = {
        "Positive": (
            "Verify the primary valid workflow succeeds",
            "Valid registered user/account and required system services are available.",
            "Valid input values that satisfy the stated acceptance criteria.",
            ["Open the feature under test.", "Enter valid data.", "Submit/complete the workflow."],
            "The workflow completes successfully and all applicable acceptance criteria are satisfied.",
            "High",
        ),
        "Negative": (
            "Verify invalid or unauthorized input is handled safely",
            "Feature is available for testing.",
            "Invalid, unregistered, unauthorized, or otherwise disallowed input.",
            ["Open the feature under test.", "Enter invalid/disallowed data.", "Submit the request."],
            "The request is rejected or safely handled without exposing protected information.",
            "High",
        ),
        "Boundary": (
            "Verify behavior at a stated limit or threshold",
            "Feature is available and a measurable limit/threshold exists.",
            "Value at or immediately beyond the documented boundary.",
            ["Prepare data at the requirement boundary.", "Submit the boundary value.", "Observe system behavior."],
            "The system enforces the documented boundary consistently.",
            "Medium",
        ),
        "Edge": (
            "Verify an uncommon but plausible workflow state",
            "Feature is available and prior state can be established.",
            "A rare/repeated/consumed/stale workflow condition.",
            ["Establish the edge condition.", "Attempt the workflow.", "Observe the resulting state."],
            "The system handles the unusual state without violating the stated requirement.",
            "Medium",
        ),
    }
    # specialize password reset demo
    if "password" in text and "reset" in text:
        specialized = {
            "Positive": ("Reset password using a registered email and valid link",
                         "A registered user exists and can access the registered email inbox.",
                         "Registered email; valid unused reset link.",
                         ["Open Forgot Password.", "Enter the registered email.", "Open the received reset link within the allowed time.", "Set a valid new password.", "Sign in with the new password."],
                         "Password is reset and the user can authenticate with the new password.", "High"),
            "Negative": ("Request password reset with an unregistered email",
                         "The email address is not associated with an account.",
                         "Unregistered email address.",
                         ["Open Forgot Password.", "Enter an unregistered email.", "Submit the request."],
                         "The system follows the defined security response and does not disclose account existence.", "High"),
            "Boundary": ("Use a reset link at/after the 30-minute expiration boundary",
                         "A reset link has been issued and its age can be controlled.",
                         "Reset link at the expiration threshold.",
                         ["Request a reset link.", "Wait until the expiration boundary.", "Attempt to use the link."],
                         "An expired link is rejected according to the requirement.", "High"),
            "Edge": ("Reuse a reset link after a successful password change",
                     "A password was successfully reset with the link.",
                     "Previously consumed reset link.",
                     ["Complete a successful password reset.", "Open the same link again.", "Attempt another reset."],
                     "The previously consumed link is rejected.", "High"),
        }
        templates.update(specialized)

    for i in range(count):
        cat = requested[i % len(requested)]
        obj, pre, data, steps, exp, pri = templates.get(cat, templates["Positive"])
        cases.append(TestCase(
            test_id=f"TC-{requirement_id}-{i+1:02d}",
            requirement_id=requirement_id,
            objective=obj,
            type=cat,
            preconditions=pre,
            test_data=data,
            steps=steps,
            expected_result=exp,
            priority=pri,
        ))
    return cases
