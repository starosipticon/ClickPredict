import json
from pathlib import Path
from threading import Lock
from datetime import datetime, timezone

LOG = Path(__file__).resolve().parents[1] / 'runtime' / 'feedback.jsonl'
LOCK = Lock()
ACTIONS = {'Принять рекомендации': 'select', 'Отклонить рекомендации': 'reject', 'Передать на проверку': 'escalate'}

def record_choice(result, action):
    if not result:
        return 'Сначала выполните анализ.'
    if action not in ACTIONS:
        return 'Выберите допустимое решение.'
    event = {'record_id': result['record_id'], 'action': ACTIONS[action],
             'status': 'pending_review' if ACTIONS[action] == 'escalate' else 'recorded',
             'model_updated': False, 'timestamp': datetime.now(timezone.utc).isoformat()}
    with LOCK:
        LOG.parent.mkdir(exist_ok=True)
        with LOG.open('a', encoding='utf-8') as f:
            f.write(json.dumps(event, ensure_ascii=False) + '\n')
    return 'Решение сохранено. Модель не изменена.'
