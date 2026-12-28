GAS_MINING_GUNS = (
    'Проверьте описания своих пушек. Если ни в одном из них не указано, что пушка эффективна при добыче газа, '
    'на сжижение газа уйдёт много времени. Заранее подберите хотя бы одну подходящую пушку.'
)
AST_MISSILES = (
    'Даже самые дешёвые ракеты, мины и торпеды хорошо подходят для разрушения неподвижных астероидов.'
)
DEBRIS_MISSILES = (
    'Даже самые дешёвые ракеты, мины и торпеды хорошо подходят для разрушения неподвижных блоков мусора.'
)
KEY_SCANNER = (
    'Если у вас хороший сканер, то он может сам показывать астероиды с ключём. Они будут выделены зелёным цветом.'
)
WRECK_SCANNER = (
    'Если у вас хороший сканер, то он может сам показывать астероиды с ключём. Они будут выделены зелёным цветом.'
)

HOW_TO_HACK = (
    '<PARA/><PARA/>'
    '<TEXT>Чтобы начать взлом вы должны подлететь прямо к взламываемой панели и выбрать кнопку "взломать" в вашем спецоборудовании.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/hack01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Откроется панель взлома. Нажимайте на кнопки и ищите нужный цвет. Ближний цвет будет назван "максимальным", другие цвета говорят дальность до искомого цвета. '
    'Используйте полузнок, чтобы определить ближайшие цвета. Выберите режим показа символов в случае, если хотите упростить задачу или у вас проблемы с восприятием цветов.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/hack02.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>В случае ошибки панель взлома перезапустится. В случае успеха ключ попадёт в ваш трюм автоматически.</TEXT><PARA/><PARA/>'
    '<JUST loc="left"/>'
)

ROID_MINER = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>Чтобы попасть на рудокоп, найдите ключ в одном из ближайших астероидов. Атакуйте астероиды по очереди.</TEXT><PARA/><PARA/>'
    '<TEXT>Если астероид взорвался с белым эффектом, то на нём точно нет ключа. Переходите к следующему.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ast01.jpg" width="50%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Если астероид взорвался зелёным эффектом, то продлжайте атаковать его до тех пор, пока не вылетит ключ.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ast02.jpg" width="50%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{AST_MISSILES}</TEXT><PARA/><PARA/>'
    f'<TEXT>{KEY_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ast_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)
ASTEROID_ROCK = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>Чтобы попасть на заброшенную исследовательскую базу, найдите ключ в одном из ближайших астероидов. Атакуйте астероиды по очереди.</TEXT><PARA/><PARA/>'
    '<TEXT>Если астероид взорвался с белым эффектом, то на нём точно нет ключа. Переходите к следующему.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ast01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Если астероид взорвался зелёным эффектом, то продлжайте атаковать его до тех пор, пока не вылетит ключ.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ast02.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{AST_MISSILES}</TEXT><PARA/><PARA/>'
    f'<TEXT>{KEY_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ast_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

GAS_MINER_OLD = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>Чтобы попасть на газодобывающую станцию, найдите ключ в одном из ближайших ледяных астероидов. Атакуйте астероиды по очереди.</TEXT><PARA/><PARA/>'
    '<TEXT>Если астероид взорвался с белым эффектом, то на нём точно нет ключа. Переходите к следующему.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ice01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Если астероид взорвался зелёным эффектом, то продлжайте атаковать его до тех пор, пока не вылетит ключ.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ice02.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{AST_MISSILES}</TEXT><PARA/><PARA/>'
    f'<TEXT>{KEY_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ice_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

ASTEROID_ICE = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>Чтобы попасть на заброшенную исследовательскую базу, найдите ключ в одном из ближайших ледяных астероидов. Атакуйте астероиды по очереди.</TEXT><PARA/><PARA/>'
    '<TEXT>Если астероид взорвался с белым эффектом, то на нём точно нет ключа. Переходите к следующему.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/xice01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Если астероид взорвался зелёным эффектом, то продлжайте атаковать его до тех пор, пока не вылетит ключ.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/xice02.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{AST_MISSILES}</TEXT><PARA/><PARA/>'
    f'<TEXT>{KEY_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ice_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

DEBRIS_MANUFACTORING = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>Чтобы попасть на плавильную установку, найдите ключ в одном из мусорных брикетов. Атакуйте брикеты по очереди.</TEXT><PARA/><PARA/>'
    '<TEXT>Если кусок брикета взорвался с белым эффектом, то на нём точно нет ключа. Переходите к следующему.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/deb01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Если кусок бриекта взорвался зелёным эффектом, то продлжайте атаковать его до тех пор, пока не вылетит ключ.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/deb02.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{DEBRIS_MISSILES}</TEXT><PARA/><PARA/>'
    f'<TEXT>{KEY_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/debr_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

BATTLESHIP_HACKABLE = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>'
    'Чтобы попасть на линкор, взломайте панель рядом с ним и заберите ключ.'
    '</TEXT>'
    f'{HOW_TO_HACK}'
    '<POP/></RDL>'
)

BATTLESHIP_LOCKED = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>Ключ от линкора спрятан в обломках одного из ближайших истребителей.</TEXT><PARA/><PARA/>'
    '<TEXT>Включите показ статус цели и визуально осмотрите обломки. Ключ будет выделен синим цветом на верном обломке истребителя. Выбейте ключ из корабля.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/wreck01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{WRECK_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/debr_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

LUXURY_LOCKED = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>Ключ от лайнера спрятан в обломках одного из ближайших истребителей.</TEXT><PARA/><PARA/>'
    '<TEXT>Включите показ статус цели и визуально осмотрите обломки. Ключ будет выделен синим цветом на верном обломке истребителя. Выбейте ключ из корабля.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/wreck01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{WRECK_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/debr_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

HACKABLE_LUXURY = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>'
    'Чтобы попасть на лайнер, взломайте панель рядом с ним и заберите ключ.'
    '</TEXT>'
    f'{HOW_TO_HACK}'
    '<POP/></RDL>'
)

HACKABLE_SOLAR_PLANT = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>'
    'Чтобы попасть на солнечный генератор, взломайте панель рядом с ним и заберите ключ.'
    '</TEXT>'
    f'{HOW_TO_HACK}'
    '<POP/></RDL>'
)

SOLAR_PLANT = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>Чтобы попасть на плавильную установку, найдите ключ в одном из мусорных брикетов. Атакуйте брикеты по очереди.</TEXT><PARA/><PARA/>'
    '<TEXT>Если кусок брикета взорвался с белым эффектом, то на нём точно нет ключа. Переходите к следующему.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/deb01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Если кусок бриекта взорвался зелёным эффектом, то продлжайте атаковать его до тех пор, пока не вылетит ключ.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/deb02.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{DEBRIS_MISSILES}</TEXT><PARA/><PARA/>'
    f'<TEXT>{KEY_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/debr_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

STATION_RUINS = ('Рядом с руинами станции есть стыковочные узлы, которые можно взломать.')

HACKABLE_STATION = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>'
    'Чтобы открыть доступ к стыковочному узлу, взломайте панель рядом с ним и заберите ключ.'
    '</TEXT>'
    f'{HOW_TO_HACK}'
    '<POP/></RDL>'
)
