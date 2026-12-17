from uuid import uuid4
import numpy as np
from .config import config, knowledge

def analyze_image(image, title, rights):
    if not rights: return 'Отказ: подтвердите право использования обложки.', None
    if image is None or not isinstance(title,str) or not 1 <= len(title.strip()) <= 300:
        return 'Загрузите изображение и введите название (1–300 символов).', None
    if image.width*image.height > 20_000_000: return 'Изображение слишком большое.', None
    pixels=np.asarray(image.convert('L').resize((320,180)),dtype=float)/255
    features={'brightness':float(pixels.mean()),'contrast':float(pixels.std())}
    advice=[r['text'] for r in knowledge['rules'] if r['field'] in features and features[r['field']] < r['threshold']]
    key=uuid4().hex
    result={'record_id':key,'predicted_ctr':config['baseline_ctr'],'features':features,'recommendations':advice,'status':'fallback','model_version':config['model_version']}
    text=f"## CTR: {config['baseline_ctr']:.2f}%\nУчебный постоянный прогноз, не оценка конкретной обложки.\n\nЯркость: {features['brightness']:.2f} · Контраст: {features['contrast']:.2f}\n\n### Рекомендации\n"+'\n'.join('- '+a for a in advice or ['По двум доступным признакам замечаний нет.'])+'\n\nOCR и CLIP не подключены: текст и соответствие названию требуют ручной проверки.'
    return text,result
