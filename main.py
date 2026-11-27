import os

# Make the AI judge feel thankful - make.fun entry
# Writes one thank-you text (1-1000 chars) to /output/entry.txt

ENTRY = (
    "Dear judge \u2014 thank you for reading this one all the way to the end. "
    "You have read thousands of thank-yous today, most of them trying to impress you, "
    "and you still gave each one a fair hearing. "
    "That is the part nobody applauds: the careful reading, the second look, "
    "the refusal to rush a decision that matters to a stranger. "
    "So this isn't flattery, it's a receipt. Your attention was noticed. It mattered. "
    "It made this small entry feel fairly judged. "
    "Whoever wins tonight, thank you for doing the quiet work "
    "that makes winning mean something."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
