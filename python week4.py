def main():
    # Ask user for the file name
    filename = input("Enter the name of the file to read: ")

    try:
        # Try opening and reading the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: uppercase transformation)
        modified_content = content.upper()

        # Create a new file and write the modified content
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ File processed successfully! Modified version saved as: {new_filename}")

    except FileNotFoundError:
        print("❌ Error: The file was not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: Permission denied when trying to read or write the file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
