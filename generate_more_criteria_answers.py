#!/usr/bin/env python3
"""
Generate additional criteria_answers data for more interesting analytics.
"""

import json
import random
from datetime import datetime, timedelta

# Load existing data
with open('secret_guest/secret_guest/db/seeds/criteria_answers.json', 'r', encoding='utf-8') as f:
    existing_answers = json.load(f)

with open('secret_guest/secret_guest/db/seeds/visits.json', 'r', encoding='utf-8') as f:
    visits = json.load(f)

with open('secret_guest/secret_guest/db/seeds/criteria.json', 'r', encoding='utf-8') as f:
    criteria = json.load(f)

# Generate more answers for different hotels
new_answers = []

# Comments for different criteria
comments_by_criterion = {
    1: [  # Соответствие фото и описания
        "Номер полностью соответствует фотографиям на сайте. Все детали интерьера, мебель и планировка точно как на карточке отеля.",
        "Есть небольшие расхождения с фото. Цвет стен немного отличается, но общий стиль сохранён.",
        "Номер значительно отличается от фотографий. Мебель другая, планировка изменена.",
        "Фотографии устаревшие. Номер был обновлён, но фото не обновили.",
        "Полное соответствие. Даже мелкие детали декора точно как на фото."
    ],
    2: [  # Чистота номера при заезде
        "Номер идеально чистый. Никаких следов предыдущих гостей, свежий запах, безупречная постель.",
        "Хорошая чистота, но есть небольшие пятна на ковре. В остальном всё отлично.",
        "Чистота удовлетворительная. Есть пыль в углах, но основные поверхности чистые.",
        "Номер грязный. Пятна на постели, пыль везде, неприятный запах.",
        "Отличная чистота. Видно, что уборка проведена тщательно."
    ],
    3: [  # Чистота санузла
        "Санузел безупречно чистый. Никакой плесени, все поверхности блестят, расходники свежие.",
        "Хорошая чистота санузла. Есть небольшой налёт на кранах, но в целом чисто.",
        "Санузел чистый, но есть следы плесени в углах. Расходники в наличии.",
        "Санузел грязный. Плесень в швах, налёт на поверхностях, закончилась туалетная бумага.",
        "Идеальная чистота. Всё блестит, никаких следов использования."
    ],
    4: [  # Техническое состояние номера
        "Всё работает отлично. Свет, розетки, ТВ, кондиционер, холодильник - всё функционирует.",
        "Большинство приборов работает. Есть проблема с одной розеткой, но это не критично.",
        "Есть несколько неисправностей. ТВ работает с перебоями, кондиционер шумит.",
        "Много неисправностей. Не работает свет в ванной, сломан холодильник, ТВ не включается.",
        "Все системы работают идеально. Никаких нареканий к техническому состоянию."
    ],
    5: [  # Шум и звукоизоляция
        "Отличная звукоизоляция. Тишина в номере, не слышно соседей и уличного шума.",
        "Хорошая звукоизоляция. Иногда слышны шаги в коридоре, но это не мешает.",
        "Звукоизоляция средняя. Слышны разговоры соседей, но не критично.",
        "Плохая звукоизоляция. Постоянно слышны соседи, уличный шум, шаги в коридоре.",
        "Идеальная тишина. Никаких посторонних звуков не слышно."
    ]
}

# Generate answers for visits 2-10 (assuming we have more visits)
for visit_id in range(2, 11):
    for criterion in criteria[:10]:  # First 10 criteria
        criterion_id = criterion['name']
        
        # Find criterion ID by name
        criterion_obj = next((c for c in criteria if c['name'] == criterion_id), None)
        if not criterion_obj:
            continue
            
        # Generate rating (1-5)
        rating = random.randint(1, 5)
        
        # Get comment based on rating
        comments = comments_by_criterion.get(criterion_obj.get('id', 1), ["Стандартный комментарий"])
        comment = random.choice(comments)
        
        # Add some variation to comments
        if rating == 1:
            comment = comment.replace("отлично", "ужасно").replace("хорошо", "плохо").replace("идеально", "ужасно")
        elif rating == 2:
            comment = comment.replace("отлично", "плохо").replace("хорошо", "удовлетворительно")
        elif rating == 4:
            comment = comment.replace("отлично", "хорошо")
        
        new_answer = {
            "criterion_id": criterion_obj.get('id', 1),
            "visit_id": visit_id,
            "rate": rating,
            "comment": comment,
            "measurement_value": random.uniform(1.0, 10.0) if random.choice([True, False]) else None,
            "measurement_unit": "м" if random.choice([True, False]) else None,
            "time_value": random.randint(5, 120) if random.choice([True, False]) else None,
            "checklist_items": json.dumps(["Проверено", "Выполнено"]) if random.choice([True, False]) else None,
            "is_positive": random.choice([True, False]) if random.choice([True, False]) else None,
            "evidence_photos": json.dumps([f"https://unsplash.com/photo-{random.randint(1000000000, 9999999999)}"]) if random.choice([True, False]) else None
        }
        
        new_answers.append(new_answer)

# Combine existing and new answers
all_answers = existing_answers + new_answers

# Save updated file
with open('secret_guest/secret_guest/db/seeds/criteria_answers.json', 'w', encoding='utf-8') as f:
    json.dump(all_answers, f, ensure_ascii=False, indent=2)

print(f"Generated {len(new_answers)} new criteria answers")
print(f"Total answers: {len(all_answers)}")
