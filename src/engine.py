import os

def process_resume(file_path):
    with open(file_path, "r") as f:
        text = f.read()

    cleaned = clean_text(text)

    # Create logs folder if not exists
    os.makedirs("logs", exist_ok=True)

    # Save output file
    with open("logs/output.txt", "w") as out:
        out.write(cleaned)

    print("Processing complete. Output saved in logs/output.txt")