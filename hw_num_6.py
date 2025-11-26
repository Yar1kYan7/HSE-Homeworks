import csv
import json


def main():
    user_categories = {}
    with open('purchase_log.txt', 'r', encoding='utf-8') as f:
        for line in f:
            try:
                data = json.loads(line.strip())
                user_id = data.get('user_id')
                category = data.get('category')
                if user_id != 'user_id' and category != 'category':
                    user_categories[user_id] = category
            except json.JSONDecodeError:
                continue


    with open('visit_log__1_.csv', 'r', encoding='utf-8') as visit_file, \
            open('funnel.csv', 'w', newline='', encoding='utf-8') as funnel_file:
        reader = csv.reader(visit_file)
        writer = csv.writer(funnel_file)
        writer.writerow(['user_id', 'source', 'category'])
        header = next(reader)
        for row in reader:
            user_id = row[0]
            source = row[1]
            if user_id in user_categories:
                category = user_categories[user_id]
                writer.writerow([user_id, source, category])


if __name__ == "__main__":
    main()