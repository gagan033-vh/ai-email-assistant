from src.analyzer import analyze_email, validate_analysis
from src.decision_engine import make_decision
from src.storage import save_analysis


def get_email():
    """Collect a multi-line email from the user."""

    print("\n=== AI EMAIL ASSISTANT ===")
    print("Paste the complete email below.")
    print("Type END on a new line when finished.\n")

    lines = []

    while True:
        line = input()

        if line == "END":
            break

        lines.append(line)

    return "\n".join(lines).strip()


def get_tone():
    """Let the user select the reply tone."""

    print("\nChoose reply tone:")
    print("1. Professional")
    print("2. Friendly")
    print("3. Concise")

    choice = input("\nEnter 1, 2, or 3: ").strip()

    tones = {
        "1": "professional",
        "2": "friendly",
        "3": "concise",
    }

    return tones.get(choice, "professional")


def display_results(analysis, decision, saved_file):
    """Display the final AI analysis."""

    print("\n" + "=" * 55)
    print("AI EMAIL ANALYSIS")
    print("=" * 55)

    print(f"\nCategory: {analysis['category']}")
    print(f"Priority: {analysis['priority']}")

    print(
        f"Model confidence: "
        f"{float(analysis['confidence']) * 100:.1f}%"
    )

    print(
        f"Needs information: "
        f"{analysis['needs_information']}"
    )

    print(f"\nRequest:\n{analysis['request']}")

    print("\n" + "=" * 55)
    print("SYSTEM DECISION")
    print("=" * 55)

    print(decision)

    print("\n" + "=" * 55)
    print("SUGGESTED REPLY")
    print("=" * 55)

    print(analysis["suggested_reply"])

    print("\n" + "=" * 55)
    print(f"Saved analysis: {saved_file}")
    print("=" * 55)


def main():
    """Run the AI Email Assistant."""

    email = get_email()

    if not email:
        print("\nNo email provided.")
        return

    tone = get_tone()

    print("\n=== ANALYZING EMAIL ===")
    print("Please wait...")

    try:
        # AI analysis
        analysis = analyze_email(
            email,
            tone
        )

        # Validate AI output
        analysis = validate_analysis(
            analysis
        )

        # Deterministic decision
        decision = make_decision(
            analysis["priority"]
        )

        # Save result
        saved_file = save_analysis(
            email,
            tone,
            analysis,
            decision
        )

        # Display result
        display_results(
            analysis,
            decision,
            saved_file
        )

    except Exception as error:
        print("\nERROR:")
        print(error)
        print(
            "\nThe AI response could not be "
            "processed safely."
        )


if __name__ == "__main__":
    main()