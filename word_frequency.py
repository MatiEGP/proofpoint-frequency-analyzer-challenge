def analyze_word_frequency(file_path):
    punctuation = ".,;:¡!¿?()[]{}'\"-_"
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            word_count = {}
            
            for line in file:
                # convert to lowercase and strip whitespace
                line = line.lower().strip()
                
                # replace punctuation marks with spaces
                for char in punctuation:
                    line = line.replace(char, " ")
                
                # split the line into individual words
                words = line.split()
                
                # manual counting logic using a dictionary
                for word in words:
                    word_count[word] = word_count.get(word, 0) + 1
            
            # sort the dictionary by frequency in descending order
            sorted_items = sorted(word_count.items(), key=lambda item: item[1], reverse=True)
            
            # display the top 10 most frequent words
            print(f"--- Top 10 Most Frequent Words ---")
            for word, frequency in sorted_items[:10]:
                print(f"{word}: {frequency}")

    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    target_file = "sample_text.txt"
    analyze_word_frequency(target_file)
