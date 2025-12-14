import random

class MysteryTrace:
    def __init__(self):
        self.suspects = [
            {"name": "Alex", "gender": "male", "age": "adult"},
            {"name": "Jordan", "gender": "female", "age": "adult"},
            {"name": "Sam", "gender": "male", "age": "teen"},
            {"name": "Taylor", "gender": "female", "age": "teen"}
        ]

        self.locations = ["library", "school", "park", "mall"]
        self.times = ["morning", "afternoon", "night"]

        self.case = {
            "suspect": random.choice(self.suspects),
            "location": random.choice(self.locations),
            "time": random.choice(self.times)
        }

        self.credibility = 7

    # ------------------ DISPLAY METHODS ------------------

    def show_intro(self):
        print("\n🕵️  MYSTERY TRACE")
        print("A logic-based deduction game.\n")

        print("SUSPECTS:")
        for s in self.suspects:
            print(f"- {s['name']} | {s['gender']} | {s['age']}")

        print("\nLOCATIONS:", ", ".join(self.locations))
        print("TIMES:", ", ".join(self.times))

        print("""
You may ask YES / NO questions about:
• gender (male / female)
• age (teen / adult)
• location
• time

Type HELP for examples.
Type GUESS to solve.
""")

    def show_help(self):
        print("""
EXAMPLE QUESTIONS:
- is the suspect male?
- is the suspect a teen?
- did it happen at the library?
- did it happen at night?
""")

    # ------------------ CORE GAME LOGIC ------------------

    def ask_question(self, question):
        question = question.lower()

        if "male" in question:
            return "YES" if self.case["suspect"]["gender"] == "male" else "NO"

        if "female" in question:
            return "YES" if self.case["suspect"]["gender"] == "female" else "NO"

        if "teen" in question:
            return "YES" if self.case["suspect"]["age"] == "teen" else "NO"

        if "adult" in question:
            return "YES" if self.case["suspect"]["age"] == "adult" else "NO"

        for loc in self.locations:
            if loc in question:
                return "YES" if self.case["location"] == loc else "NO"

        for t in self.times:
            if t in question:
                return "YES" if self.case["time"] == t else "NO"

        return "I don't understand."

    def force_guess(self):
        print("\n⚠️ Credibility exhausted — you must make a final guess!")

        name = input("Suspect name: ").strip()
        location = input("Location: ").strip().lower()
        time = input("Time: ").strip().lower()

        self.evaluate_guess(name, location, time)

    def evaluate_guess(self, name, location, time):
        if (
            name == self.case["suspect"]["name"] and
            location == self.case["location"] and
            time == self.case["time"]
        ):
            print("\n🎉 CASE SOLVED!")
            print("Outstanding deduction!")
        else:
            print("\n❌ Case failed.")
            print("Correct answer:")
            print(f"{self.case['suspect']['name']} at the {self.case['location']} during the {self.case['time']}.")

    # ------------------ GAME LOOP ------------------

    def play(self):
        self.show_intro()

        while True:
            print(f"\nCredibility remaining: {self.credibility}")

            if self.credibility == 0:
                self.force_guess()
                break

            command = input("> ").strip().lower()

            if command == "help":
                self.show_help()
                continue

            if command == "guess":
                name = input("Suspect name: ").strip()
                location = input("Location: ").strip().lower()
                time = input("Time: ").strip().lower()
                self.evaluate_guess(name, location, time)
                break

            self.credibility -= 1
            print(self.ask_question(command))


# ------------------ RUN GAME ------------------

if __name__ == "__main__":
    game = MysteryTrace()
    game.play()