def modify_content(content):
    
   # Function to modify the file content.
   
    return content.upper()

def file_read_write():
    try:
        # Ask user for  filename
        input_file = input("Enter the filename to read: ")

        # Try reading the file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify content
        modified = modify_content(content)

        # Write modified content to a new file
        output_file = "modified_" + input_file
        with open(output_file, "w") as f:
            f.write(modified)

        print(f" Success! Modified file saved as: {output_file}")

    except FileNotFoundError:
        print(" Error: The file you entered does not exist.")
    except PermissionError:
        print(" Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


# Run the program
file_read_write()