from text.strings import MultiString as MS

RETURN_NAMES = [
    "г. МакКинли ",
    "Скалистые",
    "Аппалачи",
    "Миссури",
    "Миссисипи",
    "Колорадо",
    "Великие Озера",
    "о. Кичоби",
    "г. Витни",
    "Долина Смерти",
    "Рио-Гранде",
    "Арканзас",
    "Бразос",
    "Колумбия",
    "Пекос",
    "Платт",
    "р. Красная",
    "Сан-Жоаквин",
    "Река Змейка",
    "Вобош ",
    "Йеллоустоун",
    "Гила",
    "Чаттахучи",
    "Канадский",
    "Иллинойс",
    "Сусьюханна",
    "Теннесси",
    "Огайо",
    "Великий Каньон",
    "о. Онтарио",
    "о. Соленое",
    "о. Эри",
    "Озеро Верхнее",
    "Озеро Гурон",
    "Озеро Мичиган",
    "Пик Пайка",
    "Гора Рушмор",
    "Гора Уилсон",
    "Гора Паломар",
    "Гора Св. Елены",
    "Остин",
    "Амарильо",
    "Абилен",
    "Даллас",
    "Эль-Пасо",
    "Сан-Антонио",
    "Александрия",
    "Лафайет",
    "Батон-Руж",
    "Новый Орлеан",
    "Албани",
    "Дюрхем",
    "Рочестер",
    "Пауфкипси",
    "Сиракузы",
    "Уотертаун",
    "Фрешно",
    "Окленд",
    "Сакраменто",
    "Сан-Франциско",
    "Сан-Хосе",
    "Дюранго",
    "Стерлинг",
    "Анхораж",
    "Фэрбенкс",
    "Джуно",
    "Кадьяк",
    "Ном",
    "Сьюард",
    "Винстон Салем",
    "Конкорд",
    "Шарлотта",
    "Роли",
    "Джэксонвилл",
    "Риф Ларго",
    "Западный  риф",
    "Киссими",
    "Майами",
    "Орландо",
    "Таллахаси",
    "Тампо",
    "Бостон",
    "Кембридж",
    "Лексингтон",
    "Провиденс",
    "Глендейл",
    "Джеймстаун",
    "Биллингс",
    "Бойсе",
    "Абердин",
    "Аннаполис",
    "Сиэтл",
    "Спокан",
    "Тахома",
    "Редмонд",
    "Портленд",
    "Мэдисон",
    "Милуоки",
    "Акрон",
    "Кливленд",
    "Гибралтар",
    "Шевиот",
    "Пенины",
    "Темза",
    "Хирдон Берн",
    "Тэйн",
    "Кэмел",
    "Гретта",
    "Тисс",
    "Край",
    "Минт",
    "Кент",
    "Траутбэк",
    "Тейв",
    "Твоч",
    "Стенли",
    "Тим",
    "Гаур",
    "Лохей",
    "Tay",
    "Гарб Гайор",
    "Браан",
    "Кинлас",
    "Твид",
    "Тайн",
    "Вайтаддер",
    "Гойт",
    "Эден",
    "Эйвон",
    "Блэквотер",
    "Торридж",
    "Кряж Англетарна",
    "Болото Блуберри",
    "Бли Ригг",
    "Биркхаус Мур",
    "Гибсон Нотт",
    "Гленридинг Додд",
    "Грасмур",
    "Нотбери",
    "Инглборо",
    "Белфаст",
    "Ноттингем",
    "Глазго",
    "Данди",
    "Плимут",
    "Сандерленд",
    "Блэкберн",
    "Бристоль",
    "Ливерпуль",
    "Флитвуд",
    "Дерби",
    "Оксфорд",
    "Салисбари",
    "Брайтон",
    "Кроули",
    "Глочестер",
    "Лютон",
    "Истбор",
    "Бирмингем",
    "Дамфри",
    "Близ",
    "Гленрот",
    "Шака Бра",
    "Дафтаун",
    "Калландер",
    "Брей",
    "Обан",
    "Маллайг",
    "Авимур",
    "Инвернесс",
    "Наас",
    "Лонгфорд",
    "Кастлбар",
    "Лофри",
    "Лимерик",
    "Гленгарифф",
    "Тюрле",
    "Лисберн",
    "Кардифф",
    "Монтгомери",
    "Херефорд",
    "Мертир Титфил",
    "Ньюпорт",
    "Суонси",
    "Саутгемптон",
    "Андовер",
    "Кантербери",
    "Эшфорд",
    "Фолкстон",
    "Ипсвич",
    "Шаффрон",
    "Хантингдон",
    "Ширнис",
    "Норвич",
    "Скарборо",
    "Перт",
    "Крифф",
    "Лочинвер",
    "Дюрнесс",
    "Стромнесс",
    "Фудзияма",
    "Кусиро",
    "Нагара",
    "Нара Иошино",
    "Симанто",
    "Иошино",
    "Нисики",
    "Бива",
    "Хируга",
    "Осако",
    "Иансе",
    "Оно",
    "Джинзай",
    "Фатацуно",
    "Иого",
    "Сакамото",
    "Казайа",
    "Шингу",
    "Шинджи",
    "Миката-Гоко",
    "Джизо Гатаке",
    "Каннот Иет-Даке",
    "Кита-Даке",
    "Осава-Даке",
    "Ока-Хиджири",
    "Камикучи-Даке",
    "Чаусу-Даке",
    "Акайши-Даке",
    "Сенмай-Даке",
    "Раусу",
    "Кинпу-Сан",
    "Асаки-Даке",
    "Танзава",
    "Сенджо-Даке",
    "Ниши-Нутори-Даке",
    "Шиоми-Даке",
    "Кай Кома-Га-Тaкe",
    "Пролив Иашаджин",
    "Иру-Даке",
    "Текари-Даке",
    "Чиба",
    "Фудзиошида",
    "Фукай",
    "Фукуока",
    "Фушики",
    "Гамагори",
    "Хашинох",
    "Хакодате",
    "Хигашикава",
    "Химеджи",
    "Какогава",
    "Камакура",
    "Карийа",
    "Кисаразу",
    "Китакушу",
    "Кобе",
    "Куре",
    "Киото",
    "Муцу",
    "Нагойа",
    "Намерикава",
    "Нара",
    "Оита",
    "Окинава",
    "Осака",
    "Сагамихара",
    "Саганосеки",
    "Сакаи",
    "Саката",
    "Саппоро",
    "Шига",
    "Такамацу",
    "Токушима",
    "Тоттори",
    "Цуиама",
    "Урава",
    "Вакайама",
    "Иокогама",
    "Иокосука",
    "Ассабу",
    "Сетана",
    "Румой",
    "Отару",
    "Тойокоро",
    "Обихиро",
    "Накаджима",
    "Шио",
    "Каназава",
    "Иаманака",
    "Иида",
    "Хакуба",
    "Иеда",
    "Шиоджири",
    "Дайто",
    "Ито",
    "Шизуока",
    "Фукушима",
    "Отама",
    "Нихонмацу",
    "Иамацури",
    "Мур",
    "Эльбе",
    "Эмс",
    "Альстерфлит",
    "Райн",
    "Вессер",
    "Загспиц",
    "Шварцвальд",
    "Воцманн",
    "Гроссглокнер",
    "Гроссвендигер",
    "Харз",
    "Хура",
    "Ветерштайнгебирг",
    "Эрцгебирг",
    "Хоген Таерн",
    "Некар",
    "Одер",
    "Саал",
    "Боденси",
    "Мюриц",
    "Шверинер",
    "Старнбергер",
    "Чимси",
    "Тироль",
    "Тофана",
    "Ахр",
    "Нах",
    "Саар",
    "Мозель",
    "Рувер",
    "Зольканал",
    "Балтик",
    "Ользетт",
    "Петруссе",
    "Спри",
    "Ландворканал",
    "Брукторхафен",
    "Нордеркайбе",
    "Обехафен",
    "Блоберен",
    "Хайдельберг",
    "Карлзрух",
    "Ульм",
    "Бремен",
    "Бремерхэвен",
    "Ансбах",
    "Бамберг",
    "Эрдинг",
    "Фризинг",
    "Графенвур",
    "Ингольштадт",
    "Ландшат",
    "Мюнхен",
    "Пассо",
    "Роттенбург",
    "Швондорф",
    "Виден",
    "Гельнхаусен",
    "Ханау",
    "Оффенбах",
    "Росток",
    "Бюргдорф",
    "Эмден",
    "Гарбсен",
    "Гамельн",
    "Ганновер",
    "Норденхэм",
    "Оснабрюкер",
    "Паттенсен",
    "Спринг",
    "Вильхельмшейвен",
    "Вольфенбуттен",
    "Бирхим",
    "Бонн",
    "Дортмунд",
    "Доссельдорф",
    "Кельн",
    "Липпштадт",
    "Духротт",
    "Мейнц",
    "Триэр",
    "Лейпциг",
    "Риса",
    "Аренсбургер",
    "Любек",
    "Рендсбург",
    "Соннеберг",
    "Вимар",
    "Визбаден",
    "Мюнхен",
    "Киель",
    "Постдам",
    "Магдебург",
    "Эрфурт",
    "Майнинген",
    "Саарбрюкен",
    "Варен",
    "Шенебек",
    "Верден",
]


class Static:
    def __init__(self, ids, ru_name):
        self.ids = ids
        self.ru_name = ru_name


# Freight dispatcher. Radio and captions use the same ten variants per cue.
CARGO_DISPATCH = {
    'collect': [
        Static(239330, MS('Заберите контейнеры в точке «%s0».',
                          'Collect the containers at %s0.')),
        Static(239331, MS('Следуйте на погрузку. Пункт выдачи — %s0.',
                          'Head to the pickup point, %s0.')),
        Static(239332, MS('Пункт погрузки — %s0.',
                          'Load the containers at %s0.')),
        Static(239333, MS('За следующей партией направляйтесь к точке «%s0».',
                          'Your next pickup is at %s0.')),
        Static(239334, MS('Новые контейнеры ждут вас в точке «%s0».',
                          'Containers are ready for pickup at %s0.')),
        Static(239335, MS('Пора на погрузку. Ваш ориентир — %s0.',
                          'Your loading point is %s0.')),
        Static(239336, MS('Получите контейнеры в точке «%s0».',
                          'Pick up the containers at %s0.')),
        Static(239337, MS('Трент, следующий пункт погрузки — %s0.',
                          'Trent, your next pickup point is %s0.')),
        Static(239338, MS('Держите курс на пункт выдачи «%s0».',
                          'Set course for the pickup point, %s0.')),
        Static(239339, MS('Вас ждут на погрузку в точке «%s0».',
                          'You are expected for loading at %s0.')),
    ],
    'deliver': [
        Static(239340, MS('Следуйте к получателю. Следующая остановка — %s0.',
                          'Proceed to the next delivery point, %s0.')),
        Static(239341, MS('Трент, вас ждут в точке «%s0».',
                          'Trent, they are expecting you at %s0.')),
        Static(239342, MS('Доставьте контейнеры в пункт «%s0».',
                          'Deliver the containers to %s0.')),
        Static(239343, MS('Возьмите курс на точку «%s0».',
                          'Set course for %s0.')),
        Static(239344, MS('Отправляйтесь на разгрузку. Пункт приёма — %s0.',
                          'Head to the unloading point, %s0.')),
        Static(239345, MS('Вас ждут на разгрузку в точке «%s0».',
                          'They are ready to unload at %s0.')),
        Static(239346, MS('Пора в путь. Ваш следующий пункт — %s0.',
                          'Time to depart. Your next stop is %s0.')),
        Static(239347, MS('Следуйте к точке «%s0».',
                          'Proceed to %s0.')),
        Static(239348, MS('Сдайте контейнеры в точке «%s0».',
                          'Drop off the containers at %s0.')),
        Static(239349, MS('Трент, держите курс на пункт приёма «%s0».',
                          'Trent, head for the delivery point, %s0.')),
    ],
    'license': [
        Static(239350, MS('Диспетчерская. Подлетите к терминалу А на восемьсот метров. Нажмите «Связь» и выберите транспорт, затем контракт.',
                          'Dispatch here. Get within eight hundred metres of terminal A. Hail it to select a ship, then a contract.')),
        Static(239351, MS('Трент, лицензия оформлена. Вызовите терминал А. Выберите транспорт и подходящий рейс.',
                          'Trent, your license is ready. Hail terminal A to choose a ship and a job.')),
        Static(239352, MS('Подойдите к терминалу А на восемьсот метров. Откройте «Связь», затем «Выбор транспорта».',
                          'Approach within eight hundred metres of terminal A. Click Hail, then Select transport.')),
        Static(239353, MS('Вас допустили к перевозкам. По связи с терминалом А выберите корабль, затем контракт.',
                          'Cleared for freight operations. Hail terminal A to choose a ship, then a contract.')),
        Static(239354, MS('Транспорт выдаёт терминал А. Свяжитесь с ним и выберите корабль для рейса.',
                          'Terminal A issues transports. Hail it to choose a ship for your run.')),
        Static(239355, MS('Трент, начинайте с терминала А. Вызовите его и выберите транспорт. Затем оформите заказ.',
                          'Trent, start at terminal A. Hail it and select a transport, then take a job.')),
        Static(239356, MS('Свяжитесь с терминалом А в пределах восьмисот метров. Сначала выберите корабль, потом рейс.',
                          'Hail terminal A within eight hundred metres. Choose your ship first, then your job.')),
        Static(239357, MS('Мистер Трент, свяжитесь с терминалом А. После выбора транспорта откроется список рейсов.',
                          'Mr. Trent, hail terminal A. Choose a transport to see the available jobs.')),
        Static(239358, MS('Выберите терминал А. Нажмите «Связь» и запросите транспорт. Затем выберите контракт.',
                          'Target terminal A. Click Hail to request a transport, then choose a contract.')),
        Static(239359, MS('Торговое управление на связи. Вызовите терминал А для выбора транспорта и рейса.',
                          'Trade authority here. Hail terminal A to choose your transport and route.')),
    ],
    'request_pickup': [
        Static(239360, MS('Вы на месте. Нажмите «Связь» и выберите «Получить груз».',
                          'You are in range. Click Hail and choose Collect cargo.')),
        Static(239361, MS('Для выдачи свяжитесь с отправителем. Выберите «Получить груз».',
                          'Hail the shipper and choose Collect cargo.')),
        Static(239362, MS('Выберите отмеченный объект. В меню связи нажмите «Получить груз».',
                          'Target the marked facility. Select Collect cargo from the Hail menu.')),
        Static(239363, MS('Трент, запросите выдачу через связь. Команда «Получить груз».',
                          'Trent, request pickup. Hail the facility and choose Collect cargo.')),
        Static(239364, MS('Груз готов к выдаче. Вызовите отправителя и нажмите «Получить груз».',
                          'Cargo ready. Hail the shipper and select Collect cargo.')),
        Static(239365, MS('Вы в зоне погрузки. По связи запросите «Получить груз».',
                          'You are in the loading area. Use Hail to request Collect cargo.')),
        Static(239366, MS('Ожидаем запрос на выдачу. Нажмите «Получить груз» в меню связи.',
                          'Awaiting your pickup request. Select Collect cargo in the Hail menu.')),
        Static(239367, MS('Можно запросить погрузку. Вызовите объект и выберите «Получить груз».',
                          'Ready for loading. Hail the facility and choose Collect cargo.')),
        Static(239368, MS('Здесь нужно забрать партию. Через «Связь» выберите «Получить груз».',
                          'This is your pickup. Click Hail and select Collect cargo.')),
        Static(239369, MS('Подтвердите получение по связи. Нужна команда «Получить груз».',
                          'Confirm pickup over comms. Use the Collect cargo command.')),
    ],
    'request_delivery': [
        Static(239370, MS('Вы на месте. Нажмите «Связь» и выберите «Сдать груз».',
                          'You are in range. Click Hail and choose Deliver cargo.')),
        Static(239371, MS('Вызовите получателя. В меню связи выберите «Сдать груз».',
                          'Hail the receiver and select Deliver cargo.')),
        Static(239372, MS('Трент, запросите разгрузку. Через «Связь» нажмите «Сдать груз».',
                          'Trent, request unloading. Click Hail, then Deliver cargo.')),
        Static(239373, MS('Получатель на связи. Выберите «Сдать груз».',
                          'The receiver is in range. Select Deliver cargo.')),
        Static(239374, MS('Вы в зоне выгрузки. Запросите по связи «Сдать груз».',
                          'You are in the unloading area. Use Hail and select Deliver cargo.')),
        Static(239375, MS('Здесь ждут вашу поставку. Вызовите объект и нажмите «Сдать груз».',
                          'Your shipment is expected here. Hail the facility and select Deliver cargo.')),
        Static(239376, MS('Пора разгружаться. По связи выберите «Сдать груз».',
                          'Time to unload. Open the Hail menu and choose Deliver cargo.')),
        Static(239377, MS('Запросите разрешение на сдачу. В меню связи нажмите «Сдать груз».',
                          'Request delivery clearance. Choose Deliver cargo in the Hail menu.')),
        Static(239378, MS('Выберите отмеченную цель. Нажмите «Связь», затем «Сдать груз».',
                          'Select the marked target. Click Hail, then Deliver cargo.')),
        Static(239379, MS('Место приёмки рядом. Свяжитесь с получателем и выберите «Сдать груз».',
                          'You are near the drop-off. Hail the receiver and select Deliver cargo.')),
    ],
    'leave': [
        Static(239380, MS('Остановите транспорт и перейдите на личный корабль.',
                          'Stop the transport and switch to your own ship.')),
        Static(239381, MS('Покиньте транспорт для перегрузки контейнеров.',
                          'Leave the transport to transfer the containers.')),
        Static(239382, MS('Перейдите на личный корабль. Можете начинать.',
                          'Switch to your own ship. You can begin.')),
        Static(239383, MS('Трент, оставьте транспорт здесь и пересядьте на свой корабль.',
                          'Trent, leave the transport here and switch to your own ship.')),
        Static(239384, MS('Остановитесь и покиньте транспорт.',
                          'Come to a stop and leave the transport.')),
        Static(239385, MS('Запрос принят. Пересядьте на свой корабль.',
                          'Request approved. Switch to your own ship.')),
        Static(239386, MS('Оставьте транспорт у места перегрузки. Вылетайте на своём корабле.',
                          'Leave the transport here and launch in your own ship.')),
        Static(239387, MS('Переходите на свой корабль. Разрешение получено.',
                          'Return to your own ship. You have clearance.')),
        Static(239388, MS('Для перегрузки покиньте транспорт.',
                          'Leave the transport to begin the transfer.')),
        Static(239389, MS('Трент, переходите на личный корабль.',
                          'Trent, switch to your own ship.')),
    ],
    'board': [
        Static(239390, MS('Вернитесь на транспорт и продолжайте рейс.',
                          'Board the transport and continue your run.')),
        Static(239391, MS('Пересядьте на транспорт. Пора отправляться.',
                          'Board the transport. Time to leave.')),
        Static(239392, MS('Транспорт готов. Возвращайтесь на борт.',
                          'Your transport is ready. Get back aboard.')),
        Static(239393, MS('Трент, займите место за штурвалом транспорта.',
                          'Trent, take the controls of your transport.')),
        Static(239394, MS('Вернитесь на борт транспорта.',
                          'Return to the transport.')),
        Static(239395, MS('Садитесь на транспорт и выдвигайтесь.',
                          'Board the transport and get underway.')),
        Static(239396, MS('Пора в путь. Возвращайтесь на транспорт.',
                          'Time to go. Return to your transport.')),
        Static(239397, MS('Продолжайте рейс на транспорте.',
                          'Continue the run aboard your transport.')),
        Static(239398, MS('Возвращайтесь за штурвал транспорта.',
                          'Take the controls of your transport again.')),
        Static(239399, MS('Трент, возвращайтесь на борт для отправления.',
                          'Trent, get back aboard for departure.')),
    ],
    'wrong': [
        Static(239400, MS('Этот груз здесь не ждут. Верните его на крепление и снимите отмеченный контейнер.',
                          'That load is for another stop. Put it back and take a marked container.')),
        Static(239401, MS('Проверьте накладную. Здесь нужны контейнеры в зелёных рамках.',
                          'Check the manifest. Deliver the containers marked in green here.')),
        Static(239402, MS('Вы сняли другой груз. Закрепите его обратно и сверьтесь со списком справа.',
                          'Wrong cargo. Put it back and check the list on the right.')),
        Static(239403, MS('Этот контейнер везём дальше. Для сдачи выберите груз в зелёной рамке.',
                          'That container stays aboard. Choose one marked in green for delivery.')),
        Static(239404, MS('Трент, получатель ждёт другую партию. Список товаров справа вверху.',
                          'Trent, the receiver expects a different shipment. Check the list at the top right.')),
        Static(239405, MS('Отказ в приёмке. Сверьте груз с текущим заданием.',
                          'Delivery refused. Check the cargo against your current task.')),
        Static(239406, MS('Оставьте этот груз на борту. Снимите контейнер с зелёной отметкой.',
                          'Keep this load aboard. Take a container with a green marker.')),
        Static(239407, MS('Этот груз в заявку не входит. Верните контейнер на свободное крепление.',
                          'This cargo is outside the order. Return it to a free mount.')),
        Static(239408, MS('Проверьте маркировку. К сдаче принимают груз в зелёных рамках.',
                          'Check the markings. Cargo for this stop is marked in green.')),
        Static(239409, MS('Ошибка при разгрузке. Сверьтесь со списком и замените контейнер.',
                          'Unloading error. Check the list and switch containers.')),
    ],
    'paid': [
        Static(239410, MS('Все поставки приняты. Оплата перечислена. Спасибо за работу, Трент.',
                          'All deliveries confirmed. Payment transferred. Good work, Trent.')),
        Static(239411, MS('Рейс завершён. Деньги на вашем счёте.',
                          'Run complete. Payment is in your account.')),
        Static(239412, MS('Заказ выполнен. Перевод подтверждён.',
                          'Order complete. Transfer confirmed.')),
        Static(239413, MS('Груз принят полностью. Мистер Трент, оплата отправлена.',
                          'Shipment received in full. Payment sent, Mr. Trent.')),
        Static(239414, MS('Расчёт произведён. Спасибо за доставку.',
                          'Payment complete. Thank you for the delivery.')),
        Static(239415, MS('Последний контейнер приняли. Работа оплачена.',
                          'Final container received. Payment issued.')),
        Static(239416, MS('Контракт закрыт. Вознаграждение перечислено.',
                          'Contract closed. Fee transferred.')),
        Static(239417, MS('Доставка подтверждена. Проверьте поступление на счёт.',
                          'Delivery confirmed. Check your account for payment.')),
        Static(239418, MS('Всё по накладной. Оплату перевели.',
                          'Manifest complete. Payment transferred.')),
        Static(239419, MS('Поставка завершена. Трент, вы получили оплату за рейс.',
                          'Shipment complete. Trent, you have been paid for the run.')),
    ],
    'failed': [
        Static(239420, MS('Контракт прерван. Прекратите грузовые операции.',
                          'Contract interrupted. Stop cargo operations.')),
        Static(239421, MS('Рейс отменён. Заявка закрыта.',
                          'Run cancelled. Order closed.')),
        Static(239422, MS('Задание прекращено. Остановите перегрузку.',
                          'Assignment terminated. Stop handling cargo.')),
        Static(239423, MS('Доставка отменена. Дальнейших указаний по рейсу не будет.',
                          'Delivery cancelled. No further orders for this run.')),
        Static(239424, MS('Трент, заказ снят. Прервите доставку.',
                          'Trent, the order has been withdrawn. Stop the delivery.')),
        Static(239425, MS('Рейс закрыт без выполнения. Грузовые работы прекращены.',
                          'Run closed without completion. Freight operations are over.')),
        Static(239426, MS('Передача груза остановлена. Контракт аннулирован.',
                          'Cargo transfer stopped. Contract cancelled.')),
        Static(239427, MS('Диспетчерская. Поставка отменена.',
                          'Dispatch here. Shipment cancelled.')),
        Static(239428, MS('Мистер Трент, рейс прерван. Задание закрыто.',
                          'Mr. Trent, the run has been interrupted. Assignment closed.')),
        Static(239429, MS('Заявка на перевозку снята. Операции завершены.',
                          'Freight order withdrawn. Operations ended.')),
    ],
    'magnet': [
        Static(239430, MS('Загрузите контейнеры на транспорт.',
                          'Load the containers onto your transport.')),
        Static(239431, MS('Приступайте к погрузке контейнеров.',
                          'Begin loading the containers.')),
        Static(239432, MS('Заберите контейнеры и закрепите их на транспорте.',
                          'Collect the containers and secure them on the transport.')),
        Static(239433, MS('Погрузите выделенные контейнеры на борт.',
                          'Load the marked containers.')),
        Static(239434, MS('Разрешаю погрузку. Закрепите контейнеры на транспорте.',
                          'Cleared to load. Secure the containers on your transport.')),
        Static(239435, MS('Контейнеры готовы. Перенесите их на транспорт.',
                          'The containers are ready. Move them onto your transport.')),
        Static(239436, MS('Трент, можете загружать контейнеры.',
                          'Trent, you can start loading.')),
        Static(239437, MS('Забирайте контейнеры. Ждём окончания погрузки.',
                          'Pick up the containers. We will stand by until loading is complete.')),
        Static(239438, MS('Начинайте погрузку на транспорт.',
                          'Start loading your transport.')),
        Static(239439, MS('Погрузка разрешена. Заберите контейнеры.',
                          'Loading approved. Collect the containers.')),
    ],
    'unload': [
        Static(239440, MS('Выгрузите отмеченные контейнеры.',
                          'Unload the marked containers.')),
        Static(239441, MS('Перенесите сюда контейнеры с зелёной отметкой.',
                          'Transfer the containers marked in green.')),
        Static(239442, MS('Приступайте к разгрузке.',
                          'Begin unloading.')),
        Static(239443, MS('Сдайте отмеченные контейнеры.',
                          'Deliver the marked containers.')),
        Static(239444, MS('Разгрузка разрешена. Снимайте отмеченные контейнеры.',
                          'Cleared to unload. Remove the marked containers.')),
        Static(239445, MS('Трент, начинайте разгрузку.',
                          'Trent, start unloading.')),
        Static(239446, MS('Снимите с транспорта контейнеры для этой остановки.',
                          'Unload the containers for this stop.')),
        Static(239447, MS('Приём открыт. Передайте отмеченные контейнеры.',
                          'Ready to receive. Transfer the marked containers.')),
        Static(239448, MS('Разрешаю выгрузку контейнеров.',
                          'You are cleared to unload the containers.')),
        Static(239449, MS('Разгрузите транспорт по отметкам.',
                          'Unload the containers shown in green.')),
    ],
    'destination': [
        Static(239470, MS('Конечный пункт рейса — %s0.',
                          'Your final destination is %s0.')),
        Static(239471, MS('Рейс завершится в точке «%s0».',
                          'Your run ends at %s0.')),
        Static(239472, MS('Последняя остановка на маршруте — %s0.',
                          'The last stop on your route is %s0.')),
        Static(239473, MS('Конечная точка маршрута — %s0.',
                          'The route ends at %s0.')),
        Static(239474, MS('Трент, ваш конечный пункт — %s0.',
                          'Trent, your final stop is %s0.')),
        Static(239475, MS('Заказ принят. Конечный пункт — %s0.',
                          'Contract accepted. Your final destination is %s0.')),
        Static(239476, MS('Последний получатель ждёт вас в точке «%s0».',
                          'Your last delivery is to %s0.')),
        Static(239477, MS('Маршрут подтверждён. Конечная остановка — %s0.',
                          'Route confirmed. Your final stop is %s0.')),
        Static(239478, MS('Трент, завершите рейс в точке «%s0».',
                          'Trent, finish your run at %s0.')),
        Static(239479, MS('Рейс подтверждён. Конечная точка — %s0.',
                          'Run confirmed. The last delivery point is %s0.')),
    ],
}

CARGO_INTAKE = [
    Static(239450, MS('Подведите контейнер к свободному пазу терминала.',
                      'Guide it to a free slot on the terminal.')),
    Static(239451, MS('Заведите контейнер в нишу рудокопа под потолок.',
                      'Guide it under the ceiling of the miner’s bay.')),
    Static(239452, MS('Заведите контейнер под потолок нижнего отсека, между выступами.',
                      'Guide it under the ceiling of the lower bay, between the protrusions.')),
    Static(239453, MS('Подведите контейнер к торцу барабана с любой стороны.',
                      'Guide it to either end of the drum.')),
    Static(239468, MS('Подведите контейнер к круглому проёму в центре веера.',
                      'Guide the container to the circular opening at the center of the array.')),
]

CARGO_MAGNET_HINT = Static(239469, MS('В меню спецоборудования включите режим магнита.',
                                     'Select magnet mode in the special equipment menu.'))

CARGO_FORMATS = [
    CARGO_MAGNET_HINT,
    Static(239454, MS('%!0 %s0', '%!0 %s0')),
    Static(239455, MS('%!0 — см. список справа вверху.', '%!0 — see the list at the top right.')),
    Static(239460, MS('%!0 — %s0 × %d0.', '%!0 — %s0 × %d0.')),
    Static(239461, MS('%!0 — %s0 × %d0, %s1 × %d1.', '%!0 — %s0 × %d0, %s1 × %d1.')),
    Static(239462, MS('%!0 — %s0 × %d0, %s1 × %d1, %s2 × %d2.', '%!0 — %s0 × %d0, %s1 × %d1, %s2 × %d2.')),
    Static(239463, MS('%!0 — %s0 × %d0, %s1 × %d1, %s2 × %d2, %s3 × %d3.', '%!0 — %s0 × %d0, %s1 × %d1, %s2 × %d2, %s3 × %d3.')),
]

STATIC_NAMES = [
    Static(239936, MS("Фоторежим", "Photo mode")),  # Photo Title
    Static(239937, MS("Камера", "Camera")),  # Photo Camera
    Static(239938, MS("Оптика", "Optics")),  # Photo Optics
    Static(239939, MS("Сцена", "Scene")),  # Photo Scene
    Static(239940, MS("Цвет", "Colour")),  # Photo Color
    Static(239941, MS("Эффекты", "Effects")),  # Photo Effects
    Static(239942, MS("Кадр", "Frame")),  # Photo Frame
    Static(239943, MS("Время остановлено", "Time paused")),  # Photo Paused
    Static(239944, MS("Время идёт", "Time running")),  # Photo Live
    Static(239945, MS("Снимок • сетевая игра продолжается", "Still • multiplayer continues")),  # Photo Network
    Static(239946, MS("Снять", "Capture")),  # Photo Shoot
    Static(239947, MS("Выйти", "Exit")),  # Photo Exit
    Static(239948, MS("Сбросить", "Reset")),  # Photo Reset
    Static(239949, MS("Сохранить", "Save")),  # Photo Save
    Static(239950, MS("Открыть папку", "Open folder")),  # Photo Folder
    Static(239951, MS("Скрыть", "Hide")),  # Photo Hide
    Static(239952, MS("Снимок сохранён", "Photo saved")),  # Photo Saved
    Static(239953, MS("Сохранение…", "Saving…")),  # Photo Saving
    Static(239954, MS("Не удалось сохранить снимок", "Could not save photo")),  # Photo Error
    Static(239955, MS("Недостаточно памяти для этого размера", "Insufficient memory for this size")),  # Photo Memory
    Static(239956, MS("Кадр недоступен", "Frame unavailable")),  # Photo Lost
    Static(239957, MS("Глубина недоступна", "Depth unavailable")),  # Photo NoDepth
    Static(239958, MS("Продолжить", "Continue")),  # Photo Accept
    Static(239959, MS("Отмена", "Cancel")),  # Photo Cancel
    Static(239960, MS("Время в игре пойдёт вперёд. События нельзя отменить.", "Game time will advance. Events cannot be undone.")),  # Photo Notice
    Static(239961, MS("Щёлкните по точке фокусировки", "Click a focus point")),  # Photo Pick
    Static(239962, MS("Фокус", "Focus")),  # Photo FocusHere
    Static(239963, MS("Исходный вид", "Original view")),  # Photo Stationary
    Static(239964, MS("Облёт", "Orbit")),  # Photo Orbit
    Static(239965, MS("Свободная", "Free")),  # Photo Free
    Static(239966, MS("Кабина", "Cockpit")),  # Photo Pilot
    Static(239967, MS("Интерьер", "Interior")),  # Photo Interior
    Static(239968, MS("Выкл.", "Off")),  # Photo Off
    Static(239969, MS("Вкл.", "On")),  # Photo On
    Static(239970, MS("По точке", "Point")),  # Photo Point
    Static(239971, MS("По объекту", "Subject")),  # Photo Object
    Static(239972, MS("Вручную", "Manual")),  # Photo Manual
    Static(239973, MS("Бесконечность", "Infinity")),  # Photo Infinity
    Static(239974, MS("Круг", "Round")),  # Photo Round
    Static(239975, MS("Шесть граней", "Hexagon")),  # Photo Hexagon
    Static(239976, MS("Оригинал", "Original")),  # Photo Original
    Static(239977, MS("Холодный металл", "Cold metal")),  # Photo Metal
    Static(239978, MS("Золотой час", "Golden hour")),  # Photo Gold
    Static(239979, MS("Глубокий космос", "Deep space")),  # Photo Deep
    Static(239980, MS("Плёнка", "Film")),  # Photo Film
    Static(239981, MS("Монохром", "Monochrome")),  # Photo Mono
    Static(239982, MS("Исходный", "Native")),  # Photo Native
    Static(239983, MS("16∶9", "16∶9")),  # Photo Wide
    Static(239984, MS("21∶9", "21∶9")),  # Photo Ultra
    Static(239985, MS("2,39∶1", "2.39∶1")),  # Photo Scope
    Static(239986, MS("3∶2", "3∶2")),  # Photo Classic
    Static(239987, MS("4∶3", "4∶3")),  # Photo TV
    Static(239988, MS("1∶1", "1∶1")),  # Photo Square
    Static(239989, MS("4∶5", "4∶5")),  # Photo Print
    Static(239990, MS("9∶16", "9∶16")),  # Photo Vertical
    Static(239991, MS("Нет", "None")),  # Photo None
    Static(239992, MS("Трети", "Thirds")),  # Photo Thirds
    Static(239993, MS("Центр", "Centre")),  # Photo Cross
    Static(239994, MS("Диагонали", "Diagonals")),  # Photo Diagonal
    Static(239995, MS("Золотое сечение", "Golden ratio")),  # Photo Ratio
    Static(239996, MS("Горизонт", "Horizon")),  # Photo Horizon
    Static(239997, MS("Перед носом", "Lead room")),  # Photo Lead
    Static(239998, MS("0,05×", "0.05×")),  # Photo Slow1
    Static(239999, MS("0,1×", "0.1×")),  # Photo Slow2
    Static(240000, MS("0,25×", "0.25×")),  # Photo Slow3
    Static(240001, MS("1×", "1×")),  # Photo Size1
    Static(240002, MS("1,5×", "1.5×")),  # Photo Size2
    Static(240003, MS("2×", "2×")),  # Photo Size3
    Static(240004, MS("м", "m")),  # Photo Metre
    Static(240005, MS("°", "°")),  # Photo Degree
    Static(240006, MS("%", "%")),  # Photo Percent
    Static(240007, MS("м/с", "m/s")),  # Photo SpeedUnit
    Static(240008, MS("EV", "EV")),  # Photo Stops
    Static(240009, MS("Камера", "Camera")),  # Photo Mode
    Static(240010, MS("Свой корабль", "My ship")),  # Photo Player
    Static(240011, MS("Игровая цель", "Current target")),  # Photo Target
    Static(240012, MS("Вписать объект", "Frame subject")),  # Photo Fit
    Static(240013, MS("Вписать деталь", "Frame detail")),  # Photo Detail
    Static(240014, MS("Сохранять размер", "Keep size")),  # Photo Keep
    Static(240015, MS("Скорость", "Speed")),  # Photo Speed
    Static(240016, MS("Мин. скорость", "Minimum speed")),  # Photo MinSpeed
    Static(240017, MS("Макс. скорость", "Maximum speed")),  # Photo MaxSpeed
    Static(240018, MS("Инерция", "Inertia")),  # Photo Damping
    Static(240019, MS("Сквозь объекты", "Pass through")),  # Photo Through
    Static(240020, MS("Исходный ракурс", "Original view")),  # Photo Home
    Static(240021, MS("Угол обзора", "Field of view")),  # Photo Fov
    Static(240022, MS("Крен", "Roll")),  # Photo Roll
    Static(240023, MS("Фокусировка", "Focus mode")),  # Photo Focus
    Static(240024, MS("Дистанция", "Distance")),  # Photo Distance
    Static(240025, MS("Выбрать точку", "Pick focus")),  # Photo Select
    Static(240026, MS("Размытие", "Blur")),  # Photo Blur
    Static(240027, MS("Передний план", "Foreground")),  # Photo Near
    Static(240028, MS("Задний план", "Background")),  # Photo Far
    Static(240029, MS("Форма бликов", "Bokeh shape")),  # Photo Shape
    Static(240030, MS("Резкие грани", "Focus peaking")),  # Photo Peak
    Static(240031, MS("Лупа", "Magnifier")),  # Photo Loupe
    Static(240032, MS("Ход времени", "Time scale")),  # Photo Rate
    Static(240033, MS("Медленно • удерживать", "Slow • hold")),  # Photo Run
    Static(240034, MS("На один шаг", "Advance one step")),  # Photo Step
    Static(240035, MS("Мой корабль", "My ship")),  # Photo Hull
    Static(240036, MS("Приборная панель", "Cockpit")),  # Photo Cabin
    Static(240037, MS("Следы двигателя", "Engine trails")),  # Photo Engine
    Static(240038, MS("Эффекты оружия", "Weapon effects")),  # Photo Guns
    Static(240039, MS("Частицы", "Particles")),  # Photo Dust
    Static(240040, MS("Мягкий свет", "Fill light")),  # Photo Light
    Static(240041, MS("Контровой свет", "Rim light")),  # Photo Rim
    Static(240042, MS("Цвет света", "Light hue")),  # Photo Hue
    Static(240043, MS("Направление", "Direction")),  # Photo Angle
    Static(240044, MS("Свет от объекта", "Subject lighting")),  # Photo Lock
    Static(240045, MS("Профиль", "Profile")),  # Photo Look
    Static(240046, MS("Сила профиля", "Intensity")),  # Photo Amount
    Static(240047, MS("Экспозиция", "Exposure")),  # Photo Exposure
    Static(240048, MS("Контраст", "Contrast")),  # Photo Contrast
    Static(240049, MS("Насыщенность", "Saturation")),  # Photo Saturation
    Static(240050, MS("Температура", "Temperature")),  # Photo Warmth
    Static(240051, MS("Оттенок", "Tint")),  # Photo Tint
    Static(240052, MS("Тени", "Shadows")),  # Photo Shadows
    Static(240053, MS("Света", "Highlights")),  # Photo Highlights
    Static(240054, MS("Чувствительность", "B&W response")),  # Photo Response
    Static(240055, MS("Сохранить стиль", "Save style")),  # Photo Store
    Static(240056, MS("Загрузить стиль", "Load style")),  # Photo Load
    Static(240057, MS("Свечение", "Bloom")),  # Photo Bloom
    Static(240058, MS("Порог", "Threshold")),  # Photo Threshold
    Static(240059, MS("Виньетка", "Vignette")),  # Photo Vignette
    Static(240060, MS("Центр по X", "Centre X")),  # Photo CentreX
    Static(240061, MS("Центр по Y", "Centre Y")),  # Photo CentreY
    Static(240062, MS("Зерно", "Grain")),  # Photo Grain
    Static(240063, MS("Резкость", "Sharpen")),  # Photo Sharp
    Static(240064, MS("Расхождение RGB", "RGB separation")),  # Photo Fringe
    Static(240065, MS("Формат", "Aspect ratio")),  # Photo Aspect
    Static(240066, MS("Сдвиг по X", "Offset X")),  # Photo OffsetX
    Static(240067, MS("Сдвиг по Y", "Offset Y")),  # Photo OffsetY
    Static(240068, MS("Чёрные полосы", "Black bars")),  # Photo Bars
    Static(240069, MS("Вертикальный рендер", "Portrait render")),  # Photo Portrait
    Static(240070, MS("Направляющие", "Guides")),  # Photo Guide
    Static(240071, MS("Гистограмма", "Histogram")),  # Photo Histogram
    Static(240072, MS("Пересвет", "Clipping")),  # Photo Clip
    Static(240073, MS("Разрешение", "Resolution")),  # Photo Scale
    Static(240074, MS("Сверхвыборка", "Supersampling")),  # Photo AA
    Static(240075, MS("Метаданные", "Metadata")),  # Photo Info
    Static(240076, MS("Название стиля", "Style name")),  # Photo Style
    Static(240077, MS("Стиль недоступен", "Style unavailable")),  # Photo BadStyle
    Static(240078, MS("Стиль сохранён", "Style saved")),  # Photo Stored
    Static(240079, MS("Граница сцены", "Scene boundary")),  # Photo Bound
    Static(240080, MS("Объект недоступен", "Subject unavailable")),  # Photo NoTarget
    Static(240081, MS("ПКМ — поворот   СКМ — сдвиг   Колесо — приближение", "RMB rotate   MMB pan   Wheel dolly")),  # Photo CameraTip
    Static(240082, MS("Исходный цвет", "Original colour")),  # Photo Raw
    Static(240083, MS("Двойной щелчок — сброс • щелчок по числу — ввод", "Double click to reset • click a number to edit")),  # Photo EditTip
    Static(240084, MS("Ctrl + щелчок — сохранить ракурс • щелчок — вернуть", "Ctrl + click to store view • click to recall")),  # Photo SlotTip
    Static(240085, MS("Клавиши", "Keys")),  # Photo Rebind
    Static(240086, MS("Нажмите свободную клавишу", "Press an unused key")),  # Photo Press
    Static(240087, MS("Вперёд", "Forward")),  # Photo Forward
    Static(240088, MS("Назад", "Back")),  # Photo Back
    Static(240089, MS("Влево", "Left")),  # Photo Left
    Static(240090, MS("Вправо", "Right")),  # Photo Right
    Static(240091, MS("Вниз", "Down")),  # Photo Down
    Static(240092, MS("Вверх", "Up")),  # Photo Up
    Static(240093, MS("Крен влево", "Roll left")),  # Photo BankLeft
    Static(240094, MS("Крен вправо", "Roll right")),  # Photo BankRight
    Static(240095, MS("Выровнять", "Level")),  # Photo Level
    Static(240096, MS("Отменить", "Undo")),  # Photo Undo
    Static(240097, MS("Вернуть", "Redo")),  # Photo Redo
    Static(240098, MS("Нажмите на корпус или выберите звёзды для бесконечности", "Pick a hull or click the stars for infinity")),  # Photo FocusTip
    Static(240099, MS("При изменении угла обзора камера меняет дистанцию до цели", "Changing field of view also moves the camera")),  # Photo KeepTip
    Static(240100, MS("Дополнительные пробы сцены требуют остановки времени", "Extra scene samples require paused time")),  # Photo ScaleTip
    Static(240101, MS("Ракурс", "View")),  # Photo Slot
    Static(240102, MS("Запись уже идёт", "Write in progress")),  # Photo Busy
    Static(240103, MS("Настройки", "Settings")),  # Photo Settings
    Static(240104, MS("Введите имя и нажмите Enter", "Enter a name and press Enter")),  # Photo NameTip
    Static(240105, MS("Направляющие и подсказки останутся за кадром", "Guides and hints are excluded from photos")),  # Photo GuideTip
    Static(240106, MS("Пробел — ход времени • точка — один шаг", "Space to advance • period for one step")),  # Photo MotionTip
    Static(240107, MS("Имя сохранённого стиля • стрелки для выбора", "Saved style name • arrows to browse")),  # Photo StyleTip
    Static(240108, MS("Недоступно в этом режиме", "Unavailable in this mode")),  # Photo Unavailable
    Static(240109, MS("Закрыть", "Close")),  # Photo Close
    Static(240110, MS("Пусто", "Empty")),  # Photo Empty
    Static(240111, MS("Сравнить", "Compare")),  # Photo Compare
    Static(240112, MS("Назад", "Previous")),  # Photo Previous
    Static(240113, MS("Далее", "Next")),  # Photo Next
    Static(240114, MS("PNG без интерфейса и указателя", "PNG without interface or pointer")),  # Photo CaptureTip
    Static(240115, MS("Взломать", "Hack")),  # Hacker Hack
    Static(240116, MS("Взлом панели", "Panel hack")),  # Hacker Title
    Static(240117, MS("Совпадения", "Matches")),  # Hacker Progress
    Static(240118, MS("Отклик", "Signal")),  # Hacker Signal
    Static(240119, MS("Последние проверки", "Recent probes")),  # Hacker History
    Static(240120, MS("Выберите клетку", "Select a tile")),  # Hacker Waiting
    Static(240121, MS("Едва заметный", "Very weak")),  # Hacker Weakest
    Static(240122, MS("Слабый", "Weak")),  # Hacker Weak
    Static(240123, MS("Средний", "Moderate")),  # Hacker Medium
    Static(240124, MS("Сильный", "Strong")),  # Hacker Strong
    Static(240125, MS("Очень сильный", "Very strong")),  # Hacker Near
    Static(240126, MS("Совпадение", "Match")),  # Hacker Found
    Static(240127, MS("Чем сильнее сигнал, тем ближе цвет к нужному. Найдите все совпадения.", "The stronger the signal, the closer the color. Find all matches.")),  # Hacker Help
    Static(240128, MS("Найдите остальные клетки того же цвета.", "Find the remaining tiles of the same color.")),  # Hacker Repeat
    Static(240129, MS("Ключ сброшен. Подберите его грузовым лучом.", "Key released. Use your tractor beam to collect it.")),  # Hacker Released
    Static(240130, MS("Ключ уже в трюме. Доступ открыт.", "The key is in your hold. Access granted.")),  # Hacker Unlocked
    Static(240131, MS("Закрыть", "Close")),  # Hacker Close
    Static(240132, MS("Взлом завершён", "Hack complete")),  # Hacker Done
    Static(240133, MS("Доступ открыт", "Access granted")),  # Hacker Access
    Static(240134, MS("Ошибки", "Mistakes")),  # Hacker Mistakes
    Static(240135, MS("Символы вкл.", "Symbols on")),  # Hacker SymbolsOn
    Static(240136, MS("Символы выкл.", "Symbols off")),  # Hacker SymbolsOff
    Static(240137, MS("Показывать на клетках знак и номер цвета", "Show a symbol and color number on each tile")),  # Hacker SymbolsTip
    Static(240138, MS("Чем длиннее шкала,", "A longer bar means")),  # Hacker SignalTip
    Static(240139, MS("тем ближе цвет.", "a closer color.")),  # Hacker ColorTip
    Static(240140, MS("Пять ошибок", "Five mistakes")),  # Hacker Failed
    Static(240141, MS("Меняем код…", "Changing code…")),  # Hacker Restart
    Static(240142, MS("Найдите все клетки", "Find every tile")),  # Hacker SameColor
    Static(240143, MS("этого цвета.", "of this color.")),  # Hacker SameColorEnd
    Static(240144, MS("Последний шанс", "Last chance")),  # Hacker LastChance
    Static(240145, MS("Промах сменит код.", "A miss resets the code.")),  # Hacker NextMiss
    Static(240146, MS('Нажимайте на клетки.', 'Click the tiles.')),  # Hacker Click
    Static(240147, MS('Ищите сигнал со звуком', 'Listen for the word')),  # Hacker Listen
    Static(240148, MS('Каждый сигнал говорит', 'Each signal tells you how')),  # Hacker Distance
    Static(240149, MS('дальность до "Максимального".', 'close you are to "Maximum".')),  # Hacker DistanceEnd
    Static(240150, MS("Найдите все четыре клетки", "Find all four tiles")),  # Hacker Objective
    Static(240151, MS("нужного цвета.", "of the target color.")),  # Hacker ObjectiveEnd
    Static(240152, MS('"Максимальное".', '"Maximum".')),  # Hacker Maximum
    Static(240153, MS('Используйте интерфейс,', 'Use the color bar')),  # Hacker UsePanel
    Static(240154, MS('чтобы добраться до', 'to find the')),  # Hacker Reach
    Static(240155, MS('"Максимального" сигнала', '"Maximum" signal')),  # Hacker MaxSignal
    Static(240156, MS('и найти все клетки', 'and click every tile')),  # Hacker FindTiles
    Static(240157, MS('с этим цветом', 'of that color.')),  # Hacker TargetColor
    Static(240158, MS('Выкл', 'OFF')),  # Hacker Off
    Static(240159, MS('Выберите панель взлома', 'Select the hacking panel')),  # Hacker SelectPanel
    Static(240160, MS('Подлетите со стороны кнопок', 'Move in front of the panel')),  # Hacker Front
    Static(240161, MS('Направьте нос корабля на панель', 'Point your ship at the panel')),  # Hacker Aim
    Static(240162, MS('Остановите корабль', 'Stop your ship')),  # Hacker Stop
    Static(240163, MS('Ключ получен. Доступ открыт.', 'Key received. Access granted.')),  # Hacker Received
    Static(240164, MS('%s  ·  %u / %u м', '%s  ·  %u / %u m')),  # Hacker Approach
    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238494, MS('Форма торгового кольца', 'Trade lane ring shape')),  # TradeLaneShape
    Static(238495, MS('Горизонтальная', 'Horizontal')),  # TradeLaneHorizontal
    Static(238496, MS('Вертикальная', 'Vertical')),  # TradeLaneVertical
    Static(238497, MS('Классическая', 'Classic')),  # TradeLaneClassic
    Static(238498, MS('После перезапуска игры', 'Restart required')),  # TradeLaneRestart
    Static(239489, MS('Для взлёта установите устройство невидимости.', 'You must mount a cloaking device before launch.')),  # LaunchRequiresCloak
    Static(239490, MS('Для взлёта установите магнитный луч.', 'You must mount a tractor beam before launch.')),  # LaunchRequiresTractor

    *CARGO_INTAKE,
    *CARGO_FORMATS,
    # Cargo route contracts
    Static(238441, MS('Бисмарк — Омега-15 — Мангейм', 'Bismarck to Mannheim via Omega-15')),
    Static(238442, MS(
        'Бисмарк → Билефельд → Лейпциг → Матильда → Мангейм\n\nЭкспедиция «Меридиан»\nПока два гарнизона делят снабжение, на «Матильде» заканчивают выемку ниобия. Возьмите на Бисмарке восемь контейнеров. Билефельду оставьте по одному с водой, ширпотребом и снарядами. Лейпцигу сдайте два с ширпотребом, один с водой и один с оружием. Последний контейнер ширпотреба передайте на «Матильду» и заберите восемь контейнеров ниобия для Мангейма.',
        'Bismarck → Bielefeld → Leipzig → Matilda → Mannheim\n\nMeridian Freight\nMatilda is finishing a niobium cut while two garrisons split a supply run. Take eight containers from Bismarck. Leave one each of water, consumer goods and munitions at Bielefeld. Leave two containers of consumer goods, one of water and one of small arms at Leipzig. Deliver the last container of consumer goods to Matilda and collect eight containers of niobium for Mannheim.')),
    Static(238443, MS('Запросить швартовку', 'Request mooring')),
    Static(238444, MS('Отшвартоваться', 'Release moorings')),
    Static(238445, MS('Грузовые контракты', 'Cargo contracts')),
    Static(238446, MS('Получить груз', 'Collect cargo')),
    Static(238447, MS('Сдать груз', 'Deliver cargo')),
    Static(238448, MS('Подлетите к грузовому терминалу на расстояние до 800 м.', 'Approach within 800 m of the cargo terminal.')),
    Static(238449, MS('Швартовка и проверка состава...', 'Mooring and inspecting the train...')),
    Static(238450, MS('Состав пришвартован. Можно вылететь для грузовых операций.', 'Train moored. You may launch to handle cargo.')),
    Static(238451, MS('Грузовая операция разрешена', 'Cargo operation authorized')),
    Static(238452, MS('Грузовая операция сейчас недоступна.', 'Cargo handling is unavailable right now.')),
    Static(239480, MS('Терминал А — выберите транспорт, затем контракт.', 'Terminal A — choose a ship, then a contract.')),
    Static(239481, MS('Выбор транспорта', 'Select transport')),
    Static(239482, MS('Транспорт', 'Transport')),
    Static(239483, MS('Длинный транспорт', 'Large transport')),
    Static(239484, MS('Поезд — %d0 ваг.', 'Train — %d0 cars')),
    Static(239485, MS('Мест для контейнеров — %d0', 'Container slots — %d0')),
    Static(239486, MS('Груз крепится под корпусом. После подтверждения откроются подходящие контракты. Чтобы сменить транспорт, верните его пустым к пункту выдачи и завершите текущий рейс.',
                      'Cargo mounts under the hull. Confirm to see contracts that fit. To change ships, finish your current job and return the empty transport to the pickup point.')),
    Static(239487, MS('По два контейнера на вагон. После подтверждения откроются подходящие контракты. Для обмена завершите рейс и верните локомотив со всеми пустыми вагонами к пункту выдачи.',
                      'Each car carries two containers. Confirm to see contracts that fit. To change trains, finish your job and return the locomotive and all empty cars to the pickup point.')),
    Static(239488, MS('Не удалось выдать транспорт.', 'Unable to issue this transport.')),
    Static(239500, MS('Поиск…', 'Search…')),
    Static(239501, MS('Дальность', 'Distance')),
    Static(239502, MS('В системе', 'Local')),
    Static(239503, MS('1 переход', '1 jump')),
    Static(239504, MS('2–3 перехода', '2–3 jumps')),
    Static(239505, MS('4+ перехода', '4+ jumps')),
    Static(239506, MS('Все грузы', 'All cargo')),
    Static(239507, MS('Все рейсы', 'All jobs')),
    Static(239508, MS('Полный трюм', 'Full load')),
    Static(239509, MS('4+ остановки', '4+ stops')),
    Static(239510, MS('Сортировка', 'Sort by')),
    Static(239511, MS('Ближе', 'Nearest first')),
    Static(239512, MS('Выше оплата', 'Highest pay')),
    Static(239513, MS('Больше груза', 'Largest load')),
    Static(239514, MS('Меньше точек', 'Fewest stops')),
    Static(239515, MS('Заказов по этим условиям нет. Измените фильтры или очистите поиск.', 'No jobs match. Change the filters or clear your search.')),
    Static(239516, MS('Сбросить фильтры', 'Reset filters')),
    Static(239517, MS('Переходов %d0 · точек %d1', 'Jumps %d0 · stops %d1')),
    Static(239518, MS('Оплата за точку', 'Pay per stop')),
    Static(239519, MS('Поиск по товару, станции или компании', 'Search cargo, stations or companies')),
    Static(239520, MS('Снабжение', 'Supplies')),
    Static(239521, MS('Руда', 'Ore')),
    Static(239522, MS('Газ', 'Gas')),
    Static(239523, MS('Энергия', 'Power')),
    Static(239524, MS('Роскошь', 'Luxury')),
    Static(239525, MS('Производство', 'Industry')),
    Static(239526, MS('Прямая доставка', 'Direct delivery')),
    Static(239527, MS('Развозка', 'Multiple drops')),
    Static(239528, MS('Сбор партий', 'Collection run')),
    Static(239529, MS('С догрузкой', 'Reload en route')),
    Static(239530, MS('Для цеха', 'Factory run')),
    Static(239531, MS('×', '×')),
    Static(239532, MS('С возвратом', 'Return trip')),
    Static(238453, MS('Контейнеров осталось: %u', 'Containers remaining: %u')),
    Static(238454, MS('Принять контракт', 'Accept contract')),
    Static(238455, MS('Закрыть', 'Close')),
    Static(238456, MS('Следуйте к отмеченной точке маршрута.', 'Proceed to the marked stop.')),
    Static(238457, MS('Грузовой маршрут завершён. Оплата получена.', 'Cargo route complete. Payment received.')),
    Static(238458, MS('Грузовой контракт провален', 'Cargo contract failed')),
    Static(238459, MS('Не удалось восстановить грузовой контракт. Проверьте конфигурацию маршрута и загрузите исходное сохранение.', 'Unable to restore the cargo contract. Check the route configuration and reload the original save.')),
    Static(238460, MS('Грузовой терминал', 'Cargo terminal')),
    Static(238461, MS('Вылет для грузовых работ', 'Launch for cargo handling')),
    Static(238462, MS('Грузовой терминал Бисмарка', 'Bismarck cargo terminal')),
    Static(238463, MS('Грузовой терминал Билефельда', 'Bielefeld cargo terminal')),
    Static(238464, MS('Грузовой терминал Лейпцига', 'Leipzig cargo terminal')),
    Static(238465, MS('Рудокоп Матильда', 'Matilda miner')),
    Static(238466, MS('Грузовой терминал Мангейма', 'Mannheim cargo terminal')),
    Static(238467, MS('Оплата: %u кредитов', 'Payment: %u credits')),
    Static(238468, MS('Точка швартовки', 'Mooring position')),
    Static(238469, MS('Грузовые вагоны', 'Cargo wagons')),
    Static(238470, MS('Подлетите ближе к транспорту для посадки.', 'Move closer to the transport to board.')),
    Static(238471, MS('Сейчас невозможно сесть в выбранный транспорт.', 'Cannot board the transport right now.')),
    Static(238472, MS('Бисмарк — Бремен', 'Bismarck to Bremen')),
    Static(238473, MS(
        'Бисмарк → Бремен\n\nТорговый дом «Кильватер»\nПеред выходом каравана на Бремене пополняют питьевые баки. Вахтенные попросили заодно захватить их покупки. Заберите по контейнеру воды и ширпотреба на терминале A Бисмарка и сдайте оба на Бремене.',
        'Bismarck → Bremen\n\nFairwake Trading\nA convoy is topping up its drinking tanks at Bremen. Its crews asked us to bring their shopping along. Collect one container each of water and consumer goods at Bismarck terminal A and deliver both to Bremen.')),
    Static(238474, MS('Грузовой терминал Бремена', 'Bremen cargo terminal')),
    Static(238475, MS('Через Матильду на Билефельд', 'Bielefeld via Matilda')),
    Static(238476, MS(
        'Бисмарк → Матильда → Билефельд\n\nАртель «Попутчик»\nСменщики на «Матильде» заказали всё, от бритв до кофейных фильтров. Передайте им один контейнер ширпотреба с Бисмарка. Займите оба крепления двумя контейнерами ниобия для Билефельда.',
        'Bismarck → Matilda → Bielefeld\n\nWayfarer Co-operative\nThe Matilda crew ordered everything from razors to coffee filters. Bring them one container of consumer goods from Bismarck. Fill both mounts with niobium for Bielefeld.')),
    Static(238477, MS('Через Эбербах на Фрипорт 3', 'Freeport 3 via Eberbach')),
    Static(238478, MS(
        'Бисмарк → Эбербах → Фрипорт 3\n\n'
        'С терминала А Бисмарка доставьте один контейнер газодобытчику «Эбербах» в Сигме-13. Путь проходит через Сигму-8 и Берлин.\n\n'
        'Заберите у «Эбербаха» два контейнера и доставьте их на Фрипорт 3 в Сигме-13.',
        'Bismarck → Eberbach → Freeport 3\n\n'
        'Take one container from Bismarck Terminal A to the Eberbach gas miner in Sigma-13. Travel via Sigma-8 and Berlin.\n\n'
        'Collect two containers from Eberbach and deliver them to Freeport 3 in Sigma-13.')),
    Static(238479, MS('Газодобытчик Эбербах', 'Gas Miner Eberbach')),
    Static(238480, MS('Фрипорт 3', 'Freeport 3')),
    Static(238481, MS('Через Вадерн на Бремен', 'Bremen via Wadern')),
    Static(238482, MS(
        'Бисмарк → Вадерн → Бремен\n\nВезерские склады\nНа Вадерне доливают воду в контур охлаждения печи. Привезите два контейнера воды с Бисмарка. Заберите два контейнера металлолома и довезите их до Бремена.',
        'Bismarck → Wadern → Bremen\n\nWeser Warehouses\nWadern is refilling the furnace cooling loop. Bring two containers of water from Bismarck, then take two containers of scrap to Bremen.')),
    Static(238483, MS('База Вадерн', 'Wadern Base')),
    Static(238484, MS('Через Марпинген на Мюнстер', 'Münster via Marpingen')),
    Static(238485, MS(
        'Бисмарк → Марпинген → Мюнстер\n\nТорговый дом «Кильватер»\nУ Мюнстера готова новая оптическая скамья. На Марпингене для неё отложили стекло и сплав. Сначала привезите с Бисмарка детали плавильной установки и ширпотреб. В обе стороны идёт по одному контейнеру каждого товара.',
        'Bismarck → Marpingen → Münster\n\nFairwake Trading\nMuenster has a new optical bench. Marpingen set aside glass and alloy for it. First deliver smelter parts and consumer goods from Bismarck. Carry one container of each item on each leg.')),
    Static(238486, MS('\u0411\u0430\u0437\u0430 \u041c\u0430\u0440\u043f\u0438\u043d\u0433\u0435\u043d', 'Marpingen Base')),
    Static(238487, MS('\u0421\u0442\u0430\u043d\u0446\u0438\u044f \u041c\u044e\u043d\u0441\u0442\u0435\u0440', 'M\u00fcnster Research Station')),

    Static(239464, MS('Через Тюбинген в Баден-Баден', 'Baden-Baden via Tübingen')),
    Static(239465, MS(
        'Бисмарк → Тюбинген → Баден-Баден\n\nКорпорация «Интерспейс»\nСолнечные батареи Тюбингена ждут ремонта. Привезите с Бисмарка три контейнера деталей. Со станции заберите три контейнера заряженных генераторов и отправляйтесь на Баден-Баден.',
        'Bismarck → Tübingen → Baden-Baden\n\nInterspace Corporation\nThe Tuebingen arrays are due for repairs. Bring three containers of parts from Bismarck. Collect three containers of charged power cells at the plant and take them to Baden-Baden.')),
    Static(239466, MS('Солнечный генератор Тюбинген', 'Tübingen Solar Plant')),
    Static(239467, MS('Грузовой терминал Баден-Бадена', 'Baden-Baden Cargo Terminal')),

    Static(238440, MS('Свободный лимит этой операции исчерпан', 'No allowance remains for this operation')),  # CargoLoading
    Static(238439, MS('Грузовые операции сейчас недоступны', 'Cargo operations are currently unavailable')),  # CargoLoading
    Static(238438, MS('Подлетите ближе для запроса грузовых операций', 'Move closer to request cargo operations')),  # CargoLoading
    Static(238437, MS('%ls: осталось %u, принимается %u', '%ls: remaining %u, receiving %u')),  # CargoLoading
    Static(238436, MS('Можно снять контейнеров: %u', 'Containers available to remove: %u')),  # CargoLoading
    Static(238435, MS('Разгрузка разрешена', 'Unloading authorized')),  # CargoLoading
    Static(238434, MS('Погрузка разрешена', 'Loading authorized')),  # CargoLoading
    Static(238433, MS('Запросить разгрузку', 'Request unloading')),  # CargoLoading
    Static(238432, MS('Запросить погрузку', 'Request loading')),  # CargoLoading
    Static(238431, MS('Выберите майнер и нажмите «Связь», чтобы запросить грузовые операции', 'Select the miner and press Hail to request cargo operations')),  # CargoLoading
    Static(238430, MS('Этот контейнер не соответствует оставшейся заявке', 'This container does not match the remaining order')),  # CargoLoading
    Static(238429, MS('Груз принят. Доставлено контейнеров: %u', 'Cargo received. Containers delivered: %u')),  # CargoLoading
    Static(238428, MS('Контейнер принят. Перемещение внутрь майнера', 'Container captured. Moving inside the miner')),  # CargoLoading
    # Manual cargo loading and playable transports. MS(Russian, English).
    Static(238417, MS('Покинуть транспорт', 'Leave transport')),  # CargoLoadingLeave
    Static(238418, MS('Вернуться на личный корабль? Транспорт останется на месте вместе с контейнерами. Можно снова сесть в него.', 'Return to your own ship? The transport and its containers will remain here. You can board it again.')),  # CargoLoadingConfirmLeave
    Static(238419, MS('Удерживайте луч у контейнера: отцепление', 'Hold the beam at the container: releasing clamps')),  # CargoLoadingReleasing
    Static(238420, MS('Контейнер отцеплён', 'Container released')),  # CargoLoading
    Static(238421, MS('Снизьте скорость груза', 'Slow down the container')),  # CargoLoadingSlowDown
    Static(238422, MS('Груз принят. Автоматическая установка', 'Container accepted. Automatic installation')),  # CargoLoadingAligning
    Static(238423, MS('Контейнер закреплён (%u/%u)', 'Container secured (%u/%u)')),  # CargoLoadingMounted
    Static(238424, MS('Установка отменена', 'Installation cancelled')),  # CargoLoadingCancelled
    Static(238425, MS('Не удалось создать погрузочный стенд', 'Could not create the loading test stand')),  # CargoLoadingFailed
    Static(238426, MS('Грузовой стенд под майнером. Разгрузка разрешена', 'Loading stand below the miner. Unloading permitted')),  # CargoLoadingReadyAtSource
    Static(238427, MS('Погрузочный стенд и свободные контейнеры готовы', 'Loading stand and loose containers are ready')),  # CargoLoadingReady

    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238416, MS('Спецоборудование', 'Special equipment')),  # SpecialEquipment
    Static(238398, MS('Сложить крылья', 'Fold wings')),  # PreviewWingsFolded
    Static(238399, MS('Разложить крылья', 'Extend wings')),  # PreviewWingsExtended
    Static(238488, MS('Магнит', 'Tractor magnet')),  # TractorMagnetKey
    Static(238489, MS('Включить магнит. Повторное нажатие выключает магнит и отпускает груз.', 'Turn on the tractor magnet. Press again to switch it off and release the cargo.')),  # TractorMagnetKeyInfo

    Static(239300, MS('Покинуть локомотив?', 'Leave the locomotive?')),  # TrainCourier evac_title
    Static(239301, MS('<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TEXT>Вы вернётесь на свой корабль. Локомотив и груз останутся здесь.</TEXT><PARA/><PARA/><TEXT>У вас будет 60 секунд на возвращение. Срок доставки продолжит идти. Если локомотив будет потерян или вы не вернётесь вовремя, миссия завершится провалом, а локомотив и груз станут недоступны.</TEXT><PARA/><PARA/><TEXT>Работодатель: %F0. За локомотив: %!0. За недоставленный груз: %!1. Всего: %!2. За просрочку отдельно: %!3, один раз. Связанные фракции отреагируют согласно своим отношениям с работодателем.</TEXT><PARA/><PARA/><TEXT>При критическом повреждении спасение включается автоматически, после чего локомотив самоуничтожается. Вернуться в него уже нельзя.</TEXT><PARA/><PARA/><TEXT>Точно хотите эвакуироваться?</TEXT><PARA/><PARA/><POP/></RDL>', '<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TEXT>You will return to your own ship. The locomotive and cargo will remain here.</TEXT><PARA/><PARA/><TEXT>You have 60 seconds to return aboard. The delivery deadline keeps running. If the locomotive is lost or you fail to return in time, the mission fails and the locomotive and cargo become unavailable.</TEXT><PARA/><PARA/><TEXT>Employer: %F0. Locomotive loss: %!0. Undelivered cargo: %!1. Total: %!2. A separate late-delivery penalty of %!3 applies once. Related factions react according to their ties to your employer.</TEXT><PARA/><PARA/><TEXT>Critical hull damage triggers automatic evacuation, followed by locomotive self-destruction. There is no return in that case.</TEXT><PARA/><PARA/><TEXT>Are you sure you want to evacuate?</TEXT><PARA/><PARA/><POP/></RDL>')),  # TrainCourier evac_confirm_loaded
    Static(239302, MS('<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TEXT>Вы вернётесь на свой корабль. У вас будет 60 секунд на возвращение в локомотив.</TEXT><PARA/><PARA/><TEXT>Если локомотив будет потерян или вы не вернётесь вовремя, миссия завершится провалом, а локомотив станет недоступен.</TEXT><PARA/><PARA/><TEXT>Работодатель: %F0. Потеря локомотива: %!0. Недоставленного груза сейчас нет. Связанные фракции также отреагируют.</TEXT><PARA/><PARA/><TEXT>Критическое повреждение вызывает автоматическое спасение и самоуничтожение локомотива без возможности возвращения.</TEXT><PARA/><PARA/><TEXT>Точно хотите эвакуироваться?</TEXT><PARA/><PARA/><POP/></RDL>', '<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TEXT>You will return to your own ship. You have 60 seconds to return aboard the locomotive.</TEXT><PARA/><PARA/><TEXT>If the locomotive is lost or you fail to return in time, the mission fails and the locomotive becomes unavailable.</TEXT><PARA/><PARA/><TEXT>Employer: %F0. Locomotive loss: %!0. You have no undelivered cargo. Related factions will also react.</TEXT><PARA/><PARA/><TEXT>Critical hull damage triggers automatic rescue and locomotive self-destruction, with no opportunity to return.</TEXT><PARA/><PARA/><TEXT>Are you sure you want to evacuate?</TEXT><PARA/><PARA/><POP/></RDL>')),  # TrainCourier evac_confirm_empty
    Static(239303, MS('Вернитесь на локомотив: выберите его и выполните стыковку до истечения минуты.', 'Return to the locomotive: select it and complete docking before the minute expires.')),  # TrainCourier evac_return_objective
    Static(239304, MS('Вернуться на локомотив', 'Return aboard in')),  # TrainCourier evac_return_timer
    Static(239305, MS('Работодатель: %F0', 'Employer: %F0')),  # TrainCourier evac_employer
    Static(239306, MS('%F0: %!0 — %s0', '%F0: %!0 — %s0')),  # TrainCourier evac_reputation
    Static(239307, MS('Груз доставлен.', 'Cargo delivered.')),  # TrainCourier evac_delivered
    Static(239308, MS('Срок доставки истёк. Груз всё ещё ждут.', 'The delivery deadline has passed. The cargo is still required.')),  # TrainCourier evac_late
    Static(239309, MS('Недоставленный груз утрачен.', 'Undelivered cargo lost.')),  # TrainCourier evac_cargo_lost
    Static(239310, MS('Локомотив потерян.', 'Locomotive lost.')),  # TrainCourier evac_locomotive_lost
    Static(239311, MS('Вы на своём корабле. На возвращение в локомотив — 60 секунд.', 'You are aboard your own ship. You have 60 seconds to return to the locomotive.')),  # TrainCourier evac_evacuated
    Static(239312, MS('На возвращение осталось 30 секунд. Завершите стыковку вовремя.', '30 seconds to return. Complete docking before time runs out.')),  # TrainCourier evac_warning30
    Static(239313, MS('Осталось 10 секунд! После истечения срока доступ к локомотиву закроется.', '10 seconds left! Locomotive access closes when time expires.')),  # TrainCourier evac_warning10
    Static(239314, MS('Управление локомотивом восстановлено. Повреждения сохранены.', 'Locomotive control restored. Existing damage remains.')),  # TrainCourier evac_returned
    Static(239315, MS('Время вышло. Локомотив и груз списаны. Доступ закрыт, миссия провалена.', 'Time expired. Locomotive and cargo written off. Access closed; mission failed.')),  # TrainCourier evac_timeout_loaded
    Static(239316, MS('Время вышло. Локомотив списан. Доступ закрыт, миссия провалена.', 'Time expired. Locomotive written off. Access closed; mission failed.')),  # TrainCourier evac_timeout_empty
    Static(239317, MS('Критическое повреждение корпуса! Автоматическая эвакуация.', 'Critical hull damage! Automatic evacuation.')),  # TrainCourier evac_critical
    Static(239318, MS('Вы спасены. Локомотив уничтожен, груз утрачен. Миссия провалена.', 'You are safe. Locomotive destroyed and cargo lost. Mission failed.')),  # TrainCourier evac_battle_loaded
    Static(239319, MS('Вы спасены. Локомотив уничтожен. Миссия провалена.', 'You are safe. Locomotive destroyed. Mission failed.')),  # TrainCourier evac_battle_empty
    Static(239320, MS('Этот локомотив списан. Возвращение невозможно.', 'This locomotive has been written off. Return is unavailable.')),  # TrainCourier evac_access_denied
    Static(239321, MS('Пересадка не завершена. Вы остаётесь в локомотиве; минута не началась.', 'Transfer did not complete. You remain aboard the locomotive; the return timer has not started.')),  # TrainCourier evac_exit_failed
    Static(239322, MS('Готовится безопасный выход.', 'Preparing a safe exit.')),  # TrainCourier evac_waiting
    Static(239323, MS('Просроченный груз принят и оплачен. Репутационный штраф остаётся.', 'Late cargo accepted and paid. The reputation penalty remains.')),  # TrainCourier evac_late_delivered
    Static(239324, MS('Эвакуация отменена.', 'Evacuation cancelled.')),  # TrainCourier evac_cancel
    Static(239325, MS('Возвращение не завершено. Таймер продолжает идти.', 'Return did not complete. The timer is still running.')),  # TrainCourier evac_return_failed
    Static(239326, MS('%s0%d0.%d1%d2%d3%d4', '%s0%d0.%d1%d2%d3%d4')),  # TrainCourier evac_rate
    Static(239327, MS('+', '+')),  # TrainCourier evac_plus
    Static(239328, MS('−', '−')),  # TrainCourier evac_minus
    Static(239329, MS('<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TEXT>Работодатель: %F0. Репутация: просрочка %!1; груз утрачен %!2; локомотив потерян %!3. Бонуса за доставку нет. Связанные фракции реагируют через отношения с работодателем. Добровольная эвакуация: 60 секунд на возвращение. Критический корпус: спасение и самоуничтожение.</TEXT><PARA/><PARA/><TRA bold="true"/><TEXT>Груз: </TEXT><TRA bold="false"/><TEXT>%s0</TEXT><PARA/><TRA bold="true"/><TEXT>Отправитель: </TEXT><TRA bold="false"/><TEXT>%s1</TEXT><PARA/><TRA bold="true"/><TEXT>Получатель: </TEXT><TRA bold="false"/><TEXT>%s2</TEXT><PARA/><TRA bold="true"/><TEXT>Целевая система: </TEXT><TRA bold="false"/><TEXT>%s3</TEXT><PARA/><PARA/><TEXT>%!0</TEXT><PARA/><PARA/><TRA bold="true"/><TEXT>Состав: </TEXT><TRA bold="false"/><TEXT>%d0 вагонов · %d1 ед. груза</TEXT><PARA/><TRA bold="true"/><TEXT>Маршрут: </TEXT><TRA bold="false"/><TEXT>%d2 участков</TEXT><PARA/><TRA bold="true"/><TEXT>Награда: </TEXT><TRA bold="false"/><TEXT>%d3 кр.</TEXT><PARA/><TRA bold="true"/><TEXT>Утрачено контейнеров: </TEXT><TRA bold="false"/><TEXT>%d5</TEXT><PARA/><TRA bold="true"/><TEXT>К выплате: </TEXT><TRA bold="false"/><TEXT>%d6 кр.</TEXT><PARA/><TRA bold="true"/><TEXT>Удержание за контейнер: </TEXT><TRA bold="false"/><TEXT>%d4 кр., суммарно не больше награды</TEXT><PARA/><TRA bold="true"/><TEXT>Ожидаемое время: </TEXT><TRA bold="false"/><TEXT>%d7 мин.</TEXT><PARA/><TRA bold="true"/><TEXT>Открытый максимум: </TEXT><TRA bold="false"/><TEXT>%d8 вагонов · %d9 ед. груза</TEXT><PARA/><PARA/><TEXT>Таймер запускается при первом сцеплении. Опоздание не отменяет заказ и не уменьшает оплату.</TEXT><PARA/><PARA/><TEXT>Подцепите состав у отправителя, доставьте груз получателю и отцепите вагоны в отмеченной точке.</TEXT><POP/></RDL>', '<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TEXT>Employer: %F0. Reputation: late delivery %!1; cargo lost %!2; locomotive lost %!3. No delivery reputation bonus. Related factions react through their ties to your employer. Voluntary evacuation allows 60 seconds to return. Critical hull damage triggers rescue and self-destruction.</TEXT><PARA/><PARA/><TRA bold="true"/><TEXT>Cargo: </TEXT><TRA bold="false"/><TEXT>%s0</TEXT><PARA/><TRA bold="true"/><TEXT>Shipper: </TEXT><TRA bold="false"/><TEXT>%s1</TEXT><PARA/><TRA bold="true"/><TEXT>Receiver: </TEXT><TRA bold="false"/><TEXT>%s2</TEXT><PARA/><TRA bold="true"/><TEXT>Destination system: </TEXT><TRA bold="false"/><TEXT>%s3</TEXT><PARA/><PARA/><TEXT>%!0</TEXT><PARA/><PARA/><TRA bold="true"/><TEXT>Train: </TEXT><TRA bold="false"/><TEXT>%d0 wagons · %d1 cargo units</TEXT><PARA/><TRA bold="true"/><TEXT>Route: </TEXT><TRA bold="false"/><TEXT>%d2 legs</TEXT><PARA/><TRA bold="true"/><TEXT>Reward: </TEXT><TRA bold="false"/><TEXT>%d3 credits</TEXT><PARA/><TRA bold="true"/><TEXT>Containers lost: </TEXT><TRA bold="false"/><TEXT>%d5</TEXT><PARA/><TRA bold="true"/><TEXT>Payment due: </TEXT><TRA bold="false"/><TEXT>%d6 credits</TEXT><PARA/><TRA bold="true"/><TEXT>Deduction per container: </TEXT><TRA bold="false"/><TEXT>%d4 credits, total capped at the reward</TEXT><PARA/><TRA bold="true"/><TEXT>Expected in: </TEXT><TRA bold="false"/><TEXT>%d7 minutes</TEXT><PARA/><TRA bold="true"/><TEXT>Unlocked capacity: </TEXT><TRA bold="false"/><TEXT>%d8 wagons · %d9 cargo units</TEXT><PARA/><PARA/><TEXT>The timer starts when you first couple the train. Late arrival does not cancel the order or reduce payment.</TEXT><PARA/><PARA/><TEXT>Collect the train at the shipper, deliver the cargo to the receiver, and uncouple at the marked point.</TEXT><POP/></RDL>')),  # TrainCourier evac_order_employer
    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238414, MS('Качество торговых путей', 'Trade lane quality')),  # GraphicsTradeLane
    Static(238415, MS('Качество гиперпрыжка', 'Hyperspace quality')),  # GraphicsHyperspace
    Static(238490, MS('Субтитры в катсценах', 'Cutscene subtitles')),  # CutsceneSubtitles
    Static(238491, MS('Субтитры в космосе', 'Space subtitles')),  # SpaceSubtitles
    Static(238492, MS('Под портретом', 'Below portrait')),  # SubtitlesBelowPortrait
    Static(238493, MS('Над радаром', 'Above radar')),  # SubtitlesAboveRadar
    Static(238300, MS('Размер шрифта', 'Font size')),  # SubtitleSize
    Static(238301, MS('Начертание', 'Font style')),  # SubtitleFont
    Static(238302, MS('Цвет шрифта', 'Font color')),  # SubtitleColor
    Static(238303, MS('Квадратное', 'Square')),  # SubtitleSquare
    Static(238304, MS('Гладкое', 'Smooth')),  # SubtitleSmooth
    Static(238305, MS('Белый', 'White')),  # SubtitleWhite
    Static(238306, MS('Голубой', 'Light blue')),  # SubtitleBlue
    Static(238307, MS('Жёлтый', 'Yellow')),  # SubtitleYellow
    Static(238308, MS('Зелёный', 'Green')),  # SubtitleGreen
    Static(238309, MS('Розовый', 'Pink')),  # SubtitlePink
    Static(238310, MS('Субтитры', 'Subtitles')),  # SubtitlesTab
    Static(238311, MS('Прозрачность', 'Transparency')),  # SubtitleTransparency
    Static(238312, MS('Пример субтитров в катсцене', 'Sample cutscene subtitles')),  # CutscenePreview
    Static(238313, MS('Пример субтитров в космосе', 'Sample subtitles in space')),  # SpacePreview
    # The field combines this word in the interface and text languages. List entries stay fixed.
    Static(238314, MS('Язык', 'Language')),  # TextLanguage
    Static(238315, MS('Язык игры / Game language', 'Язык игры / Game language')),  # SubtitleGameLanguage
    Static(238316, MS('Русский / Russian', 'Russian / Русский')),  # SubtitleRussian
    Static(238317, MS('Английский / English', 'English / Английский')),  # SubtitleEnglish
    Static(238318, MS('Немецкий / Deutsch', 'German / Deutsch')),  # SubtitleGerman
    Static(238319, MS('Французский / Français', 'French / Français')),  # SubtitleFrench
    Static(238320, MS('Китайский / 简体中文', 'Chinese / 简体中文')),  # SubtitleChinese
    Static(238321, MS('Болгарский / Български', 'Bulgarian / Български')),  # SubtitleBulgarian

    # The preview follows the subtitle language even when the interface uses another language.
    Static(238322, MS('Пример субтитров в катсцене', 'Пример субтитров в катсцене')),  # CutscenePreviewRussian
    Static(238323, MS('Пример субтитров в космосе', 'Пример субтитров в космосе')),  # SpacePreviewRussian
    Static(238324, MS('Sample cutscene subtitles', 'Sample cutscene subtitles')),  # CutscenePreviewEnglish
    Static(238325, MS('Sample subtitles in space', 'Sample subtitles in space')),  # SpacePreviewEnglish
    Static(238326, MS('Beispiel für Untertitel in Zwischensequenzen', 'Beispiel für Untertitel in Zwischensequenzen')),  # CutscenePreviewGerman
    Static(238327, MS('Beispiel für Untertitel im All', 'Beispiel für Untertitel im All')),  # SpacePreviewGerman
    Static(238328, MS('Exemple de sous-titres de cinématique', 'Exemple de sous-titres de cinématique')),  # CutscenePreviewFrench
    Static(238329, MS('Exemple de sous-titres dans l’espace', 'Exemple de sous-titres dans l’espace')),  # SpacePreviewFrench
    Static(238330, MS('过场动画字幕示例', '过场动画字幕示例')),  # CutscenePreviewChinese
    Static(238331, MS('太空对话字幕示例', '太空对话字幕示例')),  # SpacePreviewChinese
    Static(238332, MS('Примерни субтитри в кинематична сцена', 'Примерни субтитри в кинематична сцена')),  # CutscenePreviewBulgarian
    Static(238333, MS('Примерни субтитри в космоса', 'Примерни субтитри в космоса')),  # SpacePreviewBulgarian
    Static(238334, MS('Польский / Polski', 'Polish / Polski')),  # SubtitlePolish
    Static(238335, MS('Чешский / Čeština', 'Czech / Čeština')),  # SubtitleCzech
    Static(238336, MS('Испанский / Español (España)', 'Spanish / Español (España)')),  # SubtitleSpanishSpain
    Static(238337, MS('Przykładowe napisy w przerywniku filmowym', 'Przykładowe napisy w przerywniku filmowym')),  # CutscenePreviewPolish
    Static(238338, MS('Przykładowe napisy w kosmosie', 'Przykładowe napisy w kosmosie')),  # SpacePreviewPolish
    Static(238339, MS('Ukázka titulků ve filmové scéně', 'Ukázka titulků ve filmové scéně')),  # CutscenePreviewCzech
    Static(238340, MS('Ukázka titulků ve vesmíru', 'Ukázka titulků ve vesmíru')),  # SpacePreviewCzech
    Static(238341, MS('Ejemplo de subtítulos en una cinemática', 'Ejemplo de subtítulos en una cinemática')),  # CutscenePreviewSpanishSpain
    Static(238342, MS('Ejemplo de subtítulos en el espacio', 'Ejemplo de subtítulos en el espacio')),  # SpacePreviewSpanishSpain
    Static(238343, MS('Танцевать', 'Dance')),  # BaseEmoteDance
    Static(238344, MS('Отдать честь', 'Salute')),  # BaseEmoteSalute
    Static(238345, MS('Пьяная походка', 'Drunken walk')),  # BaseEmoteStagger
    Static(238346, MS('Скрестить руки', 'Cross arms')),  # BaseEmoteCrossArms
    Static(238347, MS('Поднять руки', 'Raise hands')),  # BaseEmoteRaiseHands
    Static(238348, MS('Японский / 日本語', 'Japanese / 日本語')),  # SubtitleJapanese
    Static(238349, MS('Корейский / 한국어', 'Korean / 한국어')),  # SubtitleKorean
    Static(238350, MS('Португальский / Português (Brasil)', 'Portuguese / Português (Brasil)')),  # SubtitlePortugueseBrazil
    Static(238351, MS('\u200eПерсидский / فارسی', '\u200ePersian / فارسی')),  # SubtitlePersian
    Static(238352, MS('\u200eАрабский / العربية', '\u200eArabic / العربية')),  # SubtitleArabic
    Static(238353, MS('ムービーの字幕例', 'ムービーの字幕例')),  # CutscenePreviewJapanese
    Static(238354, MS('宇宙での字幕例', '宇宙での字幕例')),  # SpacePreviewJapanese
    Static(238355, MS('컷신 자막 예시', '컷신 자막 예시')),  # CutscenePreviewKorean
    Static(238356, MS('우주 대화 자막 예시', '우주 대화 자막 예시')),  # SpacePreviewKorean
    Static(238357, MS('Exemplo de legenda em cena', 'Exemplo de legenda em cena')),  # CutscenePreviewPortugueseBrazil
    Static(238358, MS('Exemplo de legenda no espaço', 'Exemplo de legenda no espaço')),  # SpacePreviewPortugueseBrazil
    Static(238359, MS('نمونهٔ زیرنویس میان\u200cپرده', 'نمونهٔ زیرنویس میان\u200cپرده')),  # CutscenePreviewPersian
    Static(238360, MS('نمونهٔ زیرنویس در فضا', 'نمونهٔ زیرنویس در فضا')),  # SpacePreviewPersian
    Static(238361, MS('مثال لترجمة مشهد سينمائي', 'مثال لترجمة مشهد سينمائي')),  # CutscenePreviewArabic
    Static(238362, MS('مثال للترجمة في الفضاء', 'مثال للترجمة في الفضاء')),  # SpacePreviewArabic
    Static(238363, MS('Венгерский / Magyar', 'Hungarian / Magyar')),  # SubtitleHungarian
    Static(238364, MS('Példafelirat az átvezető jelenetben', 'Példafelirat az átvezető jelenetben')),  # CutscenePreviewHungarian
    Static(238365, MS('Példafelirat az űrben', 'Példafelirat az űrben')),  # SpacePreviewHungarian
    Static(238366, MS('Турецкий / Türkçe', 'Turkish / Türkçe')),  # SubtitleTurkish
    Static(238367, MS('Ara sahne için örnek altyazı', 'Ara sahne için örnek altyazı')),  # CutscenePreviewTurkish
    Static(238368, MS('Uzayda örnek altyazı', 'Uzayda örnek altyazı')),  # SpacePreviewTurkish

    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238413, MS('Выкл всё', 'All off')),  # GraphicsAllOff

    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238411, MS('Стандартное', 'Standard')),  # GraphicsStandard
    Static(238412, MS('Дополнительно', 'Additional')),  # GraphicsAdditional
    Static(238406, MS('Улучшенная графика', 'Enhanced graphics')),  # GraphicsImageTab
    Static(238407, MS('Стандартная графика', 'Standard graphics')),  # GraphicsDisplayTab

    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238410, MS('Качество интерьеров', 'Interior quality')),  # GraphicsInteriors

    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238408, MS('Свет от оружия', 'Weapon lights')),  # GraphicsWeaponLights
    Static(238389, MS('Объёмные щиты', 'Volumetric shields')),  # GraphicsVolumetricShields
    Static(238386, MS('Цвет трассеров', 'Contrail color')),  # GraphicsContrailColor
    Static(238387, MS('Стандартный', 'Standard')),  # ContrailStandard
    Static(238388, MS('В цвет двигателя', 'Match engine')),  # ContrailEngine
    Static(238385, MS('HDR (Windows)', 'HDR (Windows)')),  # GraphicsHdr
    Static(238384, MS('DLSS 5 для интерьеров. Рекомендуется RTX 5070 Ti или выше. Для включения перезапустите игру.', 'DLSS 5 for interiors. RTX 5070 Ti or better recommended. Restart to enable.')),  # DlssRecommendation
    Static(238383, MS('Для DLSS 5 нужна GeForce RTX 50-й серии.', 'DLSS 5 requires a GeForce RTX 50 series GPU.')),  # DlssGpu
    Static(238382, MS('Для DLSS 5 нужен драйвер NVIDIA 616.64 или новее.', 'DLSS 5 requires NVIDIA driver 616.64 or later.')),  # DlssDriver
    Static(238379, MS('Отсутствуют файлы DLSS 5.', 'DLSS 5 files are missing.')),  # DlssFiles
    Static(238378, MS('Параллакс заднего фона', 'Background parallax')),  # GraphicsBackgroundParallax
    Static(238395, MS('Астероидные поля', 'Asteroid fields')),  # GraphicsAsteroidFields
    Static(238396, MS('Минимальное', 'Minimum')),  # GraphicsMinimum
    Static(238397, MS('Ультра', 'Ultra')),  # GraphicsUltra
    Static(238409, MS('Качество аномалий', 'Anomaly quality')),  # GraphicsAnomalies

    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238400, MS('Цветокоррекция', 'Color grading')),  # ColorGradeLabel
    Static(238401, MS('Естественный', 'Natural')),  # ColorGradeNatural
    Static(238402, MS('Тёплый', 'Warm')),  # ColorGradeWarm
    Static(238403, MS('Холодный', 'Cool')),  # ColorGradeCool
    Static(238404, MS('Цвет и DLSS — сразу; прочие настройки — после перезапуска', 'Color and DLSS apply immediately; other settings require a restart')),  # ColorGradeHint
    Static(238405, MS('Включить DLSS 5', 'Enable DLSS 5')),  # NeuralEnabled

    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238267, MS('Сила DLSS 5', 'DLSS 5 strength')),  # NeuralStrength
    Static(238268, MS('DLSS 5 — сразу; прочие настройки — после перезапуска', 'DLSS 5 applies immediately; other settings require a restart')),  # NeuralStrengthHint

    Static(238391, MS('Парковка', 'Parking')),  # Parking service
    Static(238289, MS('Грузовые перевозки', 'Freight Transport')),  # TrainCourier mission_title
    Static(238290, MS('Грузовой состав', 'Freight Train')),  # TrainCourier cargo_name
    Static(238390, MS('Смотритель стоянки', 'Parking manager')),  # Ship parking
    Static(238288, MS('<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TRA bold="true"/><TEXT>Груз: </TEXT><TRA bold="false"/><TEXT>%s0</TEXT><PARA/><TRA bold="true"/><TEXT>Отправитель: </TEXT><TRA bold="false"/><TEXT>%s1</TEXT><PARA/><TRA bold="true"/><TEXT>Получатель: </TEXT><TRA bold="false"/><TEXT>%s2</TEXT><PARA/><TRA bold="true"/><TEXT>Целевая система: </TEXT><TRA bold="false"/><TEXT>%s3</TEXT><PARA/><PARA/><TEXT>%!0</TEXT><PARA/><PARA/><TRA bold="true"/><TEXT>Состав: </TEXT><TRA bold="false"/><TEXT>%d0 вагонов · %d1 ед. груза</TEXT><PARA/><TRA bold="true"/><TEXT>Маршрут: </TEXT><TRA bold="false"/><TEXT>%d2 участков</TEXT><PARA/><TRA bold="true"/><TEXT>Награда: </TEXT><TRA bold="false"/><TEXT>%d3 кр.</TEXT><PARA/><TRA bold="true"/><TEXT>Утрачено контейнеров: </TEXT><TRA bold="false"/><TEXT>%d5</TEXT><PARA/><TRA bold="true"/><TEXT>К выплате: </TEXT><TRA bold="false"/><TEXT>%d6 кр.</TEXT><PARA/><TRA bold="true"/><TEXT>Удержание за контейнер: </TEXT><TRA bold="false"/><TEXT>%d4 кр., суммарно не больше награды</TEXT><PARA/><TRA bold="true"/><TEXT>Ожидаемое время: </TEXT><TRA bold="false"/><TEXT>%d7 мин.</TEXT><PARA/><TRA bold="true"/><TEXT>Открытый максимум: </TEXT><TRA bold="false"/><TEXT>%d8 вагонов · %d9 ед. груза</TEXT><PARA/><PARA/><TEXT>Таймер запускается при первом сцеплении. Опоздание не отменяет заказ и не уменьшает оплату.</TEXT><PARA/><PARA/><TEXT>Подцепите состав у отправителя, доставьте груз получателю и отцепите вагоны в отмеченной точке.</TEXT><POP/></RDL>', '<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TRA bold="true"/><TEXT>Cargo: </TEXT><TRA bold="false"/><TEXT>%s0</TEXT><PARA/><TRA bold="true"/><TEXT>Shipper: </TEXT><TRA bold="false"/><TEXT>%s1</TEXT><PARA/><TRA bold="true"/><TEXT>Receiver: </TEXT><TRA bold="false"/><TEXT>%s2</TEXT><PARA/><TRA bold="true"/><TEXT>Destination system: </TEXT><TRA bold="false"/><TEXT>%s3</TEXT><PARA/><PARA/><TEXT>%!0</TEXT><PARA/><PARA/><TRA bold="true"/><TEXT>Train: </TEXT><TRA bold="false"/><TEXT>%d0 wagons · %d1 cargo units</TEXT><PARA/><TRA bold="true"/><TEXT>Route: </TEXT><TRA bold="false"/><TEXT>%d2 legs</TEXT><PARA/><TRA bold="true"/><TEXT>Reward: </TEXT><TRA bold="false"/><TEXT>%d3 credits</TEXT><PARA/><TRA bold="true"/><TEXT>Containers lost: </TEXT><TRA bold="false"/><TEXT>%d5</TEXT><PARA/><TRA bold="true"/><TEXT>Payment due: </TEXT><TRA bold="false"/><TEXT>%d6 credits</TEXT><PARA/><TRA bold="true"/><TEXT>Deduction per container: </TEXT><TRA bold="false"/><TEXT>%d4 credits, total capped at the reward</TEXT><PARA/><TRA bold="true"/><TEXT>Expected in: </TEXT><TRA bold="false"/><TEXT>%d7 minutes</TEXT><PARA/><TRA bold="true"/><TEXT>Unlocked capacity: </TEXT><TRA bold="false"/><TEXT>%d8 wagons · %d9 cargo units</TEXT><PARA/><PARA/><TEXT>The timer starts when you first couple the train. Late arrival does not cancel the order or reduce payment.</TEXT><PARA/><PARA/><TEXT>Collect the train at the shipper, deliver the cargo to the receiver, and uncouple at the marked point.</TEXT><POP/></RDL>')),  # TrainCourier description_capacity
    Static(238287, MS('Следуйте к точке %s0 за назначенным составом и подцепите его.', 'Proceed to %s0 to collect and couple the assigned train.')),  # TrainCourier pickup_from
    Static(238283, MS('<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TRA bold="true"/><TEXT>Груз: </TEXT><TRA bold="false"/><TEXT>%s0</TEXT><PARA/><TRA bold="true"/><TEXT>Отправитель: </TEXT><TRA bold="false"/><TEXT>%s1</TEXT><PARA/><TRA bold="true"/><TEXT>Получатель: </TEXT><TRA bold="false"/><TEXT>%s2</TEXT><PARA/><TRA bold="true"/><TEXT>Целевая система: </TEXT><TRA bold="false"/><TEXT>%s3</TEXT><PARA/><PARA/><TEXT>%!0</TEXT><PARA/><PARA/><TRA bold="true"/><TEXT>Состав: </TEXT><TRA bold="false"/><TEXT>%d0 вагонов · %d1 ед. груза</TEXT><PARA/><TRA bold="true"/><TEXT>Маршрут: </TEXT><TRA bold="false"/><TEXT>%d2 участков</TEXT><PARA/><TRA bold="true"/><TEXT>Награда: </TEXT><TRA bold="false"/><TEXT>%d3 кр.</TEXT><PARA/><TRA bold="true"/><TEXT>Утрачено контейнеров: </TEXT><TRA bold="false"/><TEXT>%d5</TEXT><PARA/><TRA bold="true"/><TEXT>К выплате: </TEXT><TRA bold="false"/><TEXT>%d6 кр.</TEXT><PARA/><TRA bold="true"/><TEXT>Удержание за контейнер: </TEXT><TRA bold="false"/><TEXT>%d4 кр., суммарно не больше награды</TEXT><PARA/><TRA bold="true"/><TEXT>Ожидаемое время: </TEXT><TRA bold="false"/><TEXT>%d7 мин.</TEXT><PARA/><PARA/><TEXT>Таймер запускается при первом сцеплении. Опоздание не отменяет заказ и не уменьшает оплату.</TEXT><PARA/><PARA/><TEXT>Подцепите состав у отправителя, доставьте груз получателю и отцепите вагоны в отмеченной точке.</TEXT><POP/></RDL>', '<?xml version="1.0" encoding="UTF-16"?><RDL><PUSH/><TRA bold="true"/><TEXT>Cargo: </TEXT><TRA bold="false"/><TEXT>%s0</TEXT><PARA/><TRA bold="true"/><TEXT>Shipper: </TEXT><TRA bold="false"/><TEXT>%s1</TEXT><PARA/><TRA bold="true"/><TEXT>Receiver: </TEXT><TRA bold="false"/><TEXT>%s2</TEXT><PARA/><TRA bold="true"/><TEXT>Destination system: </TEXT><TRA bold="false"/><TEXT>%s3</TEXT><PARA/><PARA/><TEXT>%!0</TEXT><PARA/><PARA/><TRA bold="true"/><TEXT>Train: </TEXT><TRA bold="false"/><TEXT>%d0 wagons · %d1 cargo units</TEXT><PARA/><TRA bold="true"/><TEXT>Route: </TEXT><TRA bold="false"/><TEXT>%d2 legs</TEXT><PARA/><TRA bold="true"/><TEXT>Reward: </TEXT><TRA bold="false"/><TEXT>%d3 credits</TEXT><PARA/><TRA bold="true"/><TEXT>Containers lost: </TEXT><TRA bold="false"/><TEXT>%d5</TEXT><PARA/><TRA bold="true"/><TEXT>Payment due: </TEXT><TRA bold="false"/><TEXT>%d6 credits</TEXT><PARA/><TRA bold="true"/><TEXT>Deduction per container: </TEXT><TRA bold="false"/><TEXT>%d4 credits, total capped at the reward</TEXT><PARA/><TRA bold="true"/><TEXT>Expected in: </TEXT><TRA bold="false"/><TEXT>%d7 minutes</TEXT><PARA/><PARA/><TEXT>The timer starts when you first couple the train. Late arrival does not cancel the order or reduce payment.</TEXT><PARA/><PARA/><TEXT>Collect the train at the shipper, deliver the cargo to the receiver, and uncouple at the marked point.</TEXT><POP/></RDL>')),  # TrainCourier description
    Static(238284, MS('Груз ждут через', 'Cargo expected in')),  # TrainCourier timer
    Static(238285, MS('Груз всё ещё ждут · +', 'Cargo still awaited · +')),  # TrainCourier overdue
    Static(238286, MS('Груз утрачен: контейнеров %d0. К выплате: %d1 кр.', 'Cargo lost: %d0 containers. Payment due: %d1 credits.')),  # TrainCourier loss
    Static(238500, MS('Привезите груз к точке %s0: цех изготавливает простые крепления и конструкционные детали. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a workshop is making basic brackets and structural parts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_basic_01
    Static(238501, MS('Привезите груз к точке %s0: производственная линия пополняет запас базового сплава. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a production line is replenishing its basic-alloy stock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_basic_02
    Static(238502, MS('Привезите груз к точке %s0: монтажникам нужны заготовки для ненагруженных конструкций. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: assembly crews need stock for lightly loaded structures. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_basic_03
    Static(238503, MS('Привезите груз к точке %s0: ремонтные мастерские готовят партию обычных металлических деталей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: repair shops are preparing a batch of standard metal parts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_basic_04
    Static(238504, MS('Привезите груз к точке %s0: участок сборки закладывает запас металла для следующей серии. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the assembly section is stocking metal for its next production run. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_basic_05
    Static(238505, MS('Пункт назначения — %s0. Здесь цех изготавливает простые крепления и конструкционные детали. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a workshop is making basic brackets and structural parts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_basic_06
    Static(238506, MS('Пункт назначения — %s0. Здесь производственная линия пополняет запас базового сплава. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a production line is replenishing its basic-alloy stock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_basic_07
    Static(238507, MS('Пункт назначения — %s0. Здесь монтажникам нужны заготовки для ненагруженных конструкций. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, assembly crews need stock for lightly loaded structures. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_basic_08
    Static(238508, MS('Пункт назначения — %s0. Здесь ремонтные мастерские готовят партию обычных металлических деталей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, repair shops are preparing a batch of standard metal parts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_basic_09
    Static(238509, MS('Пункт назначения — %s0. Здесь участок сборки закладывает запас металла для следующей серии. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the assembly section is stocking metal for its next production run. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_basic_10
    Static(238510, MS('Привезите груз к точке %s0: электромонтажный цех готовит новые силовые кабели. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the electrical workshop is preparing new power cables. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_conductor_01
    Static(238511, MS('Привезите груз к точке %s0: сборщикам нужна партия сверхпроводящего сплава для проводки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: assemblers need superconducting alloy for wiring. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_conductor_02
    Static(238512, MS('Привезите груз к точке %s0: инженеры заменяют изношенные силовые шины. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are replacing worn power busbars. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_conductor_03
    Static(238513, MS('Привезите груз к точке %s0: производство электрических узлов пополняет запас проводников. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: electrical-component production is replenishing conductor stocks. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_conductor_04
    Static(238514, MS('Привезите груз к точке %s0: новые энергетические модули ждут кабельную разводку. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: new power modules await their cabling. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_conductor_05
    Static(238515, MS('Пункт назначения — %s0. Здесь электромонтажный цех готовит новые силовые кабели. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the electrical workshop is preparing new power cables. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_conductor_06
    Static(238516, MS('Пункт назначения — %s0. Здесь сборщикам нужна партия сверхпроводящего сплава для проводки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, assemblers need superconducting alloy for wiring. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_conductor_07
    Static(238517, MS('Пункт назначения — %s0. Здесь инженеры заменяют изношенные силовые шины. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are replacing worn power busbars. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_conductor_08
    Static(238518, MS('Пункт назначения — %s0. Здесь производство электрических узлов пополняет запас проводников. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, electrical-component production is replenishing conductor stocks. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_conductor_09
    Static(238519, MS('Пункт назначения — %s0. Здесь новые энергетические модули ждут кабельную разводку. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, new power modules await their cabling. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_conductor_10
    Static(238520, MS('Привезите груз к точке %s0: сборочный цех готовит силовой каркас. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the assembly shop is preparing a load-bearing frame. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_heavy_01
    Static(238521, MS('Привезите груз к точке %s0: ремонтники заменяют наиболее нагруженные конструкционные элементы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: repair crews are replacing heavily loaded structural members. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_heavy_02
    Static(238522, MS('Привезите груз к точке %s0: производство корпусов требует высокопрочного сплава. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: hull production requires high-strength alloy. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_heavy_03
    Static(238523, MS('Привезите груз к точке %s0: инженеры усиливают ответственные узлы конструкции. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are reinforcing critical structural joints. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_heavy_04
    Static(238524, MS('Привезите груз к точке %s0: новая серия каркасных деталей ждёт металл. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a new run of frame components awaits its metal supply. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_heavy_05
    Static(238525, MS('Пункт назначения — %s0. Здесь сборочный цех готовит силовой каркас. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the assembly shop is preparing a load-bearing frame. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_heavy_06
    Static(238526, MS('Пункт назначения — %s0. Здесь ремонтники заменяют наиболее нагруженные конструкционные элементы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, repair crews are replacing heavily loaded structural members. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_heavy_07
    Static(238527, MS('Пункт назначения — %s0. Здесь производство корпусов требует высокопрочного сплава. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, hull production requires high-strength alloy. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_heavy_08
    Static(238528, MS('Пункт назначения — %s0. Здесь инженеры усиливают ответственные узлы конструкции. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are reinforcing critical structural joints. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_heavy_09
    Static(238529, MS('Пункт назначения — %s0. Здесь новая серия каркасных деталей ждёт металл. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a new run of frame components awaits its metal supply. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_heavy_10
    Static(238530, MS('Привезите груз к точке %s0: реакторный цех собирает защитные экраны. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the reactor workshop is assembling radiation shields. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_radiation_01
    Static(238531, MS('Привезите груз к точке %s0: инженеры обновляют радиационную защиту технических отсеков. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are renewing radiation protection in technical compartments. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_radiation_02
    Static(238532, MS('Привезите груз к точке %s0: сборка энергетических установок требует защитного сплава. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: power-plant assembly requires radiation-resistant alloy. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_radiation_03
    Static(238533, MS('Привезите груз к точке %s0: защитные кожухи реакторов готовят к замене. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: reactor shielding casings are due for replacement. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_radiation_04
    Static(238534, MS('Привезите груз к точке %s0: монтажники изолируют жилые помещения от источников излучения. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: assembly crews are shielding living quarters from radiation sources. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_radiation_05
    Static(238535, MS('Пункт назначения — %s0. Здесь реакторный цех собирает защитные экраны. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the reactor workshop is assembling radiation shields. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_radiation_06
    Static(238536, MS('Пункт назначения — %s0. Здесь инженеры обновляют радиационную защиту технических отсеков. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are renewing radiation protection in technical compartments. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_radiation_07
    Static(238537, MS('Пункт назначения — %s0. Здесь сборка энергетических установок требует защитного сплава. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, power-plant assembly requires radiation-resistant alloy. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_radiation_08
    Static(238538, MS('Пункт назначения — %s0. Здесь защитные кожухи реакторов готовят к замене. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, reactor shielding casings are due for replacement. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_radiation_09
    Static(238539, MS('Пункт назначения — %s0. Здесь монтажники изолируют жилые помещения от источников излучения. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, assembly crews are shielding living quarters from radiation sources. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_radiation_10
    Static(238540, MS('Привезите груз к точке %s0: цех двигателей готовит жаропрочные детали. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the engine workshop is preparing heat-resistant parts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_temperature_01
    Static(238541, MS('Привезите груз к точке %s0: инженеры заменяют элементы, работающие при высокой температуре. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are replacing components exposed to high temperatures. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_temperature_02
    Static(238542, MS('Привезите груз к точке %s0: производственная линия собирает термостойкие узлы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a production line is assembling heat-resistant units. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_temperature_03
    Static(238543, MS('Привезите груз к точке %s0: ремонтникам нужны заготовки для горячих секций двигателей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: repair crews need stock for engine hot sections. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_temperature_04
    Static(238544, MS('Привезите груз к точке %s0: новая серия тепловых экранов ждёт специальный сплав. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a new batch of heat shields awaits its specialist alloy. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_alloy_temperature_05
    Static(238545, MS('Пункт назначения — %s0. Здесь цех двигателей готовит жаропрочные детали. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the engine workshop is preparing heat-resistant parts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_temperature_06
    Static(238546, MS('Пункт назначения — %s0. Здесь инженеры заменяют элементы, работающие при высокой температуре. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are replacing components exposed to high temperatures. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_temperature_07
    Static(238547, MS('Пункт назначения — %s0. Здесь производственная линия собирает термостойкие узлы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a production line is assembling heat-resistant units. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_temperature_08
    Static(238548, MS('Пункт назначения — %s0. Здесь ремонтникам нужны заготовки для горячих секций двигателей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, repair crews need stock for engine hot sections. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_temperature_09
    Static(238549, MS('Пункт назначения — %s0. Здесь новая серия тепловых экранов ждёт специальный сплав. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a new batch of heat shields awaits its specialist alloy. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_alloy_temperature_10
    Static(238550, MS('Привезите груз к точке %s0: жилой сектор получает новую партию одежды и бытовых принадлежностей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the residential sector is receiving clothing and household supplies. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_consumer_01
    Static(238551, MS('Привезите груз к точке %s0: снабженцы комплектуют комнаты для новых работников. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: supply crews are furnishing rooms for new workers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_consumer_02
    Static(238552, MS('Привезите груз к точке %s0: изношенную бытовую технику пора заменить. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: worn household appliances are due for replacement. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_consumer_03
    Static(238553, MS('Привезите груз к точке %s0: магазины пополняют запас повседневных товаров. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: shops are replenishing everyday goods. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_consumer_04
    Static(238554, MS('Привезите груз к точке %s0: после ремонта жилых помещений требуется бытовое оснащение. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: refurbished living quarters need household equipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_consumer_05
    Static(238555, MS('Пункт назначения — %s0. Здесь жилой сектор получает новую партию одежды и бытовых принадлежностей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the residential sector is receiving clothing and household supplies. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_consumer_06
    Static(238556, MS('Пункт назначения — %s0. Здесь снабженцы комплектуют комнаты для новых работников. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, supply crews are furnishing rooms for new workers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_consumer_07
    Static(238557, MS('Пункт назначения — %s0. Здесь изношенную бытовую технику пора заменить. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, worn household appliances are due for replacement. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_consumer_08
    Static(238558, MS('Пункт назначения — %s0. Здесь магазины пополняют запас повседневных товаров. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, shops are replenishing everyday goods. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_consumer_09
    Static(238559, MS('Пункт назначения — %s0. Здесь после ремонта жилых помещений требуется бытовое оснащение. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, refurbished living quarters need household equipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_consumer_10
    Static(238560, MS('Привезите груз к точке %s0: столовая пополняет запас синтетических рационов для рабочих смен. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the canteen is replenishing synthetic rations for its work shifts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_food_01
    Static(238561, MS('Привезите груз к точке %s0: жилой сектор принимает новую группу работников. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the residential sector is receiving a new group of workers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_food_02
    Static(238562, MS('Привезите груз к точке %s0: кладовые должны обеспечить питание экипажей на длительных дежурствах. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the stores must feed crews assigned to extended duty. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_food_03
    Static(238563, MS('Привезите груз к точке %s0: служба снабжения обновляет продовольственный резерв. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the supply office is renewing its food reserve. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_food_04
    Static(238564, MS('Привезите груз к точке %s0: поставку рационов ждут перед началом большого ремонта. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a ration shipment is expected before a major maintenance operation. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_food_05
    Static(238565, MS('Пункт назначения — %s0. Здесь столовая пополняет запас синтетических рационов для рабочих смен. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the canteen is replenishing synthetic rations for its work shifts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_food_06
    Static(238566, MS('Пункт назначения — %s0. Здесь жилой сектор принимает новую группу работников. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the residential sector is receiving a new group of workers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_food_07
    Static(238567, MS('Пункт назначения — %s0. Здесь кладовые должны обеспечить питание экипажей на длительных дежурствах. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the stores must feed crews assigned to extended duty. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_food_08
    Static(238568, MS('Пункт назначения — %s0. Здесь служба снабжения обновляет продовольственный резерв. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the supply office is renewing its food reserve. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_food_09
    Static(238569, MS('Пункт назначения — %s0. Здесь поставку рационов ждут перед началом большого ремонта. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a ration shipment is expected before a major maintenance operation. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_food_10
    Static(238570, MS('Привезите груз к точке %s0: медпункт пополняет запас перевязочных материалов после тяжёлой смены. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the medical bay is replenishing dressings after a difficult shift. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_meds_01
    Static(238571, MS('Привезите груз к точке %s0: врачи готовят запас лекарств для прибывающих рабочих. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: doctors are preparing medicines for incoming workers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_meds_02
    Static(238572, MS('Привезите груз к точке %s0: хирургическому отделению нужны стерильные медицинские наборы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the surgical ward needs sterile medical kits. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_meds_03
    Static(238573, MS('Привезите груз к точке %s0: выездные медицинские бригады комплектуют аптечки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: mobile medical teams are stocking their first-aid kits. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_meds_04
    Static(238574, MS('Привезите груз к точке %s0: аптека должна восстановить резерв препаратов для длительного лечения. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the pharmacy must restore its reserve of medicines for long-term treatment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_meds_05
    Static(238575, MS('Пункт назначения — %s0. Здесь медпункт пополняет запас перевязочных материалов после тяжёлой смены. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the medical bay is replenishing dressings after a difficult shift. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_meds_06
    Static(238576, MS('Пункт назначения — %s0. Здесь врачи готовят запас лекарств для прибывающих рабочих. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, doctors are preparing medicines for incoming workers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_meds_07
    Static(238577, MS('Пункт назначения — %s0. Здесь хирургическому отделению нужны стерильные медицинские наборы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the surgical ward needs sterile medical kits. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_meds_08
    Static(238578, MS('Пункт назначения — %s0. Здесь выездные медицинские бригады комплектуют аптечки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, mobile medical teams are stocking their first-aid kits. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_meds_09
    Static(238579, MS('Пункт назначения — %s0. Здесь аптека должна восстановить резерв препаратов для длительного лечения. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the pharmacy must restore its reserve of medicines for long-term treatment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_meds_10
    Static(238580, MS('Привезите груз к точке %s0: служба жизнеобеспечения пополняет кислородный резерв. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: life support is replenishing its oxygen reserve. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_oxygen_01
    Static(238581, MS('Привезите груз к точке %s0: герметичные жилые отсеки готовят к заселению. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: sealed residential compartments are being prepared for occupancy. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_oxygen_02
    Static(238582, MS('Привезите груз к точке %s0: после обслуживания воздушного контура требуется запас кислорода. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: oxygen stocks are needed after servicing the air circulation system. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_oxygen_03
    Static(238583, MS('Привезите груз к точке %s0: инженеры готовят резерв на время ремонта генераторов воздуха. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are stocking a reserve while air generators undergo repairs. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_oxygen_04
    Static(238584, MS('Привезите груз к точке %s0: дополнительная рабочая смена увеличила расход кислорода. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: an additional work shift has increased oxygen consumption. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_oxygen_05
    Static(238585, MS('Пункт назначения — %s0. Здесь служба жизнеобеспечения пополняет кислородный резерв. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, life support is replenishing its oxygen reserve. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_oxygen_06
    Static(238586, MS('Пункт назначения — %s0. Здесь герметичные жилые отсеки готовят к заселению. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, sealed residential compartments are being prepared for occupancy. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_oxygen_07
    Static(238587, MS('Пункт назначения — %s0. Здесь после обслуживания воздушного контура требуется запас кислорода. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, oxygen stocks are needed after servicing the air circulation system. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_oxygen_08
    Static(238588, MS('Пункт назначения — %s0. Здесь инженеры готовят резерв на время ремонта генераторов воздуха. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are stocking a reserve while air generators undergo repairs. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_oxygen_09
    Static(238589, MS('Пункт назначения — %s0. Здесь дополнительная рабочая смена увеличила расход кислорода. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, an additional work shift has increased oxygen consumption. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_oxygen_10
    Static(238590, MS('Привезите груз к точке %s0: участок утилизации принимает отходы реакторных установок. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the disposal facility is accepting reactor waste. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_toxic_01
    Static(238591, MS('Привезите груз к точке %s0: накопившиеся токсичные отходы отправляют на безопасную переработку. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: accumulated toxic waste is being sent for safe processing. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_toxic_02
    Static(238592, MS('Привезите груз к точке %s0: специалисты готовят очередную партию к обезвреживанию. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: specialists are preparing another batch for decontamination. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_toxic_03
    Static(238593, MS('Привезите груз к точке %s0: линия переработки опасных отходов ждёт сырьё в герметичных контейнерах. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the hazardous-waste processing line awaits sealed containers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_toxic_04
    Static(238594, MS('Привезите груз к точке %s0: служба утилизации распределила мощности под эту партию отходов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the disposal service has reserved capacity for this waste shipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_toxic_05
    Static(238595, MS('Пункт назначения — %s0. Здесь участок утилизации принимает отходы реакторных установок. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the disposal facility is accepting reactor waste. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_toxic_06
    Static(238596, MS('Пункт назначения — %s0. Здесь накопившиеся токсичные отходы отправляют на безопасную переработку. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, accumulated toxic waste is being sent for safe processing. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_toxic_07
    Static(238597, MS('Пункт назначения — %s0. Здесь специалисты готовят очередную партию к обезвреживанию. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, specialists are preparing another batch for decontamination. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_toxic_08
    Static(238598, MS('Пункт назначения — %s0. Здесь линия переработки опасных отходов ждёт сырьё в герметичных контейнерах. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the hazardous-waste processing line awaits sealed containers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_toxic_09
    Static(238599, MS('Пункт назначения — %s0. Здесь служба утилизации распределила мощности под эту партию отходов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the disposal service has reserved capacity for this waste shipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_toxic_10
    Static(238600, MS('Привезите груз к точке %s0: система жизнеобеспечения пополняет резерв питьевой воды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: life support is replenishing its drinking-water reserve. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_water_01
    Static(238601, MS('Привезите груз к точке %s0: ремонт водоочистки требует внешнего запаса воды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: water-treatment maintenance requires an external water supply. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_water_02
    Static(238602, MS('Привезите груз к точке %s0: жилые модули готовят к приёму новых работников. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: residential modules are preparing for new workers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_water_03
    Static(238603, MS('Привезите груз к точке %s0: кухонному и бытовому хозяйству требуется очередная партия воды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: kitchens and domestic services need their next water shipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_water_04
    Static(238604, MS('Привезите груз к точке %s0: служба снабжения обновляет аварийный запас воды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the supply office is renewing its emergency water reserve. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_water_05
    Static(238605, MS('Пункт назначения — %s0. Здесь система жизнеобеспечения пополняет резерв питьевой воды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, life support is replenishing its drinking-water reserve. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_water_06
    Static(238606, MS('Пункт назначения — %s0. Здесь ремонт водоочистки требует внешнего запаса воды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, water-treatment maintenance requires an external water supply. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_water_07
    Static(238607, MS('Пункт назначения — %s0. Здесь жилые модули готовят к приёму новых работников. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, residential modules are preparing for new workers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_water_08
    Static(238608, MS('Пункт назначения — %s0. Здесь кухонному и бытовому хозяйству требуется очередная партия воды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, kitchens and domestic services need their next water shipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_water_09
    Static(238609, MS('Пункт назначения — %s0. Здесь служба снабжения обновляет аварийный запас воды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the supply office is renewing its emergency water reserve. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_water_10
    Static(238610, MS('Привезите груз к точке %s0: служба безопасности обновляет запас личного оружия. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: security is renewing its stock of personal weapons. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_weapons_01
    Static(238611, MS('Привезите груз к точке %s0: охранные смены получают новое штатное вооружение. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: guard shifts are receiving new service weapons. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_weapons_02
    Static(238612, MS('Привезите груз к точке %s0: оружейная мастерская заменяет изношенные образцы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the armoury is replacing worn weapons. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_weapons_03
    Static(238613, MS('Привезите груз к точке %s0: новым постам охраны требуется комплект вооружения. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: new security posts need their weapons allocation. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_weapons_04
    Static(238614, MS('Привезите груз к точке %s0: служба безопасности формирует резерв для защиты причалов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: security is preparing a reserve to protect the docks. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_basic_weapons_05
    Static(238615, MS('Пункт назначения — %s0. Здесь служба безопасности обновляет запас личного оружия. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, security is renewing its stock of personal weapons. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_weapons_06
    Static(238616, MS('Пункт назначения — %s0. Здесь охранные смены получают новое штатное вооружение. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, guard shifts are receiving new service weapons. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_weapons_07
    Static(238617, MS('Пункт назначения — %s0. Здесь оружейная мастерская заменяет изношенные образцы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the armoury is replacing worn weapons. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_weapons_08
    Static(238618, MS('Пункт назначения — %s0. Здесь новым постам охраны требуется комплект вооружения. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, new security posts need their weapons allocation. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_weapons_09
    Static(238619, MS('Пункт назначения — %s0. Здесь служба безопасности формирует резерв для защиты причалов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, security is preparing a reserve to protect the docks. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_basic_weapons_10
    Static(238620, MS('Привезите груз к точке %s0: служба безопасности обновляет защитные установки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: security is renewing defensive installations. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_defence_systems_01
    Static(238621, MS('Привезите груз к точке %s0: инженеры готовят новые системы обороны. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are preparing new defence systems. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_defence_systems_02
    Static(238622, MS('Привезите груз к точке %s0: ремонтный участок восстанавливает оборонительное оборудование. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a repair section is restoring defensive equipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_defence_systems_03
    Static(238623, MS('Привезите груз к точке %s0: охранная инфраструктура требует дополнительных защитных узлов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: security infrastructure requires additional defensive units. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_defence_systems_04
    Static(238624, MS('Привезите груз к точке %s0: техническая служба пополняет резерв оборонительных систем. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: technical services are stocking spare defence systems. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_defence_systems_05
    Static(238625, MS('Пункт назначения — %s0. Здесь служба безопасности обновляет защитные установки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, security is renewing defensive installations. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_defence_systems_06
    Static(238626, MS('Пункт назначения — %s0. Здесь инженеры готовят новые системы обороны. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are preparing new defence systems. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_defence_systems_07
    Static(238627, MS('Пункт назначения — %s0. Здесь ремонтный участок восстанавливает оборонительное оборудование. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a repair section is restoring defensive equipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_defence_systems_08
    Static(238628, MS('Пункт назначения — %s0. Здесь охранная инфраструктура требует дополнительных защитных узлов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, security infrastructure requires additional defensive units. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_defence_systems_09
    Static(238629, MS('Пункт назначения — %s0. Здесь техническая служба пополняет резерв оборонительных систем. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, technical services are stocking spare defence systems. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_defence_systems_10
    Static(238630, MS('Привезите груз к точке %s0: ремонтный цех заменяет отказавшие электронные блоки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a repair shop is replacing failed electronic units. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_electronics_01
    Static(238631, MS('Привезите груз к точке %s0: сборщики оснащают новые модули управляющей электроникой. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: assemblers are fitting new modules with control electronics. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_electronics_02
    Static(238632, MS('Привезите груз к точке %s0: станционные службы обновляют вычислительное оборудование. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: station services are renewing computing equipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_electronics_03
    Static(238633, MS('Привезите груз к точке %s0: производственная линия ждёт электронные компоненты. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a production line awaits electronic components. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_electronics_04
    Static(238634, MS('Привезите груз к точке %s0: инженеры формируют резерв плат для текущего обслуживания. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are stocking spare boards for routine maintenance. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_electronics_05
    Static(238635, MS('Пункт назначения — %s0. Здесь ремонтный цех заменяет отказавшие электронные блоки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a repair shop is replacing failed electronic units. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_electronics_06
    Static(238636, MS('Пункт назначения — %s0. Здесь сборщики оснащают новые модули управляющей электроникой. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, assemblers are fitting new modules with control electronics. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_electronics_07
    Static(238637, MS('Пункт назначения — %s0. Здесь станционные службы обновляют вычислительное оборудование. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, station services are renewing computing equipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_electronics_08
    Static(238638, MS('Пункт назначения — %s0. Здесь производственная линия ждёт электронные компоненты. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a production line awaits electronic components. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_electronics_09
    Static(238639, MS('Пункт назначения — %s0. Здесь инженеры формируют резерв плат для текущего обслуживания. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are stocking spare boards for routine maintenance. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_electronics_10
    Static(238640, MS('Привезите груз к точке %s0: сборочный цех готовит новую серию корабельных двигателей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: an assembly shop is preparing new ship engines. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_engine_components_01
    Static(238641, MS('Привезите груз к точке %s0: ремонтники восстанавливают изношенные двигательные установки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: repair crews are restoring worn propulsion units. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_engine_components_02
    Static(238642, MS('Привезите груз к точке %s0: производство двигателей пополняет запас комплектующих. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engine production is replenishing components. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_engine_components_03
    Static(238643, MS('Привезите груз к точке %s0: сервисная служба готовит комплекты для ремонта тяговых агрегатов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a service team is preparing propulsion-unit repair kits. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_engine_components_04
    Static(238644, MS('Привезите груз к точке %s0: корабельные мастерские заменяют отработавшие моторные узлы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: ship workshops are replacing worn engine assemblies. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_engine_components_05
    Static(238645, MS('Пункт назначения — %s0. Здесь сборочный цех готовит новую серию корабельных двигателей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, an assembly shop is preparing new ship engines. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_engine_components_06
    Static(238646, MS('Пункт назначения — %s0. Здесь ремонтники восстанавливают изношенные двигательные установки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, repair crews are restoring worn propulsion units. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_engine_components_07
    Static(238647, MS('Пункт назначения — %s0. Здесь производство двигателей пополняет запас комплектующих. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engine production is replenishing components. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_engine_components_08
    Static(238648, MS('Пункт назначения — %s0. Здесь сервисная служба готовит комплекты для ремонта тяговых агрегатов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a service team is preparing propulsion-unit repair kits. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_engine_components_09
    Static(238649, MS('Пункт назначения — %s0. Здесь корабельные мастерские заменяют отработавшие моторные узлы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, ship workshops are replacing worn engine assemblies. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_engine_components_10
    Static(238650, MS('Привезите груз к точке %s0: перерабатывающая линия готовит сырьё для водородного топлива. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a processing line is preparing feedstock for hydrogen fuel. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_balloons_01
    Static(238651, MS('Привезите груз к точке %s0: топливный завод пополняет запас сжиженного газа. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a fuel plant is replenishing liquefied-gas stocks. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_balloons_02
    Static(238652, MS('Привезите груз к точке %s0: газовую партию ждут для следующего цикла переработки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the next processing cycle awaits its gas shipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_balloons_03
    Static(238653, MS('Привезите груз к точке %s0: ёмкости приёмного участка освободили под сжиженный газ. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: receiving tanks have been cleared for liquefied gas. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_balloons_04
    Static(238654, MS('Привезите груз к точке %s0: технологи готовят газ к превращению в корабельное топливо. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: technicians are preparing gas for conversion into ship fuel. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_balloons_05
    Static(238655, MS('Пункт назначения — %s0. Здесь перерабатывающая линия готовит сырьё для водородного топлива. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a processing line is preparing feedstock for hydrogen fuel. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_balloons_06
    Static(238656, MS('Пункт назначения — %s0. Здесь топливный завод пополняет запас сжиженного газа. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a fuel plant is replenishing liquefied-gas stocks. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_balloons_07
    Static(238657, MS('Пункт назначения — %s0. Здесь газовую партию ждут для следующего цикла переработки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the next processing cycle awaits its gas shipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_balloons_08
    Static(238658, MS('Пункт назначения — %s0. Здесь ёмкости приёмного участка освободили под сжиженный газ. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, receiving tanks have been cleared for liquefied gas. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_balloons_09
    Static(238659, MS('Пункт назначения — %s0. Здесь технологи готовят газ к превращению в корабельное топливо. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, technicians are preparing gas for conversion into ship fuel. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_balloons_10
    Static(238660, MS('Привезите груз к точке %s0: заправочная служба пополняет запас топлива для кораблей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: refuelling services are replenishing ship fuel. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_fuel_01
    Static(238661, MS('Привезите груз к точке %s0: транспортные экипажи готовятся к очередному рейсу. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: transport crews are preparing for their next voyage. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_fuel_02
    Static(238662, MS('Привезите груз к точке %s0: топливное хозяйство обновляет рабочий резерв. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: fuel services are renewing their working reserve. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_fuel_03
    Static(238663, MS('Привезите груз к точке %s0: возросшее движение у причалов увеличило расход топлива. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: increased dock traffic has raised fuel consumption. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_fuel_04
    Static(238664, MS('Привезите груз к точке %s0: служебным кораблям требуется регулярная заправка. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: service ships need their regular refuelling. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gas_fuel_05
    Static(238665, MS('Пункт назначения — %s0. Здесь заправочная служба пополняет запас топлива для кораблей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, refuelling services are replenishing ship fuel. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_fuel_06
    Static(238666, MS('Пункт назначения — %s0. Здесь транспортные экипажи готовятся к очередному рейсу. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, transport crews are preparing for their next voyage. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_fuel_07
    Static(238667, MS('Пункт назначения — %s0. Здесь топливное хозяйство обновляет рабочий резерв. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, fuel services are renewing their working reserve. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_fuel_08
    Static(238668, MS('Пункт назначения — %s0. Здесь возросшее движение у причалов увеличило расход топлива. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, increased dock traffic has raised fuel consumption. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_fuel_09
    Static(238669, MS('Пункт назначения — %s0. Здесь служебным кораблям требуется регулярная заправка. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, service ships need their regular refuelling. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gas_fuel_10
    Static(238670, MS('Привезите груз к точке %s0: газодобывающие установки проходят плановое обслуживание. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: gas-mining installations are undergoing scheduled maintenance. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gasminer_parts_01
    Static(238671, MS('Привезите груз к точке %s0: изношенные насосы требуют заводских запчастей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: worn pumps need factory spare parts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gasminer_parts_02
    Static(238672, MS('Привезите груз к точке %s0: газозаборный контур готовят к ремонту. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the gas intake circuit is being prepared for repair. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gasminer_parts_03
    Static(238673, MS('Привезите груз к точке %s0: механики формируют резерв деталей для непрерывной добычи. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: mechanics are stocking spares to keep gas extraction running. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gasminer_parts_04
    Static(238674, MS('Привезите груз к точке %s0: оборудование наполнения баллонов нуждается в обслуживании. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: cylinder-filling equipment needs servicing. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_gasminer_parts_05
    Static(238675, MS('Пункт назначения — %s0. Здесь газодобывающие установки проходят плановое обслуживание. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, gas-mining installations are undergoing scheduled maintenance. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gasminer_parts_06
    Static(238676, MS('Пункт назначения — %s0. Здесь изношенные насосы требуют заводских запчастей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, worn pumps need factory spare parts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gasminer_parts_07
    Static(238677, MS('Пункт назначения — %s0. Здесь газозаборный контур готовят к ремонту. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the gas intake circuit is being prepared for repair. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gasminer_parts_08
    Static(238678, MS('Пункт назначения — %s0. Здесь механики формируют резерв деталей для непрерывной добычи. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, mechanics are stocking spares to keep gas extraction running. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gasminer_parts_09
    Static(238679, MS('Пункт назначения — %s0. Здесь оборудование наполнения баллонов нуждается в обслуживании. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, cylinder-filling equipment needs servicing. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_gasminer_parts_10
    Static(238680, MS('Привезите груз к точке %s0: тепличные модули готовят к плановому ремонту. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: greenhouse modules are preparing for scheduled maintenance. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_greenhouse_parts_01
    Static(238681, MS('Привезите груз к точке %s0: система фотосинтеза нуждается в замене изношенных деталей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the photosynthesis system needs worn parts replaced. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_greenhouse_parts_02
    Static(238682, MS('Привезите груз к точке %s0: биологический контур жизнеобеспечения получает новое оснащение. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the biological life-support loop is receiving new equipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_greenhouse_parts_03
    Static(238683, MS('Привезите груз к точке %s0: техники восстанавливают производительность станционных теплиц. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: technicians are restoring station greenhouse output. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_greenhouse_parts_04
    Static(238684, MS('Привезите груз к точке %s0: запас деталей нужен для бесперебойного обновления воздуха. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: spare parts are needed to keep biological air renewal running. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_greenhouse_parts_05
    Static(238685, MS('Пункт назначения — %s0. Здесь тепличные модули готовят к плановому ремонту. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, greenhouse modules are preparing for scheduled maintenance. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_greenhouse_parts_06
    Static(238686, MS('Пункт назначения — %s0. Здесь система фотосинтеза нуждается в замене изношенных деталей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the photosynthesis system needs worn parts replaced. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_greenhouse_parts_07
    Static(238687, MS('Пункт назначения — %s0. Здесь биологический контур жизнеобеспечения получает новое оснащение. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the biological life-support loop is receiving new equipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_greenhouse_parts_08
    Static(238688, MS('Пункт назначения — %s0. Здесь техники восстанавливают производительность станционных теплиц. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, technicians are restoring station greenhouse output. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_greenhouse_parts_09
    Static(238689, MS('Пункт назначения — %s0. Здесь запас деталей нужен для бесперебойного обновления воздуха. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, spare parts are needed to keep biological air renewal running. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_greenhouse_parts_10
    Static(238690, MS('Привезите груз к точке %s0: ремонтная бригада комплектует запас для обслуживания прыжковых ворот. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a maintenance team is stocking parts for jump-gate servicing. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_jumpgate_parts_01
    Static(238691, MS('Привезите груз к точке %s0: изношенные узлы ворот должны пройти замену. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: worn gate components are due for replacement. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_jumpgate_parts_02
    Static(238692, MS('Привезите груз к точке %s0: плановые работы на межсистемном переходе ждут комплектующих. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: scheduled work on an intersystem crossing awaits components. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_jumpgate_parts_03
    Static(238693, MS('Привезите груз к точке %s0: инженеры готовят резерв оборудования для прыжковых ворот. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are preparing spare equipment for jump gates. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_jumpgate_parts_04
    Static(238694, MS('Привезите груз к точке %s0: сборка узлов межсистемной связи требует новых деталей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: assembly of intersystem transit units requires new parts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_jumpgate_parts_05
    Static(238695, MS('Пункт назначения — %s0. Здесь ремонтная бригада комплектует запас для обслуживания прыжковых ворот. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a maintenance team is stocking parts for jump-gate servicing. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_jumpgate_parts_06
    Static(238696, MS('Пункт назначения — %s0. Здесь изношенные узлы ворот должны пройти замену. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, worn gate components are due for replacement. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_jumpgate_parts_07
    Static(238697, MS('Пункт назначения — %s0. Здесь плановые работы на межсистемном переходе ждут комплектующих. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, scheduled work on an intersystem crossing awaits components. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_jumpgate_parts_08
    Static(238698, MS('Пункт назначения — %s0. Здесь инженеры готовят резерв оборудования для прыжковых ворот. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are preparing spare equipment for jump gates. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_jumpgate_parts_09
    Static(238699, MS('Пункт назначения — %s0. Здесь сборка узлов межсистемной связи требует новых деталей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, assembly of intersystem transit units requires new parts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_jumpgate_parts_10
    Static(238700, MS('Привезите груз к точке %s0: магазины готовят поставку фирменных вещей для состоятельных клиентов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: shops are preparing branded goods for wealthy customers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_consumer_01
    Static(238701, MS('Привезите груз к точке %s0: торговые представители собирают заказы на дорогие бытовые изделия. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: merchants are assembling orders for premium household goods. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_consumer_02
    Static(238702, MS('Привезите груз к точке %s0: салон пополняет коллекцию товаров известных марок. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a showroom is replenishing its collection of established brands. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_consumer_03
    Static(238703, MS('Привезите груз к точке %s0: заказчики ждут подлинные изделия с заводскими сертификатами. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: customers await genuine goods with manufacturer certificates. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_consumer_04
    Static(238704, MS('Привезите груз к точке %s0: снабжение гостевых апартаментов требует дорогого оснащения. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: guest apartments require premium furnishings. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_consumer_05
    Static(238705, MS('Пункт назначения — %s0. Здесь магазины готовят поставку фирменных вещей для состоятельных клиентов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, shops are preparing branded goods for wealthy customers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_consumer_06
    Static(238706, MS('Пункт назначения — %s0. Здесь торговые представители собирают заказы на дорогие бытовые изделия. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, merchants are assembling orders for premium household goods. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_consumer_07
    Static(238707, MS('Пункт назначения — %s0. Здесь салон пополняет коллекцию товаров известных марок. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a showroom is replenishing its collection of established brands. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_consumer_08
    Static(238708, MS('Пункт назначения — %s0. Здесь заказчики ждут подлинные изделия с заводскими сертификатами. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, customers await genuine goods with manufacturer certificates. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_consumer_09
    Static(238709, MS('Пункт назначения — %s0. Здесь снабжение гостевых апартаментов требует дорогого оснащения. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, guest apartments require premium furnishings. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_consumer_10
    Static(238710, MS('Привезите груз к точке %s0: ювелирные салоны пополняют коллекции изделий с бриллиантами. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: jewellery showrooms are replenishing diamond collections. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_diamonds_01
    Static(238711, MS('Привезите груз к точке %s0: покупатели ждут заказанные украшения ручной огранки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: customers await jewellery featuring hand-cut diamonds. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_diamonds_02
    Static(238712, MS('Привезите груз к точке %s0: торговый дом готовит показ новой ювелирной партии. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a trading house is preparing a presentation of new jewellery. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_diamonds_03
    Static(238713, MS('Привезите груз к точке %s0: дилеры распределяют украшения между постоянными клиентами. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: dealers are allocating jewellery to regular customers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_diamonds_04
    Static(238714, MS('Привезите груз к точке %s0: ювелирный отдел готовит подарочные заказы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the jewellery department is preparing gift orders. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_diamonds_05
    Static(238715, MS('Пункт назначения — %s0. Здесь ювелирные салоны пополняют коллекции изделий с бриллиантами. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, jewellery showrooms are replenishing diamond collections. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_diamonds_06
    Static(238716, MS('Пункт назначения — %s0. Здесь покупатели ждут заказанные украшения ручной огранки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, customers await jewellery featuring hand-cut diamonds. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_diamonds_07
    Static(238717, MS('Пункт назначения — %s0. Здесь торговый дом готовит показ новой ювелирной партии. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a trading house is preparing a presentation of new jewellery. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_diamonds_08
    Static(238718, MS('Пункт назначения — %s0. Здесь дилеры распределяют украшения между постоянными клиентами. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, dealers are allocating jewellery to regular customers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_diamonds_09
    Static(238719, MS('Пункт назначения — %s0. Здесь ювелирный отдел готовит подарочные заказы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the jewellery department is preparing gift orders. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_diamonds_10
    Static(238720, MS('Привезите груз к точке %s0: кухня готовится принять гостей, предпочитающих натуральные продукты. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a kitchen is preparing for guests who prefer natural food. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_food_01
    Static(238721, MS('Привезите груз к точке %s0: ресторан пополняет запас редких натуральных ингредиентов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a restaurant is replenishing rare natural ingredients. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_food_02
    Static(238722, MS('Привезите груз к точке %s0: холодильные склады подготовлены под деликатесы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: cold stores have been prepared for delicacies. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_food_03
    Static(238723, MS('Привезите груз к точке %s0: заказчики ожидают продукты для торжественного приёма. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: customers await food for a formal reception. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_food_04
    Static(238724, MS('Привезите груз к точке %s0: поставщики комплектуют продовольственные заказы для взыскательных клиентов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: suppliers are assembling food orders for demanding customers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_food_05
    Static(238725, MS('Пункт назначения — %s0. Здесь кухня готовится принять гостей, предпочитающих натуральные продукты. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a kitchen is preparing for guests who prefer natural food. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_food_06
    Static(238726, MS('Пункт назначения — %s0. Здесь ресторан пополняет запас редких натуральных ингредиентов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a restaurant is replenishing rare natural ingredients. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_food_07
    Static(238727, MS('Пункт назначения — %s0. Здесь холодильные склады подготовлены под деликатесы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, cold stores have been prepared for delicacies. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_food_08
    Static(238728, MS('Пункт назначения — %s0. Здесь заказчики ожидают продукты для торжественного приёма. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, customers await food for a formal reception. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_food_09
    Static(238729, MS('Пункт назначения — %s0. Здесь поставщики комплектуют продовольственные заказы для взыскательных клиентов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, suppliers are assembling food orders for demanding customers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_food_10
    Static(238730, MS('Привезите груз к точке %s0: ювелирный салон ждёт новую коллекцию золотых украшений. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a jeweller awaits a new gold collection. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_gold_01
    Static(238731, MS('Привезите груз к точке %s0: состоятельные клиенты заказали золотые изделия. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: wealthy clients have ordered gold jewellery. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_gold_02
    Static(238732, MS('Привезите груз к точке %s0: торговый дом пополняет запас дорогих подарков. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a trading house is replenishing premium gifts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_gold_03
    Static(238733, MS('Привезите груз к точке %s0: дилеры готовят поставку украшений для частных покупателей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: dealers are preparing jewellery for private buyers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_gold_04
    Static(238734, MS('Привезите груз к точке %s0: салон обновляет витрину изделий из драгоценного металла. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a showroom is renewing its precious-metal display. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_luxury_gold_05
    Static(238735, MS('Пункт назначения — %s0. Здесь ювелирный салон ждёт новую коллекцию золотых украшений. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a jeweller awaits a new gold collection. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_gold_06
    Static(238736, MS('Пункт назначения — %s0. Здесь состоятельные клиенты заказали золотые изделия. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, wealthy clients have ordered gold jewellery. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_gold_07
    Static(238737, MS('Пункт назначения — %s0. Здесь торговый дом пополняет запас дорогих подарков. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a trading house is replenishing premium gifts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_gold_08
    Static(238738, MS('Пункт назначения — %s0. Здесь дилеры готовят поставку украшений для частных покупателей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, dealers are preparing jewellery for private buyers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_gold_09
    Static(238739, MS('Пункт назначения — %s0. Здесь салон обновляет витрину изделий из драгоценного металла. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a showroom is renewing its precious-metal display. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_luxury_gold_10
    Static(238740, MS('Привезите груз к точке %s0: шахтёры обновляют оборудование рабочих забоев. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: miners are renewing working-face equipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mining_equip_01
    Static(238741, MS('Привезите груз к точке %s0: добывающий участок готовит новую рабочую смену. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a mining section is preparing a new work shift. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mining_equip_02
    Static(238742, MS('Привезите груз к точке %s0: изношенные горные машины требуют замены. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: worn mining machines need replacement. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mining_equip_03
    Static(238743, MS('Привезите груз к точке %s0: шахта расширяет участок добычи руды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a mine is expanding its ore-extraction section. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mining_equip_04
    Static(238744, MS('Привезите груз к точке %s0: ремонтники формируют резерв горнодобывающего оборудования. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: maintenance crews are stocking spare mining equipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mining_equip_05
    Static(238745, MS('Пункт назначения — %s0. Здесь шахтёры обновляют оборудование рабочих забоев. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, miners are renewing working-face equipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mining_equip_06
    Static(238746, MS('Пункт назначения — %s0. Здесь добывающий участок готовит новую рабочую смену. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a mining section is preparing a new work shift. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mining_equip_07
    Static(238747, MS('Пункт назначения — %s0. Здесь изношенные горные машины требуют замены. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, worn mining machines need replacement. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mining_equip_08
    Static(238748, MS('Пункт назначения — %s0. Здесь шахта расширяет участок добычи руды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a mine is expanding its ore-extraction section. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mining_equip_09
    Static(238749, MS('Пункт назначения — %s0. Здесь ремонтники формируют резерв горнодобывающего оборудования. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, maintenance crews are stocking spare mining equipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mining_equip_10
    Static(238750, MS('Привезите груз к точке %s0: энергетики готовятся к перезагрузке реакторов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: power crews are preparing to refuel reactors. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mox_fuel_01
    Static(238751, MS('Привезите груз к точке %s0: реакторный участок пополняет запас радиоактивного топлива. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the reactor section is replenishing radioactive fuel. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mox_fuel_02
    Static(238752, MS('Привезите груз к точке %s0: крупные корабли готовят энергетические установки к дальнему рейсу. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: large ships are preparing their power plants for a long voyage. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mox_fuel_03
    Static(238753, MS('Привезите груз к точке %s0: служба снабжения обновляет резерв реакторного топлива. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the supply office is renewing its reactor-fuel reserve. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mox_fuel_04
    Static(238754, MS('Привезите груз к точке %s0: после длительной работы реакторам требуется новая загрузка. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: reactors need a fresh fuel load after extended operation. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_mox_fuel_05
    Static(238755, MS('Пункт назначения — %s0. Здесь энергетики готовятся к перезагрузке реакторов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, power crews are preparing to refuel reactors. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mox_fuel_06
    Static(238756, MS('Пункт назначения — %s0. Здесь реакторный участок пополняет запас радиоактивного топлива. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the reactor section is replenishing radioactive fuel. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mox_fuel_07
    Static(238757, MS('Пункт назначения — %s0. Здесь крупные корабли готовят энергетические установки к дальнему рейсу. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, large ships are preparing their power plants for a long voyage. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mox_fuel_08
    Static(238758, MS('Пункт назначения — %s0. Здесь служба снабжения обновляет резерв реакторного топлива. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the supply office is renewing its reactor-fuel reserve. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mox_fuel_09
    Static(238759, MS('Пункт назначения — %s0. Здесь после длительной работы реакторам требуется новая загрузка. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, reactors need a fresh fuel load after extended operation. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_mox_fuel_10
    Static(238760, MS('Привезите груз к точке %s0: экипажи пополняют боекомплект после дежурства. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: crews are replenishing ammunition after duty. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_munitions_01
    Static(238761, MS('Привезите груз к точке %s0: оружейный склад принимает комплекты боеприпасов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the armoury is receiving ammunition kits. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_munitions_02
    Static(238762, MS('Привезите груз к точке %s0: патрульные подразделения готовятся к новым вылетам. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: patrol units are preparing for new sorties. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_munitions_03
    Static(238763, MS('Привезите груз к точке %s0: охранение торговых маршрутов увеличило расход боеприпасов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: trade-route protection has increased ammunition consumption. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_munitions_04
    Static(238764, MS('Привезите груз к точке %s0: служба снабжения формирует резерв боекомплекта. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the supply office is building an ammunition reserve. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_munitions_05
    Static(238765, MS('Пункт назначения — %s0. Здесь экипажи пополняют боекомплект после дежурства. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, crews are replenishing ammunition after duty. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_munitions_06
    Static(238766, MS('Пункт назначения — %s0. Здесь оружейный склад принимает комплекты боеприпасов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the armoury is receiving ammunition kits. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_munitions_07
    Static(238767, MS('Пункт назначения — %s0. Здесь патрульные подразделения готовятся к новым вылетам. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, patrol units are preparing for new sorties. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_munitions_08
    Static(238768, MS('Пункт назначения — %s0. Здесь охранение торговых маршрутов увеличило расход боеприпасов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, trade-route protection has increased ammunition consumption. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_munitions_09
    Static(238769, MS('Пункт назначения — %s0. Здесь служба снабжения формирует резерв боекомплекта. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the supply office is building an ammunition reserve. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_munitions_10
    Static(238770, MS('Привезите груз к точке %s0: сборщики вычислительных блоков ждут оптические чипы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: computer-unit assemblers await optical chips. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_optical_chips_01
    Static(238771, MS('Привезите груз к точке %s0: цех электроники готовит новую серию управляющих модулей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: an electronics workshop is preparing new control modules. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_optical_chips_02
    Static(238772, MS('Привезите груз к точке %s0: инженеры обновляют оптические вычислительные узлы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are renewing optical processing units. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_optical_chips_03
    Static(238773, MS('Привезите груз к точке %s0: производство точных приборов нуждается в чипах. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: precision-instrument production needs chips. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_optical_chips_04
    Static(238774, MS('Привезите груз к точке %s0: ремонтная линия заменяет повреждённые вычислительные платы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a repair line is replacing damaged processor boards. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_optical_chips_05
    Static(238775, MS('Пункт назначения — %s0. Здесь сборщики вычислительных блоков ждут оптические чипы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, computer-unit assemblers await optical chips. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_optical_chips_06
    Static(238776, MS('Пункт назначения — %s0. Здесь цех электроники готовит новую серию управляющих модулей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, an electronics workshop is preparing new control modules. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_optical_chips_07
    Static(238777, MS('Пункт назначения — %s0. Здесь инженеры обновляют оптические вычислительные узлы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are renewing optical processing units. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_optical_chips_08
    Static(238778, MS('Пункт назначения — %s0. Здесь производство точных приборов нуждается в чипах. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, precision-instrument production needs chips. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_optical_chips_09
    Static(238779, MS('Пункт назначения — %s0. Здесь ремонтная линия заменяет повреждённые вычислительные платы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a repair line is replacing damaged processor boards. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_optical_chips_10
    Static(238780, MS('Привезите груз к точке %s0: производство готовит партию полимерных деталей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: production is preparing a batch of polymer parts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_polymers_01
    Static(238781, MS('Привезите груз к точке %s0: сборочная линия пополняет запас технических полимеров. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: an assembly line is replenishing engineering polymers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_polymers_02
    Static(238782, MS('Привезите груз к точке %s0: цех изготавливает изоляционные элементы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a workshop is making insulating components. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_polymers_03
    Static(238783, MS('Привезите груз к точке %s0: ремонтникам нужен материал для новых уплотнений. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: repair crews need material for new seals. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_polymers_04
    Static(238784, MS('Привезите груз к точке %s0: технологи готовят сырьё для формования сложных деталей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: technicians are preparing feedstock for moulded components. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_polymers_05
    Static(238785, MS('Пункт назначения — %s0. Здесь производство готовит партию полимерных деталей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, production is preparing a batch of polymer parts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_polymers_06
    Static(238786, MS('Пункт назначения — %s0. Здесь сборочная линия пополняет запас технических полимеров. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, an assembly line is replenishing engineering polymers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_polymers_07
    Static(238787, MS('Пункт назначения — %s0. Здесь цех изготавливает изоляционные элементы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a workshop is making insulating components. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_polymers_08
    Static(238788, MS('Пункт назначения — %s0. Здесь ремонтникам нужен материал для новых уплотнений. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, repair crews need material for new seals. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_polymers_09
    Static(238789, MS('Пункт назначения — %s0. Здесь технологи готовят сырьё для формования сложных деталей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, technicians are preparing feedstock for moulded components. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_polymers_10
    Static(238790, MS('Привезите груз к точке %s0: энергетики заменяют разряженные солнечные генераторы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: power crews are replacing depleted solar generators. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_01
    Static(238791, MS('Привезите груз к точке %s0: станционные службы пополняют запас чистой энергии. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: station services are replenishing their clean-energy supply. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_02
    Static(238792, MS('Привезите груз к точке %s0: новому жилому модулю нужен заряженный источник питания. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a new residential module needs a charged power source. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_03
    Static(238793, MS('Привезите груз к точке %s0: резервное питание переводят на заряженные солнечные блоки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: backup power is being transferred to charged solar units. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_04
    Static(238794, MS('Привезите груз к точке %s0: ремонт основного питания требует запаса заряженных генераторов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: main-power maintenance requires a reserve of charged generators. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_05
    Static(238795, MS('Пункт назначения — %s0. Здесь энергетики заменяют разряженные солнечные генераторы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, power crews are replacing depleted solar generators. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_06
    Static(238796, MS('Пункт назначения — %s0. Здесь станционные службы пополняют запас чистой энергии. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, station services are replenishing their clean-energy supply. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_07
    Static(238797, MS('Пункт назначения — %s0. Здесь новому жилому модулю нужен заряженный источник питания. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a new residential module needs a charged power source. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_08
    Static(238798, MS('Пункт назначения — %s0. Здесь резервное питание переводят на заряженные солнечные блоки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, backup power is being transferred to charged solar units. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_09
    Static(238799, MS('Пункт назначения — %s0. Здесь ремонт основного питания требует запаса заряженных генераторов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, main-power maintenance requires a reserve of charged generators. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_10
    Static(238800, MS('Привезите груз к точке %s0: зарядная площадка принимает отработавшие солнечные генераторы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the charging facility is accepting depleted solar generators. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_empty_01
    Static(238801, MS('Привезите груз к точке %s0: энергетики готовят разряженные блоки к повторному использованию. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: power crews are preparing depleted units for reuse. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_empty_02
    Static(238802, MS('Привезите груз к точке %s0: солнечная установка освободила мощности для зарядки этой партии. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the solar installation has capacity to recharge this batch. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_empty_03
    Static(238803, MS('Привезите груз к точке %s0: возвращаемые генераторы должны пройти зарядку и проверку. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: returned generators need recharging and inspection. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_empty_04
    Static(238804, MS('Привезите груз к точке %s0: цикл оборота солнечных блоков требует возврата пустых накопителей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the solar-unit supply cycle needs its empty storage units returned. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_power_solar_empty_05
    Static(238805, MS('Пункт назначения — %s0. Здесь зарядная площадка принимает отработавшие солнечные генераторы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the charging facility is accepting depleted solar generators. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_empty_06
    Static(238806, MS('Пункт назначения — %s0. Здесь энергетики готовят разряженные блоки к повторному использованию. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, power crews are preparing depleted units for reuse. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_empty_07
    Static(238807, MS('Пункт назначения — %s0. Здесь солнечная установка освободила мощности для зарядки этой партии. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the solar installation has capacity to recharge this batch. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_empty_08
    Static(238808, MS('Пункт назначения — %s0. Здесь возвращаемые генераторы должны пройти зарядку и проверку. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, returned generators need recharging and inspection. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_empty_09
    Static(238809, MS('Пункт назначения — %s0. Здесь цикл оборота солнечных блоков требует возврата пустых накопителей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the solar-unit supply cycle needs its empty storage units returned. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_power_solar_empty_10
    Static(238810, MS('Привезите груз к точке %s0: цех готовит новую линию серийного производства. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a workshop is preparing a new mass-production line. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_prod_machines_01
    Static(238811, MS('Привезите груз к точке %s0: изношенные станки мешают выдерживать точность обработки деталей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: worn machine tools can no longer maintain machining tolerances. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_prod_machines_02
    Static(238812, MS('Привезите груз к точке %s0: завод расширяет участок изготовления корабельных узлов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a factory is expanding its ship-component production section. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_prod_machines_03
    Static(238813, MS('Привезите груз к точке %s0: ремонтный цех заменяет станки, выработавшие свой ресурс. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a repair shop is replacing machine tools at the end of their service life. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_prod_machines_04
    Static(238814, MS('Привезите груз к точке %s0: производственники готовят резерв оборудования на время планового ремонта. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: production crews are preparing spare machinery for scheduled maintenance. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_prod_machines_05
    Static(238815, MS('Пункт назначения — %s0. Здесь цех готовит новую линию серийного производства. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a workshop is preparing a new mass-production line. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_prod_machines_06
    Static(238816, MS('Пункт назначения — %s0. Здесь изношенные станки мешают выдерживать точность обработки деталей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, worn machine tools can no longer maintain machining tolerances. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_prod_machines_07
    Static(238817, MS('Пункт назначения — %s0. Здесь завод расширяет участок изготовления корабельных узлов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a factory is expanding its ship-component production section. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_prod_machines_08
    Static(238818, MS('Пункт назначения — %s0. Здесь ремонтный цех заменяет станки, выработавшие свой ресурс. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a repair shop is replacing machine tools at the end of their service life. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_prod_machines_09
    Static(238819, MS('Пункт назначения — %s0. Здесь производственники готовят резерв оборудования на время планового ремонта. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, production crews are preparing spare machinery for scheduled maintenance. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_prod_machines_10
    Static(238820, MS('Привезите груз к точке %s0: энергетики заменяют отработавшие реакторные блоки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: power crews are replacing worn reactor units. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_reactors_01
    Static(238821, MS('Привезите груз к точке %s0: основное питание готовят к плановому обновлению. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the main power supply is preparing for scheduled renewal. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_reactors_02
    Static(238822, MS('Привезите груз к точке %s0: техническая служба создаёт резерв реакторных установок. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: technical services are stocking spare reactor installations. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_reactors_03
    Static(238823, MS('Привезите груз к точке %s0: новые энергопотребители требуют дополнительных реакторов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: new power consumers require additional reactors. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_reactors_04
    Static(238824, MS('Привезите груз к точке %s0: изношенная энергетическая установка ожидает замену. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a worn power plant awaits replacement. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_reactors_05
    Static(238825, MS('Пункт назначения — %s0. Здесь энергетики заменяют отработавшие реакторные блоки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, power crews are replacing worn reactor units. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_reactors_06
    Static(238826, MS('Пункт назначения — %s0. Здесь основное питание готовят к плановому обновлению. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the main power supply is preparing for scheduled renewal. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_reactors_07
    Static(238827, MS('Пункт назначения — %s0. Здесь техническая служба создаёт резерв реакторных установок. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, technical services are stocking spare reactor installations. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_reactors_08
    Static(238828, MS('Пункт назначения — %s0. Здесь новые энергопотребители требуют дополнительных реакторов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, new power consumers require additional reactors. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_reactors_09
    Static(238829, MS('Пункт назначения — %s0. Здесь изношенная энергетическая установка ожидает замену. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a worn power plant awaits replacement. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_reactors_10
    Static(238830, MS('Привезите груз к точке %s0: лаборатория готовится к новой серии измерений. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a laboratory is preparing a new measurement series. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_research_equip_01
    Static(238831, MS('Привезите груз к точке %s0: учёные обновляют приборы для точного анализа образцов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: scientists are upgrading instruments for precise sample analysis. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_research_equip_02
    Static(238832, MS('Привезите груз к точке %s0: исследовательская группа расширяет экспериментальную установку. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a research team is expanding its experimental apparatus. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_research_equip_03
    Static(238833, MS('Привезите груз к точке %s0: аналитический отдел заменяет устаревшее оборудование. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: an analysis department is replacing obsolete equipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_research_equip_04
    Static(238834, MS('Привезите груз к точке %s0: новая исследовательская программа требует дополнительных приборов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a new research programme requires additional instruments. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_research_equip_05
    Static(238835, MS('Пункт назначения — %s0. Здесь лаборатория готовится к новой серии измерений. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a laboratory is preparing a new measurement series. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_research_equip_06
    Static(238836, MS('Пункт назначения — %s0. Здесь учёные обновляют приборы для точного анализа образцов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, scientists are upgrading instruments for precise sample analysis. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_research_equip_07
    Static(238837, MS('Пункт назначения — %s0. Здесь исследовательская группа расширяет экспериментальную установку. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a research team is expanding its experimental apparatus. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_research_equip_08
    Static(238838, MS('Пункт назначения — %s0. Здесь аналитический отдел заменяет устаревшее оборудование. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, an analysis department is replacing obsolete equipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_research_equip_09
    Static(238839, MS('Пункт назначения — %s0. Здесь новая исследовательская программа требует дополнительных приборов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a new research programme requires additional instruments. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_research_equip_10
    Static(238840, MS('Привезите груз к точке %s0: металлурги готовят сырьё для жаропрочных сплавов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: metallurgists are preparing feedstock for heat-resistant alloys. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_berilium_01
    Static(238841, MS('Привезите груз к точке %s0: линия переработки бериллия пополняет запас руды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a beryllium processing line is replenishing ore. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_berilium_02
    Static(238842, MS('Привезите груз к точке %s0: производство деталей торговых путей ждёт бериллиевое сырьё. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: trade-lane component production awaits beryllium feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_berilium_03
    Static(238843, MS('Привезите груз к точке %s0: изготовление узлов прыжковых ворот требует новой партии бериллия. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: jump-gate component production needs a new beryllium shipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_berilium_04
    Static(238844, MS('Привезите груз к точке %s0: плавильный участок готовит очередную загрузку бериллиевой руды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a smelting section is preparing its next beryllium ore charge. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_berilium_05
    Static(238845, MS('Пункт назначения — %s0. Здесь металлурги готовят сырьё для жаропрочных сплавов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, metallurgists are preparing feedstock for heat-resistant alloys. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_berilium_06
    Static(238846, MS('Пункт назначения — %s0. Здесь линия переработки бериллия пополняет запас руды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a beryllium processing line is replenishing ore. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_berilium_07
    Static(238847, MS('Пункт назначения — %s0. Здесь производство деталей торговых путей ждёт бериллиевое сырьё. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, trade-lane component production awaits beryllium feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_berilium_08
    Static(238848, MS('Пункт назначения — %s0. Здесь изготовление узлов прыжковых ворот требует новой партии бериллия. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, jump-gate component production needs a new beryllium shipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_berilium_09
    Static(238849, MS('Пункт назначения — %s0. Здесь плавильный участок готовит очередную загрузку бериллиевой руды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a smelting section is preparing its next beryllium ore charge. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_berilium_10
    Static(238850, MS('Привезите груз к точке %s0: ограночный участок принимает необработанные алмазы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a cutting workshop is receiving rough diamonds. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_diamonds_01
    Static(238851, MS('Привезите груз к точке %s0: производство точного инструмента ждёт алмазное сырьё. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: precision-tool production awaits raw diamonds. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_diamonds_02
    Static(238852, MS('Привезите груз к точке %s0: специалисты отбирают камни для промышленной обработки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: specialists are selecting stones for industrial processing. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_diamonds_03
    Static(238853, MS('Привезите груз к точке %s0: ювелирные мастерские готовят алмазы к огранке. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: jewellery workshops are preparing diamonds for cutting. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_diamonds_04
    Static(238854, MS('Привезите груз к точке %s0: линия обработки камней пополняет запас сырья. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a stone-processing line is replenishing raw materials. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_diamonds_05
    Static(238855, MS('Пункт назначения — %s0. Здесь ограночный участок принимает необработанные алмазы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a cutting workshop is receiving rough diamonds. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_diamonds_06
    Static(238856, MS('Пункт назначения — %s0. Здесь производство точного инструмента ждёт алмазное сырьё. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, precision-tool production awaits raw diamonds. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_diamonds_07
    Static(238857, MS('Пункт назначения — %s0. Здесь специалисты отбирают камни для промышленной обработки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, specialists are selecting stones for industrial processing. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_diamonds_08
    Static(238858, MS('Пункт назначения — %s0. Здесь ювелирные мастерские готовят алмазы к огранке. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, jewellery workshops are preparing diamonds for cutting. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_diamonds_09
    Static(238859, MS('Пункт назначения — %s0. Здесь линия обработки камней пополняет запас сырья. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a stone-processing line is replenishing raw materials. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_diamonds_10
    Static(238860, MS('Привезите груз к точке %s0: переработчики готовят золото для электронных компонентов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: processors are preparing gold for electronic components. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_gold_01
    Static(238861, MS('Привезите груз к точке %s0: ювелирное производство пополняет запас драгоценного сырья. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: jewellery production is replenishing precious-metal feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_gold_02
    Static(238862, MS('Привезите груз к точке %s0: аффинажный участок готовит новую партию золота. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a refining section is preparing a new gold batch. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_gold_03
    Static(238863, MS('Привезите груз к точке %s0: производители контактов ждут золотосодержащее сырьё. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: contact manufacturers await gold-bearing feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_gold_04
    Static(238864, MS('Привезите груз к точке %s0: плавильщики формируют запас для следующего цикла очистки. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: smelters are stocking material for the next refining cycle. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_gold_05
    Static(238865, MS('Пункт назначения — %s0. Здесь переработчики готовят золото для электронных компонентов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, processors are preparing gold for electronic components. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_gold_06
    Static(238866, MS('Пункт назначения — %s0. Здесь ювелирное производство пополняет запас драгоценного сырья. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, jewellery production is replenishing precious-metal feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_gold_07
    Static(238867, MS('Пункт назначения — %s0. Здесь аффинажный участок готовит новую партию золота. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a refining section is preparing a new gold batch. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_gold_08
    Static(238868, MS('Пункт назначения — %s0. Здесь производители контактов ждут золотосодержащее сырьё. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, contact manufacturers await gold-bearing feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_gold_09
    Static(238869, MS('Пункт назначения — %s0. Здесь плавильщики формируют запас для следующего цикла очистки. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, smelters are stocking material for the next refining cycle. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_gold_10
    Static(238870, MS('Привезите груз к точке %s0: металлурги готовят никель для жаропрочных сплавов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: metallurgists are preparing nickel for heat-resistant alloys. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_nicollum_01
    Static(238871, MS('Привезите груз к точке %s0: производство двигателей нуждается в никелевом сырье. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engine production needs nickel feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_nicollum_02
    Static(238872, MS('Привезите груз к точке %s0: перерабатывающая линия пополняет запас никелевой руды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a processing line is replenishing nickel ore. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_nicollum_03
    Static(238873, MS('Привезите груз к точке %s0: плавильщики готовят следующую загрузку никеля. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: smelters are preparing their next nickel charge. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_nicollum_04
    Static(238874, MS('Привезите груз к точке %s0: изготовление термостойких деталей требует новой партии руды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: heat-resistant component production needs a new ore shipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_nicollum_05
    Static(238875, MS('Пункт назначения — %s0. Здесь металлурги готовят никель для жаропрочных сплавов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, metallurgists are preparing nickel for heat-resistant alloys. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_nicollum_06
    Static(238876, MS('Пункт назначения — %s0. Здесь производство двигателей нуждается в никелевом сырье. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engine production needs nickel feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_nicollum_07
    Static(238877, MS('Пункт назначения — %s0. Здесь перерабатывающая линия пополняет запас никелевой руды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a processing line is replenishing nickel ore. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_nicollum_08
    Static(238878, MS('Пункт назначения — %s0. Здесь плавильщики готовят следующую загрузку никеля. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, smelters are preparing their next nickel charge. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_nicollum_09
    Static(238879, MS('Пункт назначения — %s0. Здесь изготовление термостойких деталей требует новой партии руды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, heat-resistant component production needs a new ore shipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_nicollum_10
    Static(238880, MS('Привезите груз к точке %s0: плавильный цех готовит сырьё для сверхпрочного сплава. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the smelting shop is preparing feedstock for superalloy. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_niobium_01
    Static(238881, MS('Привезите груз к точке %s0: кораблестроительная цепочка пополняет запас ниобия. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the shipbuilding supply chain is replenishing niobium. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_niobium_02
    Static(238882, MS('Привезите груз к точке %s0: металлурги запускают следующую партию высокопрочного металла. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: metallurgists are starting another high-strength metal batch. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_niobium_03
    Static(238883, MS('Привезите груз к точке %s0: переработчики ниобиевой руды ждут загрузку. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: niobium ore processors await their next charge. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_niobium_04
    Static(238884, MS('Привезите груз к точке %s0: производство силовых конструкций требует ниобиевое сырьё. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: load-bearing structure production requires niobium feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_niobium_05
    Static(238885, MS('Пункт назначения — %s0. Здесь плавильный цех готовит сырьё для сверхпрочного сплава. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the smelting shop is preparing feedstock for superalloy. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_niobium_06
    Static(238886, MS('Пункт назначения — %s0. Здесь кораблестроительная цепочка пополняет запас ниобия. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the shipbuilding supply chain is replenishing niobium. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_niobium_07
    Static(238887, MS('Пункт назначения — %s0. Здесь металлурги запускают следующую партию высокопрочного металла. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, metallurgists are starting another high-strength metal batch. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_niobium_08
    Static(238888, MS('Пункт назначения — %s0. Здесь переработчики ниобиевой руды ждут загрузку. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, niobium ore processors await their next charge. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_niobium_09
    Static(238889, MS('Пункт назначения — %s0. Здесь производство силовых конструкций требует ниобиевое сырьё. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, load-bearing structure production requires niobium feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_niobium_10
    Static(238890, MS('Привезите груз к точке %s0: плавильщики готовят свинец для радиационно-защитного сплава. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: smelters are preparing lead for radiation-shielding alloy. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_plumbum_01
    Static(238891, MS('Привезите груз к точке %s0: производство реакторных экранов ждёт свинцовое сырьё. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: reactor-shield production awaits lead feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_plumbum_02
    Static(238892, MS('Привезите груз к точке %s0: перерабатывающий участок пополняет запас свинцовой руды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a processing section is replenishing lead ore. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_plumbum_03
    Static(238893, MS('Привезите груз к точке %s0: металлурги готовят загрузку для защитных материалов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: metallurgists are preparing a charge for shielding materials. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_plumbum_04
    Static(238894, MS('Привезите груз к точке %s0: изготовителям радиационной защиты требуется новая партия свинца. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: radiation-shield manufacturers need a new lead shipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_plumbum_05
    Static(238895, MS('Пункт назначения — %s0. Здесь плавильщики готовят свинец для радиационно-защитного сплава. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, smelters are preparing lead for radiation-shielding alloy. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_plumbum_06
    Static(238896, MS('Пункт назначения — %s0. Здесь производство реакторных экранов ждёт свинцовое сырьё. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, reactor-shield production awaits lead feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_plumbum_07
    Static(238897, MS('Пункт назначения — %s0. Здесь перерабатывающий участок пополняет запас свинцовой руды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a processing section is replenishing lead ore. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_plumbum_08
    Static(238898, MS('Пункт назначения — %s0. Здесь металлурги готовят загрузку для защитных материалов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, metallurgists are preparing a charge for shielding materials. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_plumbum_09
    Static(238899, MS('Пункт назначения — %s0. Здесь изготовителям радиационной защиты требуется новая партия свинца. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, radiation-shield manufacturers need a new lead shipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_plumbum_10
    Static(238900, MS('Привезите груз к точке %s0: производство электроники пополняет запас серебра. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: electronics production is replenishing silver. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_silver_01
    Static(238901, MS('Привезите груз к точке %s0: металлургам нужно серебро для сверхпроводящих сплавов. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: metallurgists need silver for superconducting alloys. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_silver_02
    Static(238902, MS('Привезите груз к точке %s0: аффинажная линия принимает серебросодержащее сырьё. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a refining line is receiving silver-bearing feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_silver_03
    Static(238903, MS('Привезите груз к точке %s0: ювелирные мастерские готовят новую партию серебряных изделий. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: jewellery workshops are preparing a new silver batch. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_silver_04
    Static(238904, MS('Привезите груз к точке %s0: производство проводников ждёт очищенное серебро. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: conductor production awaits refined silver. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_silver_05
    Static(238905, MS('Пункт назначения — %s0. Здесь производство электроники пополняет запас серебра. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, electronics production is replenishing silver. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_silver_06
    Static(238906, MS('Пункт назначения — %s0. Здесь металлургам нужно серебро для сверхпроводящих сплавов. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, metallurgists need silver for superconducting alloys. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_silver_07
    Static(238907, MS('Пункт назначения — %s0. Здесь аффинажная линия принимает серебросодержащее сырьё. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a refining line is receiving silver-bearing feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_silver_08
    Static(238908, MS('Пункт назначения — %s0. Здесь ювелирные мастерские готовят новую партию серебряных изделий. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, jewellery workshops are preparing a new silver batch. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_silver_09
    Static(238909, MS('Пункт назначения — %s0. Здесь производство проводников ждёт очищенное серебро. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, conductor production awaits refined silver. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_silver_10
    Static(238910, MS('Привезите груз к точке %s0: обогатительная линия готовит новую партию урановой руды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: an enrichment line is preparing a new uranium ore batch. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_uranium_01
    Static(238911, MS('Привезите груз к точке %s0: производство радиоактивного топлива пополняет запас сырья. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: radioactive-fuel production is replenishing feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_uranium_02
    Static(238912, MS('Привезите груз к точке %s0: переработчики урана ждут следующую загрузку. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: uranium processors await their next charge. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_uranium_03
    Static(238913, MS('Привезите груз к точке %s0: топливный цикл требует поставки уранового сырья. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the fuel cycle requires uranium feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_uranium_04
    Static(238914, MS('Привезите груз к точке %s0: участок подготовки руды освобождён под новую партию. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the ore preparation section is ready for a new batch. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roid_uranium_05
    Static(238915, MS('Пункт назначения — %s0. Здесь обогатительная линия готовит новую партию урановой руды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, an enrichment line is preparing a new uranium ore batch. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_uranium_06
    Static(238916, MS('Пункт назначения — %s0. Здесь производство радиоактивного топлива пополняет запас сырья. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, radioactive-fuel production is replenishing feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_uranium_07
    Static(238917, MS('Пункт назначения — %s0. Здесь переработчики урана ждут следующую загрузку. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, uranium processors await their next charge. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_uranium_08
    Static(238918, MS('Пункт назначения — %s0. Здесь топливный цикл требует поставки уранового сырья. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the fuel cycle requires uranium feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_uranium_09
    Static(238919, MS('Пункт назначения — %s0. Здесь участок подготовки руды освобождён под новую партию. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the ore preparation section is ready for a new batch. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roid_uranium_10
    Static(238920, MS('Привезите груз к точке %s0: автономные добывающие установки проходят плановый ремонт. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: autonomous mining units are undergoing scheduled repairs. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roidminer_parts_01
    Static(238921, MS('Привезите груз к точке %s0: механики заменяют изношенные узлы астероидных добытчиков. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: mechanics are replacing worn asteroid-miner components. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roidminer_parts_02
    Static(238922, MS('Привезите груз к точке %s0: сервисная бригада собирает комплекты заводских запчастей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a service team is assembling factory spare-part kits. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roidminer_parts_03
    Static(238923, MS('Привезите груз к точке %s0: добывающая техника готовится к следующему рабочему циклу. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: mining machinery is preparing for its next work cycle. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roidminer_parts_04
    Static(238924, MS('Привезите груз к точке %s0: резерв деталей нужен для сокращения простоя добывающих установок. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: spare parts are needed to reduce mining-unit downtime. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_roidminer_parts_05
    Static(238925, MS('Пункт назначения — %s0. Здесь автономные добывающие установки проходят плановый ремонт. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, autonomous mining units are undergoing scheduled repairs. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roidminer_parts_06
    Static(238926, MS('Пункт назначения — %s0. Здесь механики заменяют изношенные узлы астероидных добытчиков. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, mechanics are replacing worn asteroid-miner components. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roidminer_parts_07
    Static(238927, MS('Пункт назначения — %s0. Здесь сервисная бригада собирает комплекты заводских запчастей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a service team is assembling factory spare-part kits. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roidminer_parts_08
    Static(238928, MS('Пункт назначения — %s0. Здесь добывающая техника готовится к следующему рабочему циклу. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, mining machinery is preparing for its next work cycle. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roidminer_parts_09
    Static(238929, MS('Пункт назначения — %s0. Здесь резерв деталей нужен для сокращения простоя добывающих установок. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, spare parts are needed to reduce mining-unit downtime. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_roidminer_parts_10
    Static(238930, MS('Привезите груз к точке %s0: плавильщики готовят партию вторичного металла. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: smelters are preparing a batch of recycled metal. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_scrap_metal_01
    Static(238931, MS('Привезите груз к точке %s0: производство базового сплава нуждается в металлическом ломе. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: basic-alloy production needs scrap metal. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_scrap_metal_02
    Static(238932, MS('Привезите груз к точке %s0: металл от разобранных кораблей возвращают в производственный цикл. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: metal from dismantled ships is returning to production. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_scrap_metal_03
    Static(238933, MS('Привезите груз к точке %s0: цех станционных панелей пополняет запас вторичного сырья. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the station-panel workshop is replenishing recycled feedstock. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_scrap_metal_04
    Static(238934, MS('Привезите груз к точке %s0: сортировочная линия готовит лом к переплавке. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the sorting line is preparing scrap for remelting. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_scrap_metal_05
    Static(238935, MS('Пункт назначения — %s0. Здесь плавильщики готовят партию вторичного металла. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, smelters are preparing a batch of recycled metal. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_scrap_metal_06
    Static(238936, MS('Пункт назначения — %s0. Здесь производство базового сплава нуждается в металлическом ломе. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, basic-alloy production needs scrap metal. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_scrap_metal_07
    Static(238937, MS('Пункт назначения — %s0. Здесь металл от разобранных кораблей возвращают в производственный цикл. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, metal from dismantled ships is returning to production. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_scrap_metal_08
    Static(238938, MS('Пункт назначения — %s0. Здесь цех станционных панелей пополняет запас вторичного сырья. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the station-panel workshop is replenishing recycled feedstock. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_scrap_metal_09
    Static(238939, MS('Пункт назначения — %s0. Здесь сортировочная линия готовит лом к переплавке. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the sorting line is preparing scrap for remelting. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_scrap_metal_10
    Static(238940, MS('Привезите груз к точке %s0: ремонтники заменяют повреждённую корабельную обшивку. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: repair crews are replacing damaged ship plating. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_shiphull_panels_01
    Static(238941, MS('Привезите груз к точке %s0: сборочный участок готовит корпуса небольших кораблей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: an assembly section is preparing small-ship hulls. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_shiphull_panels_02
    Static(238942, MS('Привезите груз к точке %s0: ремонтные доки пополняют запас корпусных панелей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: repair docks are replenishing hull panels. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_shiphull_panels_03
    Static(238943, MS('Привезите груз к точке %s0: изношенные секции обшивки готовят к замене. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: worn hull sections are due for replacement. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_shiphull_panels_04
    Static(238944, MS('Привезите груз к точке %s0: мастерские раскраивают панели под ремонт кораблей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: workshops are cutting panels for ship repairs. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_shiphull_panels_05
    Static(238945, MS('Пункт назначения — %s0. Здесь ремонтники заменяют повреждённую корабельную обшивку. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, repair crews are replacing damaged ship plating. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_shiphull_panels_06
    Static(238946, MS('Пункт назначения — %s0. Здесь сборочный участок готовит корпуса небольших кораблей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, an assembly section is preparing small-ship hulls. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_shiphull_panels_07
    Static(238947, MS('Пункт назначения — %s0. Здесь ремонтные доки пополняют запас корпусных панелей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, repair docks are replenishing hull panels. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_shiphull_panels_08
    Static(238948, MS('Пункт назначения — %s0. Здесь изношенные секции обшивки готовят к замене. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, worn hull sections are due for replacement. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_shiphull_panels_09
    Static(238949, MS('Пункт назначения — %s0. Здесь мастерские раскраивают панели под ремонт кораблей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, workshops are cutting panels for ship repairs. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_shiphull_panels_10
    Static(238950, MS('Привезите груз к точке %s0: плавильное оборудование готовят к плановому обслуживанию. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: smelting equipment is preparing for scheduled servicing. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_smelter_parts_01
    Static(238951, MS('Привезите груз к точке %s0: металлургический участок заменяет изношенные агрегаты. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a metallurgical section is replacing worn assemblies. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_smelter_parts_02
    Static(238952, MS('Привезите груз к точке %s0: ремонтная бригада восстанавливает оборудование плавильной линии. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a repair team is restoring smelting-line equipment. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_smelter_parts_03
    Static(238953, MS('Привезите груз к точке %s0: запасные узлы нужны между циклами переработки руды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: spare assemblies are needed between ore-processing cycles. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_smelter_parts_04
    Static(238954, MS('Привезите груз к точке %s0: механики формируют резерв деталей для плавильных установок. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: mechanics are stocking spares for smelting installations. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_smelter_parts_05
    Static(238955, MS('Пункт назначения — %s0. Здесь плавильное оборудование готовят к плановому обслуживанию. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, smelting equipment is preparing for scheduled servicing. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_smelter_parts_06
    Static(238956, MS('Пункт назначения — %s0. Здесь металлургический участок заменяет изношенные агрегаты. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a metallurgical section is replacing worn assemblies. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_smelter_parts_07
    Static(238957, MS('Пункт назначения — %s0. Здесь ремонтная бригада восстанавливает оборудование плавильной линии. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a repair team is restoring smelting-line equipment. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_smelter_parts_08
    Static(238958, MS('Пункт назначения — %s0. Здесь запасные узлы нужны между циклами переработки руды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, spare assemblies are needed between ore-processing cycles. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_smelter_parts_09
    Static(238959, MS('Пункт назначения — %s0. Здесь механики формируют резерв деталей для плавильных установок. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, mechanics are stocking spares for smelting installations. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_smelter_parts_10
    Static(238960, MS('Привезите груз к точке %s0: энергетики заменяют изношенные светочувствительные элементы. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: power crews are replacing worn photosensitive elements. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_solarplant_parts_01
    Static(238961, MS('Привезите груз к точке %s0: солнечные панели готовят к плановому обновлению. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: solar panels are preparing for scheduled renewal. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_solarplant_parts_02
    Static(238962, MS('Привезите груз к точке %s0: техники восстанавливают эффективность солнечной генерации. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: technicians are restoring solar-generation efficiency. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_solarplant_parts_03
    Static(238963, MS('Привезите груз к точке %s0: ремонтная группа собирает комплекты для обслуживания панелей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a maintenance team is assembling panel-servicing kits. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_solarplant_parts_04
    Static(238964, MS('Привезите груз к точке %s0: солнечная установка пополняет запас заводских деталей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a solar installation is replenishing factory spare parts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_solarplant_parts_05
    Static(238965, MS('Пункт назначения — %s0. Здесь энергетики заменяют изношенные светочувствительные элементы. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, power crews are replacing worn photosensitive elements. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_solarplant_parts_06
    Static(238966, MS('Пункт назначения — %s0. Здесь солнечные панели готовят к плановому обновлению. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, solar panels are preparing for scheduled renewal. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_solarplant_parts_07
    Static(238967, MS('Пункт назначения — %s0. Здесь техники восстанавливают эффективность солнечной генерации. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, technicians are restoring solar-generation efficiency. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_solarplant_parts_08
    Static(238968, MS('Пункт назначения — %s0. Здесь ремонтная группа собирает комплекты для обслуживания панелей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a maintenance team is assembling panel-servicing kits. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_solarplant_parts_09
    Static(238969, MS('Пункт назначения — %s0. Здесь солнечная установка пополняет запас заводских деталей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a solar installation is replenishing factory spare parts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_solarplant_parts_10
    Static(238970, MS('Привезите груз к точке %s0: монтажники ремонтируют наружную обшивку. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: assembly crews are repairing exterior plating. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_station_panels_01
    Static(238971, MS('Привезите груз к точке %s0: строительный участок собирает новые станционные секции. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a construction section is assembling new station sections. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_station_panels_02
    Static(238972, MS('Привезите груз к точке %s0: повреждённые стенки технических модулей требуют замены. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: damaged technical-module walls need replacement. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_station_panels_03
    Static(238973, MS('Привезите груз к точке %s0: склад ремонта конструкций пополняет запас прочных панелей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: the structural repair store is replenishing strong panels. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_station_panels_04
    Static(238974, MS('Привезите груз к точке %s0: строители готовят материал для расширения модулей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: construction crews are preparing material for module expansion. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_station_panels_05
    Static(238975, MS('Пункт назначения — %s0. Здесь монтажники ремонтируют наружную обшивку. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, assembly crews are repairing exterior plating. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_station_panels_06
    Static(238976, MS('Пункт назначения — %s0. Здесь строительный участок собирает новые станционные секции. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a construction section is assembling new station sections. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_station_panels_07
    Static(238977, MS('Пункт назначения — %s0. Здесь повреждённые стенки технических модулей требуют замены. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, damaged technical-module walls need replacement. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_station_panels_08
    Static(238978, MS('Пункт назначения — %s0. Здесь склад ремонта конструкций пополняет запас прочных панелей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, the structural repair store is replenishing strong panels. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_station_panels_09
    Static(238979, MS('Пункт назначения — %s0. Здесь строители готовят материал для расширения модулей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, construction crews are preparing material for module expansion. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_station_panels_10
    Static(238980, MS('Привезите груз к точке %s0: служба путей готовит ремонт колец торговой линии. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: lane maintenance is preparing repairs to trade-lane rings. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_tlr_parts_01
    Static(238981, MS('Привезите груз к точке %s0: повреждённые узлы торгового пути требуют замены. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: damaged trade-lane components need replacement. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_tlr_parts_02
    Static(238982, MS('Привезите груз к точке %s0: инженеры комплектуют резерв для восстановления движения. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: engineers are stocking spares to restore lane traffic. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_tlr_parts_03
    Static(238983, MS('Привезите груз к точке %s0: плановое обслуживание торговой линии ждёт запчастей. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: scheduled trade-lane servicing awaits spare parts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_tlr_parts_04
    Static(238984, MS('Привезите груз к точке %s0: ремонтная бригада восстанавливает надёжность транспортного коридора. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: a maintenance team is restoring transport-corridor reliability. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_tlr_parts_05
    Static(238985, MS('Пункт назначения — %s0. Здесь служба путей готовит ремонт колец торговой линии. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, lane maintenance is preparing repairs to trade-lane rings. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_tlr_parts_06
    Static(238986, MS('Пункт назначения — %s0. Здесь повреждённые узлы торгового пути требуют замены. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, damaged trade-lane components need replacement. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_tlr_parts_07
    Static(238987, MS('Пункт назначения — %s0. Здесь инженеры комплектуют резерв для восстановления движения. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, engineers are stocking spares to restore lane traffic. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_tlr_parts_08
    Static(238988, MS('Пункт назначения — %s0. Здесь плановое обслуживание торговой линии ждёт запчастей. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, scheduled trade-lane servicing awaits spare parts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_tlr_parts_09
    Static(238989, MS('Пункт назначения — %s0. Здесь ремонтная бригада восстанавливает надёжность транспортного коридора. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, a maintenance team is restoring transport-corridor reliability. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_tlr_parts_10
    Static(238990, MS('Привезите груз к точке %s0: заказчики ждут природную минеральную воду. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: customers await natural mineral water. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_water_extra_01
    Static(238991, MS('Привезите груз к точке %s0: салоны и рестораны пополняют запас воды из природных источников. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: lounges and restaurants are replenishing natural spring water. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_water_extra_02
    Static(238992, MS('Привезите груз к точке %s0: торговцы собирают заказы ценителей минеральной воды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: merchants are assembling orders for mineral-water enthusiasts. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_water_extra_03
    Static(238993, MS('Привезите груз к точке %s0: гостевое хозяйство готовит запас натуральной воды. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: guest services are stocking natural water. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_water_extra_04
    Static(238994, MS('Привезите груз к точке %s0: поставщики распределяют бутилированную воду между постоянными клиентами. Приёмная смена уже получила накладную и ждёт состав.', 'Deliver the cargo to %s0: suppliers are allocating bottled water to regular customers. The receiving shift has the manifest and is expecting your train.')),  # TrainCourier brief_water_extra_05
    Static(238995, MS('Пункт назначения — %s0. Здесь заказчики ждут природную минеральную воду. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, customers await natural mineral water. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_water_extra_06
    Static(238996, MS('Пункт назначения — %s0. Здесь салоны и рестораны пополняют запас воды из природных источников. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, lounges and restaurants are replenishing natural spring water. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_water_extra_07
    Static(238997, MS('Пункт назначения — %s0. Здесь торговцы собирают заказы ценителей минеральной воды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, merchants are assembling orders for mineral-water enthusiasts. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_water_extra_08
    Static(238998, MS('Пункт назначения — %s0. Здесь гостевое хозяйство готовит запас натуральной воды. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, guest services are stocking natural water. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_water_extra_09
    Static(238999, MS('Пункт назначения — %s0. Здесь поставщики распределяют бутилированную воду между постоянными клиентами. Диспетчер выделил место для приёма этой партии.', 'Your destination is %s0. Here, suppliers are allocating bottled water to regular customers. Dispatch has reserved space to receive this shipment.')),  # TrainCourier brief_water_extra_10
    Static(238270, MS('Диспетчер грузовых перевозок', 'Freight dispatcher')),  # TrainCourier title
    Static(238271, MS('Совершите стыковку с локомотивом.', 'Dock with the locomotive.')),  # TrainCourier board
    Static(238272, MS('Подцепите назначенный состав.', 'Couple the assigned wagons.')),  # TrainCourier pickup
    Static(238273, MS('Привезите груз к точке %s0 и отцепите состав.', 'Deliver the cargo to %s0 and uncouple the train.')),  # TrainCourier deliver
    Static(238274, MS('Припаркуйте локомотив в отмеченном месте у базы %s0.', 'Park the locomotive at the marked berth near %s0.')),  # TrainCourier park
    Static(238275, MS('Доставка оплачена. Продолжить работу?', 'Delivery paid. Continue working?')),  # TrainCourier continue
    Static(238276, MS('Вылетите в космос.', 'Launch into space.')),  # TrainCourier launch
    Static(238277, MS('Груз отцеплен. Подцепите его обратно.', 'Cargo detached. Couple the wagons again.')),  # TrainCourier recover
    Static(238278, MS('Есть работа для машиниста. Выберите начальный состав; каждый рейс оплачивается отдельно.', 'We need a train driver. Choose your starting train; each delivery is paid separately.')),  # TrainCourier offer
    Static(238279, MS('Берусь: 2 вагона.', 'Start with 2 wagons.')),  # TrainCourier accept
    Static(238280, MS('Берусь: 10 вагонов.', 'Start with 10 wagons.')),  # TrainCourier accept_10
    Static(238281, MS('Берусь: 20 вагонов.', 'Start with 20 wagons.')),  # TrainCourier accept_20
    Static(238282, MS('Не сейчас.', 'Not now.')),  # TrainCourier decline
    # Port UI: HUD and preferences. MS(Russian, English); keep numeric IDs stable.
    Static(238227, MS('Интерфейс', 'Interface')),  # Interface
    Static(238228, MS('Общее', 'General')),  # GeneralTab
    Static(238269, MS('Торговля', 'Trade')),  # TradeTab
    Static(239600, MS('Транспорт принят. Можете продолжать полёт на своём корабле.', 'Transport checked in. You may continue in your own ship.')),  # TradeReturned
    Static(239601, MS('Для сдачи подведите весь состав к терминалу.', 'Bring the entire train within range of the terminal.')),  # TradeReturnAll
    Static(239602, MS('Перед возвратом транспорта разгрузите его.', 'Please unload your transport before returning it.')),  # TradeReturnLoaded
    Static(239603, MS('Замена подтверждена. Новый транспорт прибыл.', 'Replacement confirmed. Your new transport has arrived.')),  # TradeReplacement
    Static(239604, MS('Вернитесь к транспорту или сдайте его на терминале.', 'Return to your transport or check it in at a terminal.')),  # TradeAbandonWarning
    Static(239605, MS('Время вышло. Транспорт списан за невозврат.', 'Time is up. Your transport has been written off.')),  # TradeAbandoned
    Static(239606, MS('Потеря транспорта зарегистрирована.', 'The loss of your transport has been recorded.')),  # TradeDestroyed
    Static(239607, MS('Срок доставки истёк. Завершите рейс.', 'The delivery is overdue. Please complete your run.')),  # TradeOverdue
    Static(239608, MS('Заказ простаивает. Зарегистрировано нарушение.', 'The shipment is overdue for service. A violation has been recorded.')),  # TradeIdleVoice
    Static(239609, MS('Партия принята. Аванс перечислен.', 'Shipment received. Your advance has been transferred.')),  # TradeAdvanceVoice
    Static(239610, MS('При приёмке обнаружены повреждения груза.', 'The receiving crew found damaged cargo.')),  # TradeDamage
    Static(239611, MS('Зарегистрирована потеря груза.', 'Cargo loss confirmed.')),  # TradeMissing
    Static(239612, MS('Возмещение принято. Часть торговой репутации восстановлена.', 'Payment accepted. Some of your trade reputation has been restored.')),  # TradeSettled
    Static(239613, MS('Ваш торговый класс повышен. Доступен новый транспорт.', 'Your trade class has increased. New transports are available.')),  # TradePromoted
    Static(239614, MS('Для лицензии нужна более высокая торговая репутация.', 'You need a better trade reputation to get a license.')),  # TradeRejected
    Static(239615, MS('Сделка состоялась. Ваша торговая репутация улучшена.', 'Deal done. Your trade reputation has improved.')),  # TradeRepaired
    Static(239616, MS('Рейс завершён с недостачей. Расчёт произведён.', 'Delivery closed with missing cargo. Your payment has been processed.')),  # TradeFinalShort
    Static(239617, MS('Срок доставки скоро истечёт.', 'The delivery deadline is approaching.')),  # TradeShortTime
    Static(239618, MS('При замене несданного транспорта будет выписан штраф.', 'Replacing an outstanding transport will incur a penalty.')),  # TradeReplaceAsk
    Static(239619, MS('Можете сдать пустой транспорт на терминале.', 'You can now return your empty transport at the terminal.')),  # TradeReturnReady
    Static(239620, MS('Рейс', 'Freight')),  # TradeFlight
    Static(239621, MS('Сдать транспорт', 'Return transport')),  # TradeReturn
    Static(239622, MS('Сначала завершите текущую операцию или рейс.', 'Finish the current operation or contract first.')),  # TradeBusy
    Static(239623, MS('Срок доставки  %ls', 'Delivery time  %ls')),  # TradeDeadline
    Static(239624, MS('Срок истёк', 'Overdue')),  # TradeExpired
    Static(239625, MS('%ls · %ls (%u)', '%ls · %ls (%u)')),  # TradeTarget
    Static(239626, MS('Торговая репутация  %d / %d', 'Trade reputation  %d / %d')),  # TradeRating
    Static(239627, MS('Для лицензии нужно  %d', 'License requires  %d')),  # TradeRequired
    Static(239628, MS('Торговый класс  %u  ·  до %u мест', 'Trade class  %u  ·  up to %u slots')),  # TradeLevel
    Static(239629, MS('Опыт  %d / %d  ·  далее %u мест', 'XP  %d / %d  ·  next %u slots')),  # TradeExperience
    Static(239630, MS('Высший класс', 'Maximum class')),  # TradeHighest
    Static(239631, MS('Лицензия · %ls', 'License · %ls')),  # TradeIssuer
    Static(239632, MS('Простой  %ls', 'Idle  %ls')),  # TradeIdle
    Static(239633, MS('До списания  %ls', 'Return within  %ls')),  # TradeLeft
    Static(239634, MS('Транспорт в работе', 'Transport in use')),  # TradeDriving
    Static(239635, MS('Транспорт сдан', 'Transport returned')),  # TradeParked
    Static(239636, MS('Транспорт · %ls', 'Transport · %ls')),  # TradeLocation
    Static(239637, MS('Вызвать транспорт', 'Call transport')),  # TradeCall
    Static(239638, MS('Возместить', 'Compensate')),  # TradePay
    Static(239639, MS('Посредник', 'Broker')),  # TradeBroker
    Static(239640, MS('Назад', 'Back')),  # TradeBack
    Static(239641, MS('Подтвердить', 'Confirm')),  # TradeConfirm
    Static(239642, MS('Назад', 'Previous')),  # TradePrevious
    Static(239643, MS('Далее', 'Next')),  # TradeNext
    Static(239644, MS('Нарушений нет', 'No violations')),  # TradeNoFines
    Static(239645, MS('Штраф %u из %u  ·  рейс %u', 'Fine %u of %u  ·  trip %u')),  # TradeRecord
    Static(239646, MS('Репутация −%d   ·   Фракция −%.3f', 'Reputation −%d   ·   Faction −%.3f')),  # TradeChange
    Static(239647, MS('%d кредитов  ·  вернуть %d очк.', '%d credits  ·  restore %d pts')),  # TradePrice
    Static(239648, MS('Оплачено  ·  возвращено %d очк.', 'Paid  ·  restored %d pts')),  # TradeCompensated
    Static(239649, MS('Недостаточно кредитов', 'Insufficient credits')),  # TradeNoFunds
    Static(239650, MS('Условия изменились или действие недоступно.', 'Conditions have changed or action unavailable.')),  # TradeInvalid
    Static(239651, MS('Операция выполнена', 'Operation complete')),  # TradeDone
    Static(239652, MS('Запрос принят. Дождитесь пересадки.', 'Request accepted. Await transfer.')),  # TradeQueued
    Static(239653, MS('Нет активного заказа', 'No active contract')),  # TradeNoJob
    Static(239654, MS('Грузовая накладная', 'Cargo manifest')),  # TradeManifest
    Static(239655, MS('На борту %u / %u  ·  сдано %u / %u', 'Aboard %u / %u  ·  delivered %u / %u')),  # TradeCargo
    Static(239656, MS('Авансы  %d / %d', 'Advances  %d / %d')),  # TradeAdvance
    Static(239657, MS('За последнюю точку  %d', 'Final stop  %d')),  # TradeFinal
    Static(239658, MS('Получено за рейс  %d', 'Trip earnings  %d')),  # TradeReceived
    Static(239659, MS('%ls%u. %ls · %ls · %ls', '%ls%u. %ls · %ls · %ls')),  # TradeStop
    Static(239660, MS('%ls   %u / %u', '%ls   %u / %u')),  # TradeLot
    Static(239661, MS('Потеряно %u  ·  повреждено %u', 'Lost %u  ·  damaged %u')),  # TradeShort
    Static(239662, MS('Вознаграждение  %d', 'Contract reward  %d')),  # TradeOffer
    Static(239663, MS('%ls  ·  %u мест', '%ls  ·  %u slots')),  # TradeShip
    Static(239664, MS('Старый транспорт будет списан.', 'The old transport will be written off.')),  # TradeReplace
    Static(239665, MS('Груз под списание  %u', 'Containers to write off  %u')),  # TradeRisk
    Static(239666, MS('Подтвердить оплату?', 'Confirm payment?')),  # TradeQuestion
    Static(239667, MS('Восстановить до допуска', 'Restore to license threshold')),  # TradeToLicense
    Static(239668, MS('Восстановить до обычного уровня', 'Restore to standard rating')),  # TradeToNormal
    Static(239669, MS('Восстановить рейтинг поможет посредник в баре фрипорта.', 'A broker in a freeport bar can repair your trade rating.')),  # TradeFreeports
    Static(239670, MS('Срыв срока или отказ', 'Delay or cancellation')),  # TradePenaltyTime
    Static(239671, MS('Повреждение груза', 'Damaged cargo')),  # TradePenaltyDamage
    Static(239672, MS('Утрата груза', 'Lost cargo')),  # TradePenaltyLoss
    Static(239673, MS('Принудительная замена', 'Forced replacement')),  # TradePenaltyReplace
    Static(239674, MS('Уничтожение транспорта', 'Transport destroyed')),  # TradePenaltyDestroy
    Static(239675, MS('Невозврат транспорта', 'Transport not returned')),  # TradePenaltyAbandon
    Static(239676, MS('Утрата и порча груза', 'Lost and damaged cargo')),  # TradePenaltyCargo
    Static(239677, MS('Просрочка  %ls', 'Overdue  %ls')),  # TradeLate
    Static(239678, MS('Транспорт оставлен без присмотра', 'Transport left unattended')),  # TradeWarning
    Static(239679, MS('Выдача без штрафа', 'No replacement penalty')),  # TradeFree
    Static(239680, MS('Подробности рейса', 'Flight details')),  # TradeMore
    Static(239681, MS('Для вызова свяжитесь с терминалом', 'Hail a terminal to request transport')),  # TradeNoLease
    Static(239682, MS('Репутация  %d → %d', 'Reputation  %d → %d')),  # TradeRepair
    Static(239683, MS('Штрафы рейса  %u  ·  потеря очков  %d', 'Trip fines  %u  ·  reputation loss  %d')),  # TradeFlightFine
    Static(239684, MS('На карте', 'Map')),  # TradeShowMap
    Static(239685, MS('Оформите лицензию у торговца.', 'Get a license from a trader.')),  # TradeNeedLicense
    Static(239686, MS('Лицензия недоступна', 'License unavailable')),  # TradeAccess
    Static(239687, MS('Доступ к лицензии открыт', 'License available')),  # TradeReady
    Static(239688, MS('%ls · %ls', '%ls · %ls')),  # TradeShipment
    Static(239689, MS('Выйти', 'Exit')),  # TradeExit
    Static(239690, MS('Торговый рейс', 'Trade contract')),  # TradeTitle
    Static(239691, MS('Выберите транспорт и подтвердите вызов.', 'Choose a transport and confirm dispatch.')),  # TradeCallHint
    Static(239692, MS('Выбор %u из %u', 'Option %u of %u')),  # TradeSelected
    Static(239693, MS('Сдайте пустой транспорт через связь с терминалом.', 'Hail the terminal to return your empty transport.')),  # TradeReturnHint
    Static(239694, MS('Возмещение %d  ·  возврат %d очк.', 'Compensation %d  ·  restore %d pts')),  # TradeShipFine
    Static(239695, MS('Рейс завершён', 'Trip completed')),  # TradeTripComplete
    Static(239696, MS('Рейс прерван', 'Trip interrupted')),  # TradeTripFailed
    Static(239697, MS('Активный заказ', 'Active contract')),  # TradeActive
    Static(239698, MS('Получить', 'Pick up')),  # TradePickup
    Static(239699, MS('Сдать', 'Deliver')),  # TradeDeliver
    Static(239700, MS('Верните транспорт или подтвердите замену.', 'Return the transport or confirm replacement.')),  # TradeHold
    Static(239701, MS('Возмещение за груз  %d кредитов', 'Cargo compensation  %d credits')),  # TradeCargoCost
    Static(239702, MS('Последняя партия будет потеряна. Рейс завершится без финальной выплаты.', 'The last shipment will be lost. The run will end without the final payment.')),  # TradeForfeit
    Static(239703, MS('ТОРГОВАЯ КАРЬЕРА', 'TRADE CAREER')),  # TradeCareer
    Static(239704, MS('Репутация', 'Reputation')),  # TradeReputation
    Static(239705, MS('Класс', 'Class')),  # TradeRank
    Static(239706, MS('Торговый класс', 'Trade class')),  # TradeTradeRank
    Static(239707, MS('Допуск %d', 'Min. %d')),  # TradeMinRep
    Static(239708, MS('Опыт', 'XP')),  # TradeXp
    Static(239709, MS('Мест', 'Slots')),  # TradeSlots
    Static(239710, MS('За рейс', 'Per run')),  # TradePerTrip
    Static(239711, MS('Классы', 'Classes')),  # TradeRankTable
    Static(239712, MS('ЛИЦЕНЗИЯ', 'LICENSE')),  # TradePermit
    Static(239713, MS('Доступна', 'Available')),  # TradeOpen
    Static(239714, MS('Отказ', 'Denied')),  # TradeBlocked
    Static(239715, MS('Выдала', 'Issued by')),  # TradeLicenseBy
    Static(239716, MS('Не оформлена', 'Not issued')),  # TradeNoIssuer
    Static(239717, MS('Транспорт', 'Transport')),  # TradeTransport
    Static(239718, MS('До списания', 'Return in')),  # TradeUntilReturn
    Static(239719, MS('Система', 'System')),  # TradeSystem
    Static(239720, MS('РЕЙС', 'CONTRACT')),  # TradeContract
    Static(239721, MS('Штрафы', 'Fines')),  # TradeFines
    Static(239722, MS('Очки', 'Points')),  # TradePoints
    Static(239723, MS('Сумма', 'Amount')),  # TradeAmount
    Static(239724, MS('Оплачен', 'Paid')),  # TradePaid
    Static(239725, MS('Получено', 'Received')),  # TradePaidOut
    Static(239726, MS('Нет', 'None')),  # TradeNone
    Static(239727, MS('За штурвалом', 'In control')),  # TradeAtWheel
    Static(239728, MS('Заказ не выбран', 'No active order')),  # TradeNoContracts
    Static(239729, MS('Награда', 'Reward')),  # TradeFullReward
    Static(239730, MS('Аванс', 'Advance')),  # TradeAdvancePay
    Static(239731, MS('Финал', 'Final')),  # TradeFinalPay
    Static(239732, MS('Расчёт', 'Payment')),  # TradeSummary
    Static(239733, MS('Маршрут', 'Route')),  # TradeItinerary
    Static(239734, MS('Сдано', 'Delivered')),  # TradeDelivered
    Static(239735, MS('На борту', 'On board')),  # TradeOnboard
    Static(239736, MS('Лимит времени', 'Time limit')),  # TradeDeadlineLabel
    Static(239737, MS('Опоздание', 'Overdue')),  # TradeDelayLabel
    Static(239738, MS('Трюм пуст', 'Hold empty')),  # TradeNoCargo
    Static(239739, MS('НАРУШЕНИЕ', 'VIOLATION')),  # TradePenalty
    Static(239740, MS('Фракция', 'Faction')),  # TradeFaction
    Static(239741, MS('Ущерб', 'Loss')),  # TradeRepCost
    Static(239742, MS('Возврат', 'Recovery')),  # TradeRefund
    Static(239743, MS('Стоимость', 'Cost')),  # TradeCost
    Static(239744, MS('ПОСРЕДНИК', 'BROKER')),  # TradeBrokerTitle
    Static(239745, MS('Ищите посредника в баре фрипорта', 'Visit a broker in a freeport bar')),  # TradePermitLevel
    Static(239746, MS('До нормы', 'To standard')),  # TradeNormalLevel
    Static(239747, MS('ТРАНСПОРТ', 'TRANSPORT')),  # TradePickShip
    Static(239748, MS('Вызвать', 'Dispatch')),  # TradeCallShort
    Static(239749, MS('ЗАМЕНА ТРАНСПОРТА', 'REPLACEMENT')),  # TradeReplaceTitle
    Static(239750, MS('Вместимость', 'Capacity')),  # TradeCapacity
    Static(239751, MS('Выбран', 'Selected')),  # TradeSelectedHull
    Static(239752, MS('Вагонов', 'Cars')),  # TradeCars
    Static(239753, MS('Доступ открыт', 'Unlocked')),  # TradeClassAccess
    Static(239754, MS('Нужно опыта', 'XP required')),  # TradeClassLock
    Static(239755, MS('Штраф № %u', 'Fine no. %u')),  # TradeFineNumber
    Static(239756, MS('КЛАСС %ls', 'CLASS %ls')),  # TradeClassTitle
    Static(239757, MS('НАКЛАДНАЯ', 'MANIFEST')),  # TradeCargoTitle
    Static(239758, MS('Сектор', 'Sector')),  # TradeSector
    Static(239759, MS('Утрата', 'Lost')),  # TradeLoss
    Static(239760, MS('Порча', 'Damaged')),  # TradeBroken
    Static(239761, MS('К списанию', 'Write-off')),  # TradeWithdraw
    Static(239762, MS('ШТРАФЫ', 'FINES')),  # TradeOffence
    Static(239763, MS('Далее', 'Continue')),  # TradeContinue
    Static(239764, MS('Завершён', 'Complete')),  # TradeComplete
    Static(239765, MS('Прерван', 'Cancelled')),  # TradeInterrupted
    Static(239766, MS('Система', 'System')),  # TradeSystemMap
    Static(239767, MS('Описание', 'Briefing')),  # TradeContractInfo
    Static(239768, MS('Поезд · %u ваг.', 'Train · %u cars')),  # TradeTrainName
    Static(239769, MS('Действует', 'Active')),  # TradeActivePermit
    Static(239770, MS('Как получить ключ?', 'How do I get the key?')),  # KeyHelp
    Static(238229, MS('Навигация', 'Navigation')),  # NavigationTab
    Static(238230, MS('Автопоказ радара', 'Show radar automatically')),  # RadarAuto
    Static(238231, MS('Автоматически открывать статус врага', 'Open enemy status automatically')),  # TargetAutoOpen
    Static(238232, MS('Автоматически показывать статус корабля', 'Show ship status automatically')),  # HealthAutoOpen
    Static(238233, MS('Включить автотурели', 'Enable auto turrets')),  # AutoTurrets
    Static(238234, MS('Резерв энергии автотурелей', 'Auto turret energy reserve')),  # AutoTurretReserve
    Static(238235, MS('Генератор маршрута', 'Route generator')),  # RouteGenerator
    Static(238236, MS('Автопролёт маршрута по F2', 'Follow route with F2')),  # RouteFollowF2
    Static(238237, MS('Автостыковка с базами', 'Auto-dock with bases')),  # AutoDock
    Static(238238, MS('Наклон HUD', 'HUD tilt')),  # HudTilt
    Static(238239, MS('Кнопки в статусе корабля', 'Ship status buttons')),  # ShipStatusButtons
    Static(238240, MS('Автовыбор элементов крупных кораблей', 'Capship subtarget autoselect')),  # CapshipAutoselect
    Static(238241, MS('Анимация крыльев на круизе', 'Wing animation in cruise')),  # CruiseWingAnimation
    Static(238380, MS('Складывать крылья при стыковке', 'Fold wings when docking')),  # FoldWingsOnDock
    Static(238381, MS('Раскладывать крылья при взлёте', 'Extend wings on launch')),  # ExtendWingsOnLaunch
    Static(238392, MS('Вид корабля на базе', 'Ship view at base')),  # BaseShipView
    Static(238393, MS('Сложенный', 'Folded')),  # BaseShipFolded
    Static(238394, MS('Разложенный', 'Extended')),  # BaseShipExtended
    Static(238242, MS('Анимация корабля', 'Ship animation')),  # ShipAnimation
    Static(238243, MS('Группы орудий', 'Weapon groups')),  # WeaponGroups
    Static(238244, MS('Стандартный', 'Standard')),  # Standard
    Static(238245, MS('Обход препятствий', 'Avoid obstacles')),  # AvoidObstacles
    Static(238246, MS('Нет', 'No')),  # RadarNever
    Static(238247, MS('При появлении любой цели', 'When any contact appears')),  # RadarAnyContact
    Static(238248, MS('При появлении противника', 'When an enemy appears')),  # RadarEnemy
    Static(238249, MS('Не удалось сохранить настройки', 'Could not save settings')),  # SettingsSaveFailed
    Static(238250, MS('Недоступно', 'Unavailable')),  # Unavailable
    Static(238251, MS('Тени', 'Shadows')),  # GraphicsShadows
    Static(238252, MS('Рельеф в космосе', 'Space surface relief')),  # GraphicsSurfaceRelief
    Static(238253, MS('Блики в космосе', 'Space highlights')),  # GraphicsHighlights
    Static(238254, MS('Отражения в космосе', 'Space reflections')),  # GraphicsReflections
    Static(238255, MS('Анизотропная фильтрация', 'Anisotropic filtering')),  # GraphicsAnisotropy
    Static(238256, MS('Сглаживание', 'Antialiasing')),  # GraphicsAntialiasing
    Static(238257, MS('Объёмные туманности', 'Volumetric nebulae')),  # GraphicsNebulae
    Static(238258, MS('Вертикальная синхронизация', 'Vertical sync')),  # GraphicsVsync
    Static(238259, MS('Лимит FPS', 'FPS limit')),  # GraphicsFpsLimit
    Static(238260, MS('Выкл', 'Off')),  # GraphicsOff
    Static(238261, MS('Вкл', 'On')),  # GraphicsOn
    Static(238262, MS('Низкое', 'Low')),  # GraphicsLow
    Static(238263, MS('Среднее', 'Medium')),  # GraphicsMedium
    Static(238264, MS('Высокое', 'High')),  # GraphicsHigh
    Static(238265, MS('Изменения вступят в силу после перезапуска игры', 'Changes take effect after restarting the game')),  # GraphicsRestartPending
    Static(238266, MS('Эти настройки применяются после перезапуска игры', 'These settings apply after restarting the game')),  # GraphicsRestartHint

    Static(238226, MS('Нажми Enter, чтобы пропустить катсцену', 'Press Enter to skip the cutscene')),  # CutsceneSkipPrompt
    Static(238225, MS('Список целей', 'Target list')),  # TargetList
    # HUD: Targeting / Health. MS(Russian, English); keep numeric IDs stable.
    Static(238200, MS('Показать/скрыть окно цели', 'Show/hide target window')),  # TargetWindow
    Static(238201, MS('Зафиксировать состояние окна цели', 'Lock target window open/closed state')),  # TargetLock
    Static(238202, MS('Разрешить автоматическое открытие и скрытие окна цели', 'Enable automatic target window opening and hiding')),  # TargetUnlock
    Static(238203, MS('Включить выбор деталей под курсором', 'Enable subsystem selection under the cursor')),  # AutoselectEnable
    Static(238204, MS('Отключить выбор деталей под курсором', 'Disable subsystem selection under the cursor')),  # AutoselectDisable
    Static(238205, MS('Цель: стандартный вид', 'Target: standard view')),  # TargetVanilla
    Static(238206, MS('Цель: вписать в окно', 'Target: fit to window')),  # TargetFit
    Static(238207, MS('Цель: вид сверху', 'Target: top view')),  # TargetTop
    Static(238208, MS('Цель: вид справа', 'Target: right view')),  # TargetRight
    Static(238209, MS('Закрыть окно цели', 'Close target window')),  # TargetClose
    Static(238210, MS('Показать/скрыть состояние корабля', 'Show/hide ship status')),  # HealthWindow
    Static(238211, MS('Запретить открытие окна при повреждениях', 'Disable opening on ship damage')),  # HealthLock
    Static(238212, MS('Разрешить открытие окна при повреждениях', 'Enable opening on ship damage')),  # HealthUnlock
    Static(238213, MS('Сложить/разложить крылья', 'Fold/unfold wings')),  # WingPlay
    Static(238214, MS('Продолжить движение крыльев', 'Resume wing animation')),  # WingResume
    Static(238215, MS('Приостановить движение крыльев', 'Pause wing animation')),  # WingPause
    Static(238216, MS('Отключить автоматическое движение крыльев на круизе', 'Disable automatic cruise wing animation')),  # WingLock
    Static(238217, MS('Включить автоматическое движение крыльев на круизе', 'Enable automatic cruise wing animation')),  # WingUnlock
    Static(238218, MS('Корабль: вид сверху', 'Ship: top view')),  # HealthTop
    Static(238219, MS('Корабль: вид слева', 'Ship: left view')),  # HealthLeft
    Static(238220, MS('Закрыть окно состояния корабля', 'Close ship status window')),  # HealthClose
    Static(238221, MS('Группа орудий 1', 'Weapon group 1')),  # WeaponGroup1
    Static(238222, MS('Группа орудий 2', 'Weapon group 2')),  # WeaponGroup2
    Static(238223, MS('Группа орудий 3', 'Weapon group 3')),  # WeaponGroup3
    Static(238224, MS('Показать список орудий', 'Show weapon list')),  # WeaponList

    # Static(196850, 'Рейнландская империя'),
    # Static(196851, 'Промышленность Дауманн'),
    # Static(196852, 'Гессенцы'),
    # Static(196853, 'Республика Либерти'),
    # Static(196854, 'Корпорация ДипСпейс'),
    # Static(196855, 'Бродяги Либерти'),
    # Static(196856, 'Королевство Бретония'),
    # Static(196857, 'Королевские перевозки'),
    # Static(196858, 'Ирландская республиканская армия'),
    # Static(196859, 'Сёгунат Кусари'),
    # Static(196860, 'Киширо'),
    # Static(196861, 'Клан Синоби'),
    # Static(196862, 'Испанские Корсары'),
    # Static(196863, 'Испанские Изгои'),
    # Static(196864, 'Гильдия наёмников'),
    # Static(196865, 'Торговая федерация'),
    # Static(196866, 'Пираты'),
    # Static(196867, 'Отшельники'),
    # Static(196868, 'Банда Старлайна'),
    # Static(196869, 'Номады'),
    # Static(196870, 'Служба безопасности Альянса'),
    # Static(196871, 'Орден'),
    # Static(196878, 'Мусорщики'),
    # Static(196885, 'Люди Дитриха'),
    # Static(196886, 'РЕЙНЛАНД'),
    # Static(196887, 'ЛИБЕРТИ'),
    # Static(196888, 'БРЕТОНИЯ'),
    # Static(196889, 'КУСАРИ'),
    #
    # Static(210100, 'Рейнландская империя'),
    # Static(210101, 'Промышленность Дауманн'),
    # Static(210102, 'Гессенцы'),
    # Static(210103, 'Республика Либерти'),
    # Static(210104, 'Корпорация ДипСпейс'),
    # Static(210105, 'Бродяги Либерти'),
    # Static(210106, 'Королевство Бретония'),
    # Static(210107, 'Королевские перевозки'),
    # Static(210108, 'Ирландская республиканская армия'),
    # Static(210109, 'Сёгунат Кусари'),
    # Static(210110, 'Киширо'),
    # Static(210111, 'Клан Синоби'),
    # Static(210112, 'Испанские Корсары'),
    # Static(210113, 'Испанские Изгои'),
    # Static(210114, 'Гильдия наёмников'),
    # Static(210115, 'Торговая федерация'),
    # Static(210116, 'Пираты'),
    # Static(210117, 'Номады'),
    # Static(210120, 'Банда Старлайна'),
    # Static(210122, 'Служба безопасности Альянса'),
    # Static(210123, 'Орден'),
    # Static(210121, 'Мусорщики'),
    # Static(210124, 'Люди Дитриха'),
    #
    # Static(210300, 'Рейнланд'),
    # Static(210301, 'Дауманн'),
    # Static(210302, 'Гессенцы'),
    # Static(210303, 'Либерти'),
    # Static(210304, 'ДипСпейс'),
    # Static(210305, 'Бродяги'),
    # Static(210306, 'Бретония'),
    # Static(210307, 'Королевские перевозки'),
    # Static(210308, 'ИРА'),
    # Static(210309, 'Кусари'),
    # Static(210310, 'Киширо'),
    # Static(210311, 'Синоби'),
    # Static(210312, 'Корсары'),
    # Static(210313, 'Изгои'),
    # Static(210314, 'Наёмники'),
    # Static(210315, 'Торговцы'),
    # Static(210316, 'Пираты'),
    # Static(210320, 'Старлайн'),
    # Static(210317, 'Номады'),
    # Static(210322, 'СБА'),
    # Static(210323, 'Орден'),
    # Static(210330, 'Мусорщики'),
    # Static(210337, 'Люди Дитриха'),

    Static(190000, MS('РЕЙНЛАНД', 'RHEINLAND')),
    Static(190001, MS('ЛИБЕРТИ', 'LIBERTY')),
    Static(190002, MS('БРЕТОНИЯ', 'BRETONIA')),
    Static(190003, MS('КУСАРИ', 'KUSARI')),



    Static(238100, MS('Гиперврата в Большой Омикрон', 'Jumpgate to Omicron Major')),
    Static(238101, MS('Гиперврата в Малый Омикрон', 'Jumpgate to Omicron Minor')),
    Static(238102, MS('Гиперврата на Мальту', 'Jumpgate to Malta')),
    Static(238103, MS('Гипердыра в Омегу-13', 'Jumphole to Omega-13')),
    Static(238104, MS('Планета Мальта', 'Planet Malta')),
    Static(238105, MS('Станция Гавана', "Havana Station")),
    Static(238106, MS('Фрипорт Тринидад', 'Freeport Trinidad')),
    Static(238107, MS('Планета Эрбо', 'Planet Erba')),
    Static(238108, MS('Планета Тахо', 'Planet Tahoe')),
    Static(238109, MS('База Тортуга', 'Tortuga Base')),
    Static(238110, MS('Станция Замора', 'Zamora Station')),
    Static(238111, MS('Платформа Магента', 'Magentha Platform')),
    Static(238112, MS('Планета Теруэл', 'Planet Teruel')),
    Static(238115, MS('Чёрная дыра', 'Black hole')),
    Static(238116, MS('Звезда', 'Star')),
    Static(238117, MS('Стыковочное кольцо', 'Docking ring')),
    Static(238118, MS('Стыковочный узел', 'Docking point')),

    Static(238119, MS('Гипердыра в Сигму-8', 'Jumphole to Sigma-8')),

    Static(238120, MS('Турель', 'Turret')),
    Static(238121, MS('Торпедная установка', 'Torpedo Launcher')),
    Static(238122, MS('Торпеда', 'Torpedo')),
    Static(238123, MS('Бомба', 'Bomb')),
    Static(238124, MS('ЭМИ', 'EMI')),

    Static(238125, MS('База Рапануи', 'Rapa Nui Base')),
    Static(238126, MS('Аванпост', 'Outpost')),
    Static(238127, MS('Орудийная платформа', 'Weapon platform')),
    Static(238128, MS('Станция Страсбург', 'Strasbourg station')),
    Static(238129, MS('Станция Вена', 'Vienna station')),
    Static(238130, MS('Гипервата в Вавилон', 'Jumpgate to Babylon')),
    Static(238131, MS('Гипервата в Омегу-7', 'Jumpgate to Omega-7')),
    Static(238132, MS('Гипервата в Сириус', 'Jumpgate to Sirius')),
    Static(238133, MS('Гипервата в Энтерпрайз', 'Jumpgate to Enterprise')),
    Static(238134, MS('Гипервата в Вену', 'Jumpgate to Vienna')),

    Static(238135, MS('Планета Терра', 'Planet Terra')),
    Static(238136, MS('Верфь Ордена', 'Order\'s Shipyard')),
    Static(238137, MS('Терраформирующая станция', 'Terraforming station')),
    Static(238138, MS('Станция Вавилон', 'Babylon station')),
    Static(238139, MS('Логово Номадов', 'Nomad Lair')),
    Static(238140, MS('Шлюз Логова Номадов', 'Nomad Lair Airlock')),
    Static(238141, MS('Обломки корабля', 'Ship Wreck')),
    Static(238142, MS('Исследовательская станция', 'Research station')),
    Static(238143, MS('Станция Энтерпрайз', 'Enterprise station')),
    Static(238144, MS('Станция Прометей', 'Prometheus station')),
    Static(238145, MS('Гипердыра в Тау-44', 'Jumphole to Tau-44')),
    Static(238146, MS('Линкор Либерти', 'Liberty Dreadnought')),

    Static(238150, MS(
        ('Торговые линии используются для ускорения торговых маршрутов. Они позволяют разгоняться до внушительных скоростей, но с учетом, что надо лететь только по указанной траектории. '
        ' Это делает все торговые маршруты в Сириусе гораздо быстрее, но имеет негативный эффект в том плане, что торговые линии являются предметом интереса различных пиратов. При этом сам торговые пути достигли максимума своего развития даже в текущем виде. '
         'В Либерти были разработаны более современные торговые линии, но они так и не вошли в серию, т.к. к тому моменту уже были улучшены круизные двигатели обычных кораблей и замена торговых линий на более современную версию стало не целесообразным.'),
        ('Trade lanes are used to accelerate trade routes. They allow travel at impressive speeds, but only along a fixed trajectory. '
         'This makes all trade routes in Sirius much faster, but has the negative effect of making trade lanes a target for various pirates. Yet, the trade routes themselves have reached the peak of their development even in their current form. '
         'In Liberty, more modern trade lanes were developed, but they never entered series production because, by that time, the cruise engines of regular ships had already been improved, making the replacement of trade lanes with a more modern version impractical.')
    )),
    Static(238151, MS('Торговая линия', 'Trade Lane')),

    Static(238152, MS(
        'Стыковочный пирс предназначен для крупных кораблей, планирующих получить обслуживание с помощью персонала с планеты. Например, пришвартованные транспорты ожидают, как будут разгружены или загружены новыми товарами.',
        'The docking pier is intended for large ships planning to receive service from planet-side personnel. For example, docked transports await being unloaded or loaded with new goods.'
    )),
    Static(238153, MS(
        'Гиперврата – основное средство перемещения между системами. Личные варп-двигатели так и не смогли дойти до достаточно малого размера, чтобы их можно было легко устанавливать на малые корабли. Гиперврата в свою очередь позволяют абсолютно любому кораблю переместиться в соседнюю систему, поэтому еще долго не потеряют свою популярность.    ',
        'Hyperspace gates are the primary means of travel between systems. Personal warp drives never achieved a sufficiently small size to be easily installed on small ships. Hyperspace gates, in turn, allow absolutely any ship to travel to a neighboring system, thus they will not lose their popularity for a long time.'
    )),
    Static(238154, MS(
        'Гипераномалии являются менее стабильными аналогами гиперврат, и по большей части используются пиратами и корсарами. Для активации гипераномалий нужно куда меньше средств, но только некоторые из них могут доставить в нужное место.',
        'Hyperspace anomalies are less stable analogues of hyperspace gates, and are mostly used by pirates and corsairs. Activating hyperspace anomalies requires far fewer resources, but only some of them lead to the desired destination.'
    )),







    # Static(238119, MS('Звезда', 'Star')),
]

for variants in CARGO_DISPATCH.values():
    STATIC_NAMES.extend(variants)
