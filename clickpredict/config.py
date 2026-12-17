knowledge = {'version':'1.0', 'rules':[
    {'id':'R01','knowledge_id':'K01','field':'brightness','op':'<','threshold':0.25,'text':'Проверить яркость обложки.'},
    {'id':'R02','knowledge_id':'K02','field':'contrast','op':'<','threshold':0.15,'text':'Проверить читаемость и контраст.'},
    {'id':'R03','knowledge_id':'K03','field':'text_ratio','op':'>','threshold':0.30,'text':'Рассмотреть сокращение текста.'},
    {'id':'R04','knowledge_id':'K04','field':'clip_similarity','op':'<','threshold':0.30,'text':'Проверить соответствие обложки названию.'}]}
for rule in knowledge['rules']:
    rule['source'] = 'ЛР 11, экспертная конфигурация v1.0'
config = {'model_version':'1.0','dataset_version':'1.1','baseline_ctr':5.24,'seed':42,'languages':['ru','en']}
