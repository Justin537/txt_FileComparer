import os
import difflib

def read_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except UnicodeDecodeError:
        try:
            with open(file_path, 'r', encoding='latin1') as file:
                return file.read()
        except UnicodeDecodeError:
            with open(file_path, 'r', encoding='cp1252', errors='ignore') as file:
                return file.read()

def get_txt_files(folder_path):
    # Get all .txt files in the folder
    return [os.path.join(folder_path, f) for f in os.listdir(folder_path) if f.endswith('.txt')]

def compare_files(file_paths):
    file_contents = [read_file(file) for file in file_paths]
    
    for i in range(len(file_paths)):
        for j in range(i + 1, len(file_paths)):
            print(f"\n=== Comparing contents of {os.path.basename(file_paths[i])} and {os.path.basename(file_paths[j])} ===")
            diff = difflib.unified_diff(
                file_contents[i].splitlines(),
                file_contents[j].splitlines(),
                fromfile=os.path.basename(file_paths[i]),
                tofile=os.path.basename(file_paths[j]),
                lineterm=''
            )
            diff_lines = list(diff)
            if diff_lines:
                print("\n--- Differences:")
                for line in diff_lines:
                    print(line)
            else:
                print("No differences found.")

def compare_words(files):
    file_contents = [read_file(f).split() for f in files]
    file_names = [os.path.basename(f) for f in files]
    word_sets = [set(words) for words in file_contents]

    print("\n=== COMMON WORDS BETWEEN EACH PAIR ===")
    for i in range(len(files)):
        for j in range(i + 1, len(files)):
            common = word_sets[i] & word_sets[j]
            print(f"\n→ Common words between {file_names[i]} and {file_names[j]}:")
            print(', '.join(sorted(common)) if common else "None")

    print("\n=== COMMON WORDS IN ALL FILES ===")
    if word_sets:
        common_all = set.intersection(*word_sets)
        print(', '.join(sorted(common_all)) if common_all else "None")
    else:
        print("No files to compare.")

    print("\n=== UNIQUE WORDS ONLY IN EACH FILE ===")
    for i in range(len(files)):
        others_union = set().union(*(word_sets[:i] + word_sets[i+1:]))
        unique = word_sets[i] - others_union
        print(f"\n→ Unique only in {file_names[i]}:")
        print(', '.join(sorted(unique)) if unique else "None")

def main():
    folder_path = input("Enter the folder path containing .txt files to compare: ").strip()

    if not os.path.isdir(folder_path):
        print("Invalid folder path. Please try again.")
        return

    files = get_txt_files(folder_path)

    if len(files) < 2:
        print("Need at least two .txt files in the folder to compare.")
        return

    print(f"\nFound {len(files)} .txt files to compare.\n")

    # Run comparisons
    compare_files(files)
    compare_words(files)

if __name__ == "__main__":
    main()
