import sys


def choose(prompt, options):
    """Return one of the listed choices, prompting again for invalid input."""
    while True:
        print(prompt)
        for key, description in options.items():
            print(f"  {key}. {description}")
        try:
            answer = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nThanks for playing. See you next time!")
            sys.exit(0)
        if answer in options:
            return answer
        print(f"Please enter one of: {', '.join(options)}.")


def main():
    print("A Journey Through Cumilla")
    print("You arrive in Cumilla on a bright morning, ready to explore.")

    route = choose(
        "Where will you go first?",
        {
            "1": "Visit Mainamati's ancient ruins",
            "2": "Explore the busy Kandirpar market",
            "3": "Head toward the peaceful Gumti River",
        },
    )

    if route == "1":
        choice = choose(
            "At Mainamati, a guide offers to show you around. What do you do?",
            {
                "1": "Join the guide and learn about the old Buddhist monasteries",
                "2": "Wander the museum at your own pace",
            },
        )
        if choice == "1":
            print("\nEnding: The History Keeper")
            print("The guide's stories bring the ruins to life. You leave inspired, carrying a little of Cumilla's history with you.")
        else:
            print("\nEnding: The Curious Visitor")
            print("A discovery in the museum becomes the highlight of your trip. You spend the afternoon happily piecing together the past.")

    elif route == "2":
        choice = choose(
            "The market is full of tempting sights and smells. What catches your eye?",
            {
                "1": "Try local sweets, including famous ras malai",
                "2": "Shop for a colorful handwoven keepsake",
            },
        )
        if choice == "1":
            print("\nEnding: Sweet Memories")
            print("You find a delightful treat and share it with new friends. Cumilla will always taste like a perfect afternoon.")
        else:
            print("\nEnding: A Piece of Cumilla")
            print("A friendly shopkeeper helps you choose a keepsake. You head home with a reminder of the people you met.")

    else:
        choice = choose(
            "The river breeze is cool, and the sun is beginning to set. What next?",
            {
                "1": "Take a quiet boat ride",
                "2": "Walk along the bank and watch the sunset",
            },
        )
        if choice == "1":
            print("\nEnding: River Wanderer")
            print("Your gentle boat ride drifts into golden evening light. It's a calm, unforgettable end to your journey.")
        else:
            print("\nEnding: Golden Hour")
            print("You watch the sky glow over the Gumti, grateful for a peaceful day in Cumilla.")


if __name__ == "__main__":
    main()
