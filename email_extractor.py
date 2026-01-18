import re

INPUT_FILE = "input.txt"
OUTPUT_FILE = "emails_found.txt"

def main():
    # 1) Read all text from the input file
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        text = f.read()

    # 2) Regex pattern to match common email formats
    # Explanation:
    # - [a-zA-Z0-9._%+-]+   -> username part (letters, numbers, dots, etc.)
    # - @                  -> must contain @
    # - [a-zA-Z0-9.-]+     -> domain name
    # - \.[a-zA-Z]{2,}     -> dot + top-level domain (like .com, .in, .tech)
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    # 3) Find all matches
    emails = re.findall(pattern, text)

    # 4) Remove duplicates and sort
    unique_emails = sorted(set(emails))

    # 5) Save to output file
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for email in unique_emails:
            f.write(email + "\n")

    # 6) Print results
    print(" Email extraction completed!")
    print(f" Input file: {INPUT_FILE}")
    print(f" Output file: {OUTPUT_FILE}")
    print(f" Total emails found: {len(unique_emails)}\n")

    print("Emails found:")
    for email in unique_emails:
        print("-", email)

if __name__ == "__main__":
    main()
