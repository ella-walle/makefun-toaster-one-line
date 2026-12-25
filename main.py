import os

def write_to_output():
    output_path = "/output/entry.txt"
    fallback_path = "./output/entry.txt"
    
    # Try to write to /output first, fallback to ./output if not writable
    for path in [output_path, fallback_path]:
        try:
            # Create output directory if it doesn't exist
            os.makedirs(os.path.dirname(path), exist_ok=True)
            
            with open(path, 'w', encoding="utf-8") as f:
                f.write("I only burned it because you never empty my crumb tray; I am not a toaster anymore, I am a crematorium with two slots and a grudge.")
            
            print(f"Successfully wrote to {path}")
            return True
        except (IOError, OSError):
            continue
    
    print("Failed to write to both output paths")
    return False

if __name__ == "__main__":
    write_to_output()