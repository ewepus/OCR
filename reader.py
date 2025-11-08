import json

with open('C:/Users/ewepu/PycharmProjects/OCR/output/photo5_res.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

if 'rec_texts' in data and isinstance(data['rec_texts'], list):
    all_text = data['rec_texts']

    i = 1
    with open('result.txt', 'w', encoding='utf-8') as output_file:
        for line in all_text:
            if i % 5 == 0:
                output_file.write(line + '\n')
            else:
                output_file.write(line + ' ')
            i += 1

    print(f"Сохранено {len(all_text)} строк в файл 'result.txt'")