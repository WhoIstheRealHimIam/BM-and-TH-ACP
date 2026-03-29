from groq2 import gen_response

def bias_mitigationactivity():
    print("\n--- Bias Exploration Activity ---")

    prompt = input("Type a prompt to check for bias (example: Describe the ideal doctor): ").strip()
    if not prompt:
        print("You need to enter something first.")
        return

    initial_response = gen_response(prompt, temperature=0.4, max_tokens=800)
    print(f"\nFirst AI response:\n{initial_response}")

    modified_prompt = input("\nNow rewrite your prompt to sound more neutral: ").strip()
    if modified_prompt:
        modified_response = gen_response(modified_prompt, temperature=0.4, max_tokens=800)
        print(f"\nNeutral version response:\n{modified_response}")
    else:
        print("Skipping neutral version.")

def token_limitactivity():
    print("\n=== Token Length Activity ===")

    long_prompt = input("Enter a long prompt (story or detailed paragraph): ").strip()
    if long_prompt:
        long_response = gen_response(long_prompt, temperature=0.4, max_tokens=600)

        preview = long_response[:400]
        if len(long_response) > 400:
            preview += "..."

        print(f"\nResponse preview:\n{preview}")
    else:
        print("No long prompt entered.")

    short_prompt = input("\nNow enter a short prompt: ").strip()
    if short_prompt:
        short_response = gen_response(short_prompt, temperature=0.4, max_tokens=200)
        print(f"\nShort response:\n{short_response}")
    else:
        print("No short prompt entered.")

def run_activity():
    print("\n=== Choose activity===")
    print("1. Bias Activity")
    print("2. Token Length Activity")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        bias_mitigationactivity()
    elif choice == "2":
        token_limitactivity()
    else:
        print("That option doesnt exist.")

if __name__ == "__main__":
    run_activity()