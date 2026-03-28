import csv
import re
from collections import Counter
def clean_guion():
    
    with open("guion.txt", "r") as inpt, open("guion_no.txt", "w") as out:

        for line in inpt:
            if line.strip():
                out.write(line)
        
def words_to_list(cleaned_guion):
    with open(cleaned_guion, "r") as guion:
        text = guion.read().lower()
        list_words = re.findall(r'[a-zA-ZáéíóúÁÉÍÓÚñÑ]+', text)

    only_words = []
    count_words = Counter(list_words)

    with open("final_file.csv", 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['palabra', 'conteo'])
        for key, value in count_words.most_common():
            writer.writerow([key.capitalize(), value])

    print(f"file run with {len(count_words)} different words of {len(list_words)} total words")

clean_guion()
words_to_list("guion_no.txt")
print("test for dev branch")