import os
def clean_text(text):
    cleaned = ''.join(e for e in text if e.isalnum() or e.isspace())
    cleaned = ' '.join(cleaned.split())
    return cleaned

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
    
if __name__ == "__main__":
    file_path = input("Enter the path to the resume file: ")
    process_resume(file_path)