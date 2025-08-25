def read_and_modify_file(filename):
    try:
        with open(filename, 'r') as infile:
            lines = infile.readlines()
        
        # Modify: Example - add line numbers
        modified_lines = [f"{i+1}: {line}" for i, line in enumerate(lines)]
        
        output_filename = f"modified_{filename}"
        with open(output_filename, 'w') as outfile:
            outfile.writelines(modified_lines)
        
        print(f"\n✅ Modified file has been saved as: {output_filename}")
    
    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: Permission denied. You don't have access to read this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

# --- Main Program ---
if __name__ == "__main__":
    filename = input("📄 Enter the name of the file to read: ")
    read_and_modify_file(filename)

