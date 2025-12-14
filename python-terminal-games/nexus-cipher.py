import random

# ---------- CIPHER BASE CLASS ----------

class Cipher:
    def encode(self, text):
        raise NotImplementedError

    def decode(self, text):
        raise NotImplementedError

    def description(self):
        raise NotImplementedError


# ---------- CIPHER TYPES ----------

class CaesarCipher(Cipher):
    def __init__(self, shift):
        self.shift = shift

    def encode(self, text):
        result = ""
        for ch in text:
            if ch.isalpha():
                base = ord('A') if ch.isupper() else ord('a')
                result += chr((ord(ch) - base + self.shift) % 26 + base)
            else:
                result += ch
        return result

    def decode(self, text):
        result = ""
        for ch in text:
            if ch.isalpha():
                base = ord('A') if ch.isupper() else ord('a')
                result += chr((ord(ch) - base - self.shift) % 26 + base)
            else:
                result += ch
        return result

    def description(self):
        return f"Caesar Cipher (shift = {self.shift})"


class AtbashCipher(Cipher):
    def encode(self, text):
        return self.decode(text)

    def decode(self, text):
        result = ""
        for ch in text:
            if ch.isalpha():
                base = ord('A') if ch.isupper() else ord('a')
                result += chr(base + (25 - (ord(ch) - base)))
            else:
                result += ch
        return result

    def description(self):
        return "Atbash Cipher (alphabet reversed)"


class VowelShiftCipher(Cipher):
    def __init__(self):
        self.vowels = "aeiou"
        self.mapping = {self.vowels[i]: self.vowels[(i + 1) % 5] for i in range(5)}
        self.reverse = {v: k for k, v in self.mapping.items()}

    def encode(self, text):
        result = ""
        for ch in text:
            lower = ch.lower()
            if lower in self.mapping:
                new = self.mapping[lower]
                result += new.upper() if ch.isupper() else new
            else:
                result += ch
        return result

    def decode(self, text):
        result = ""
        for ch in text:
            lower = ch.lower()
            if lower in self.reverse:
                new = self.reverse[lower]
                result += new.upper() if ch.isupper() else new
            else:
                result += ch
        return result

    def description(self):
        return "Vowel Shift Cipher (a→e→i→o→u)"


# ---------- GAME ENGINE ----------

class NexusCipher:
    def __init__(self):
        self.rounds = 5
        self.credibility = 3
        self.ciphers = [
            CaesarCipher(3),
            CaesarCipher(5),
            AtbashCipher(),
            VowelShiftCipher()
        ]
        self.phrases = [
            "DATA INTEGRITY",
            "SYSTEM ACCESS",
            "ENCRYPTION FAILURE",
            "AUTHORIZED CHANNEL",
            "NETWORK BREACH"
        ]

    def start(self):
        print("\n=== NEXUS CIPHER ===")
        print("Cryptographic Analysis Assessment\n")

        for round_num in range(1, self.rounds + 1):
            print(f"\n--- ROUND {round_num} ---")
            print(f"Credibility: {self.credibility}")

            cipher = random.choice(self.ciphers)
            phrase = random.choice(self.phrases)

            encoded = cipher.encode(phrase)

            print("\nCipher Type:")
            print(cipher.description())
            print("\nEncoded Message:")
            print(encoded)

            answer = input("\nDecode the message: ").strip()

            if answer.upper() == phrase:
                print("✔ Correct")
            else:
                print("✘ Incorrect")
                self.credibility -= 1

                if self.credibility == 0:
                    print("\n⚠ Credibility depleted.")
                    print("You MUST make a final guess to continue.\n")
                    final_guess = input("Final Decode Attempt: ").strip()

                    if final_guess.upper() == phrase:
                        print("✔ Recovered credibility.")
                        self.credibility = 1
                    else:
                        print("\nASSESSMENT FAILED.")
                        return

        print("\nASSESSMENT COMPLETE.")
        print("Status: PASSED")
        print("Final Credibility:", self.credibility)


# ---------- RUN ----------

if __name__ == "__main__":
    game = NexusCipher()
    game.start()