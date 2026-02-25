import sys
import re
import unicodedata

def clean_wordlist(input_file, output_file):
    unique_words = set()
    
    print(f"Reading and processing {input_file}...")
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            for line in f:

                line = line.lower()
                

                line = unicodedata.normalize('NFKD', line).encode('ASCII', 'ignore').decode('utf-8')
                

                line = re.sub(r'[^a-z\s]', '', line)
                

                words = line.split()
                

                unique_words.update(words)
                
    except FileNotFoundError:
        print(f"Error: The file {input_file} was not found.")
        sys.exit(1)
        
    print(f"Found {len(unique_words)} unique words. Sorting and saving...")
    

    sorted_words = sorted(unique_words)
    

    with open(output_file, 'w', encoding='utf-8') as f:
        for word in sorted_words:
            if word: 
                f.write(word + '\n')
                
    print(f"Done! Cleaned wordlist saved to {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python clean_wordlist.py <input_file> <output_file>")
        print("Example: python clean_wordlist.py 1millionwordlist.txt cleaned_wordlist.txt")
        sys.exit(1)
        
    input_filename = sys.argv[1]
    output_filename = sys.argv[2]
    
    clean_wordlist(input_filename, output_filename)
