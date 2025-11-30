# Программа анализирует текстовые данные из файла text.txt и выводит различные статистические характеристики.

def main():     # Чтение данных из файла
    try:
        with open('text.txt', 'r', encoding='utf-8') as file:
            lines = file.readlines()
            text = ''.join(lines)
    except FileNotFoundError:
        print("Ошибка: Файл text.txt не найден!")
        return
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return


    def count_lines_from_readlines(lines): # Подсчет строк в файле
        return len(lines)
    
    line_count = count_lines_from_readlines(lines)


    def count_total_sentences(text): # Подсчет предложений в файле
        if not text:
            return 0
        sentence_endings = ['.', '!', '?', '…']
        count = 0
        for i in range(len(text)):
            if text[i] in sentence_endings:
                if i == len(text) - 1 or text[i + 1].isspace() or text[i + 1] in ['"', "'", '»', ')',']', '}']:
                    count += 1
        return count
    
    sentences_count = count_total_sentences(text)


    def count_total_words(text): # Подсчет слов в файле
        words = text.split()
        valid_words = []
        for word in words:
            cleaned_word = word.strip('.,!?;:"()[]{}«»—')
            if cleaned_word and any(char.isalpha() for char in cleaned_word):
                valid_words.append(cleaned_word)
        return len(valid_words)
    
    words_count = count_total_words(text)




    print(f"Количество строк в файле: {line_count}") # Вывод общего количества строк в файле
    print(f"Количество предложений в файле: {sentences_count}") # Вывад общего количества предложений в файле
    print(f"Количество слов в файле: {words_count}") # Вывод общего количества слов в файле

    




if __name__ == "__main__":
    main()