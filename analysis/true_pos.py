# Function to read the file and store lines as lists of integers, skipping comments
def read_file(file_path):
    lines = []
    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()
            if line and not line.startswith('#'):  # Skip empty lines and comments
                try:
                    # Split line on any whitespace and convert to integers
                    lines.append(list(map(int, line.split())))
                except ValueError:
                    print(f"Skipping invalid line: {line}")
    return lines

'''def read_file(file_path):
    lines = []
    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()
            if line and not line.startswith('#'):  # Skip empty lines and comments
                try:
                    lines.append(list(map(int, line)))
                except ValueError:
                    print(f"Skipping invalid line: {line}")
    return lines
'''
# Function to count true positives compared to the reference line
def count_true_positives(reference, line):
    return sum(1 for ref, current in zip(reference, line) if ref == 1 and current == 1)

# Main function
def main():
    file_path = 'contacts_full.series'  # Replace with your actual file path

    # Read the file
    lines = read_file(file_path)

    if not lines:
        print("No valid data lines found in the file.")
        return

    # Take the first line as the reference
    reference = lines[0]

    total_positives = sum(reference)

    # Compare each subsequent line to the reference
    percentages = []
    for line in lines[1:]:
        true_positives = count_true_positives(reference, line)
        percentage = (true_positives / total_positives) * 100 if total_positives > 0 else 0
        percentages.append(percentage)
        print(percentage)
    # Print the results
    #for i, percentage in enumerate(percentages, start=1):
     #   print(f"{percentage:.2f}% true positives")
if __name__ == "__main__":
    main()

