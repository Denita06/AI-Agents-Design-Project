from reader import read_file
from agent import study_helper_agent
from utils import save_output

def main():
    while True:
        file_path = input("Enter the path to your PDF or DOCX file: ").strip()

        try:
            file_content = read_file(file_path)
        except Exception as e:
            print("Error reading file:",e)
            return

        print("\nProcessing...\n")

        # Send file content to the agent
        response = study_helper_agent(file_content)

        print("\n---Study Helper Output---\n")
        print(response)

        save = input("\nSave output to file (y/n): ").strip().lower()
        if save == "y":
            save_output(response)

if __name__ == "__main__":
    main()
