"""Сюжетные варианты для отдельных заявок, в том числе для рейсов с попутным грузом."""
from text.strings import MultiString as MS

from text.cargo_briefs import Brief


SHORT_MESSAGES = {
    'manhattan': MS('Везём коллекцию для ювелиров Манхеттена. Алмазы остаются на борту до конца рейса.',
                    'Manhattan’s jewellers have ordered the collection. Keep the diamonds aboard until the last stop.'),
    'ore_split': MS('Разделите ниобий между Чикаго и Бостоном. В Чикаго возьмите сплав для Манхеттена.',
                    'Split the niobium between Chicago and Boston. Collect alloy for Manhattan in Chicago.'),
    'pittsburgh': MS('Генераторы и лекарства везите до Питсбурга. Ниобий ждут в Бостоне.',
                     'Power cells and medicines go to Pittsburgh. Boston takes the niobium.'),
}


STORIES = {
    'bremen': Brief(
        MS('Снабжение каравана на Бремене', 'Provisions for the Bremen convoy'),
        MS('На Бремене мы снаряжаем караван в Хонсю. Дальнобойщики уже забрали топливо, осталось пополнить питьевые баки и выдать экипажам заказы с планеты.',
           'We’re fitting out a convoy for Honshu at Bremen. The haulers have taken on fuel. They still need drinking water and the crew orders from planetside.')),
    'kiel': Brief(
        MS('Два причала одного флота', 'Two berths, one fleet'),
        MS('Часть наших судов готовится к выходу с Бремена, остальные ещё на стапелях Киля. Воду ждут на станции, кислород и лекарства нужны на верфи.',
           'Some of our ships are about to leave Bremen. The rest are still in the slips at Kiel. The station needs water, the yard needs oxygen and medicines.')),
    'kiln': Brief(
        MS('Заказ стекольного двора', 'The glassworks run'),
        MS('В Дортмунде ремонтируют печь. Отвезите литейщикам запчасти, а со склада стекольного двора заберите заготовки для оптиков.',
           'Dortmund is overhauling a furnace. Deliver the spares to the foundry and collect optical blanks from the glassworks for the return trip.')),
    'medical': Brief(
        MS('Выездная лаборатория', 'A travelling laboratory'),
        MS('На дальних рудокопах негде провести анализы. Завезите в Мюнстер препараты и оборудование. Там уже готовы наборы для выездных медиков Лейпцига.',
           'The outlying miners have no testing labs. Münster has packed diagnostic kits for Leipzig’s field medics. Leave supplies for the next batch at Münster.')),
    'sensors': Brief(
        MS('Датчики для Лейпцига', 'Sensors for Leipzig'),
        MS('После замены буровой головки мы проверяем вибрацию под нагрузкой. В Мюнстере для нас уже собрали датчики. По пути завезите в мастерскую чипы и стекло для следующей партии.',
           'Whenever we replace a drill head, we test it for vibration under load. Münster has our sensors ready. Take the workshop chips and glass for its next batch on the way.')),
    'berlin': Brief(
        MS('Берлинская коллекция', 'The Berlin collection'),
        MS('Берлинский салон уже разослал приглашения на показ. Коллекцию ждут в столице, а лекарства просим оставить строителям на Штарке.',
           'The Berlin showroom has sent out invitations for the exhibition. The collection goes to the capital. The medicines are for the construction crews at Starke.')),
    'stuttgart': Brief(
        MS('Витрины Штутгарта', 'Stuttgart shop windows'),
        MS('Штутгартские салоны выкупили новую коллекцию. Экипажи в Омеге-15 просили захватить и их покупки. Оставьте ширпотреб на Лейпциге.',
           'Stuttgart’s showrooms have bought the new collection. The crews in Omega-15 asked us to bring their shopping along. Drop the consumer goods at Leipzig.')),
    'manhattan': Brief(
        MS('Алмазы через Сириус', 'Diamonds across Sirius'),
        MS('Ювелиры Манхеттена наняли нас для доставки коллекции. По пути вы обслужите промышленные заказы. Алмазы остаются на борту до последней остановки.',
           'Manhattan’s jewellers hired us to bring in their collection. You’ll handle industrial orders along the way. Keep the diamonds aboard until the last stop.')),
    'eberbach': Brief(
        MS('Смена на Эбербахе', 'Shift change at Eberbach'),
        MS('До Берлина везёте огранённые алмазы. В столице заберите покупки сменщиков с Эбербаха. Обратно с промысла пойдёте с газом для завода на Магдебурге.',
           'Carry cut diamonds to Berlin. Pick up the Eberbach crew’s purchases in the capital, then haul gas from the field to the Magdeburg refinery.')),
    'gas_pool': Brief(
        MS('Три партии на переработку', 'Three refinery lots'),
        MS('Магдебург принимает газ с двух станций и с Эбербаха. После разгрузки заберите готовое топливо со склада завода для Чикаго.',
           'Magdeburg is taking gas from two stations and Eberbach. After unloading, collect the refinery’s stock of finished fuel for Chicago.')),
    'gas_spares': Brief(
        MS('Сервис газопромыслов', 'Gas field service'),
        MS('На Магдебурге комплектуют ремонтные бригады для промыслов. Им нужны детали. Вместо них возьмите топливо для заправщиков Фрипорта.',
           'Magdeburg is equipping its field crews for maintenance runs. Bring them spare parts and take on fuel for the freeport’s pumps.')),
    'matilda': Brief(
        MS('Ниобий с «Матильды»', 'Niobium from Matilda'),
        MS('Мы выкупили ниобий для новой плавки в Дортмунде. На «Матильде» сначала передайте покупки экипажу. Руду выдаст сменный мастер.',
           'We bought niobium for the next melt at Dortmund. Hand over the crew’s shopping at Matilda first. The shift foreman will release the ore.')),
    'ore_pool': Brief(
        MS('Сбор руды в Омеге-15', 'Omega-15 ore collection'),
        MS('Литейная заказала ниобий сразу у нескольких бригад. Завезите припасы в Омегу-15 и соберите их партии за один проход по поясу.',
           'The foundry has ordered niobium from several mining crews. Take supplies into Omega-15 and collect the crews’ lots in one pass through the belt.')),
    'ore_split': Brief(
        MS('Две литейные Либерти', 'Two Liberty foundries'),
        MS('Литейные Чикаго и Бостона разделили закупку ниобия. В Чикаго сдайте только местную долю. На свободные места возьмите сплав для Манхеттена.',
           'Chicago and Boston have split a niobium order. Unload only Chicago’s share there. Take on alloy for Manhattan in the space you free up.')),
    'dallas': Brief(
        MS('Бериллий для Далласа', 'Beryllium for Dallas'),
        MS('Три бригады добывают бериллий для одного заказа. Медикаменты оставьте ремонтникам в Сан-Франциско. Теплоноситель идёт вместе с рудой до Далласа.',
           'Three mining crews are filling one beryllium order. Leave the medicines with the San Francisco repair crews. Keep the coolant aboard with the ore for Dallas.')),
    'baden_reserve': Brief(
        MS('Резерв Баден-Бадена', 'Baden-Baden reserve'),
        MS('В Штутгарте возьмите припасы для смены на каждой установке. Сдайте их при встрече и заберите заряженные генераторы. Баден-Баден ждёт всю партию к ночному испытанию резервной сети.',
           'Load supplies in Stuttgart for the crew at each solar plant. Drop off their supplies and collect the charged cells. Baden-Baden needs the whole shipment for tonight’s backup grid test.')),
    'pittsburgh': Brief(
        MS('Энергия для Питсбурга', 'Power for Pittsburgh'),
        MS('Мы заказали генераторы для выездных бригад Питсбурга. По пути в Либерти завезите запчасти на Лейпциг и вывезите ниобий в Бостон. Лекарства оставьте до Питсбурга.',
           'We ordered power cells for Pittsburgh’s field crews. On the way to Liberty, take spares to Leipzig and haul niobium to Boston. Keep the medicines for Pittsburgh.')),
    'solar_exchange': Brief(
        MS('Обменный фонд', 'The exchange run'),
        MS('Пока одна партия заряжается, другая уже работает. На каждой солнечной установке сдайте разряженные генераторы и заберите заряженные со склада для Баден-Бадена.',
           'One batch charges while another is in service. At each solar plant, turn in empty cells and collect charged stock for Baden-Baden.')),
    'four_berths': Brief(
        MS('Четыре причала Бисмарка', 'Four berths at Bismarck'),
        MS('Четыре склада снаряжают один состав. У каждого свой причал. Последняя партия в пути — чипы для лабораторий Форбса.',
           'Four warehouses are loading one train, each from its own berth. The last consignment off the train will be chips for the labs on Forbes.')),
    'field_meds': Brief(
        MS('Аптечки для ремонтников', 'Kits for the repair crews'),
        MS('Наши механики неделями ходят между рудокопами Калифорнии. Перед вылетом бригад медслужба Сан-Франциско меняет все вскрытые аптечки.',
           'Our mechanics spend weeks travelling between California’s miners. The San Francisco medical team replaces every opened first-aid kit before the crews head out.')),
    'pharmacy': Brief(
        MS('Пополнение аптечного склада', 'Pharmacy restock'),
        MS('Аптеки собрали общую заявку на лекарства. Привезите партию на склад, оттуда её развезут по отделениям.',
           'Local pharmacies have placed a joint order. Deliver the medicines to the depot for distribution to the branches.')),
    'oxygen': Brief(
        MS('Резерв дыхательной смеси', 'Breathing air reserve'),
        MS('Сервисная служба переводит часть баллонов на проверку. Поставьте кислород для подменного запаса.',
           'The service team is pulling cylinders for inspection. Supply oxygen for the reserve stock.')),
    'lockers': Brief(
        MS('Личные заказы', 'Personal orders'),
        MS('Перед дальней вахтой экипажи заказали одежду и бытовые мелочи. Склад примет всё вместе и разложит по бортовым номерам.',
           'Crews have ordered clothing and personal supplies for a long tour. The depot will take the lot and sort it by ship number.')),
    'water_meds': Brief(
        MS('Вода и аптечный запас', 'Water and medical stores'),
        MS('Мы объединили заявки двух служб. Сначала пополните запас воды у первого получателя, затем передайте медикаменты второму.',
           'We have combined two service orders. Replenish the first customer’s water supply, then take the medicines to the second.')),
    'water_stores': Brief(
        MS('Снабжение экипажей', 'Crew provisions'),
        MS('У нас две заявки на одном направлении. В первом порту пополняют питьевые баки, в следующем ждут вещи для экипажей.',
           'Two orders are bound the same way. The first port is refilling its drinking water tanks. The next is waiting for crew supplies.')),
    'three': Brief(
        MS('Три складские заявки', 'Three depot orders'),
        MS('Три получателя заказали снабжение с одного склада. Медикаменты снимите первыми, затем воду. Покупки экипажей везите до конца.',
           'Three customers have ordered supplies from one depot. Medicines come off first, then water. Crew orders stay aboard to the end.')),
    'supplies_first': Brief(
        MS('Запасы дальней вахты', 'Stores for a long tour'),
        MS('Товары для экипажей можно оставить по пути. Кислород и лекарства заказала одна служба снабжения, ей нужна вся партия вместе.',
           'Drop the crew supplies on the way. One service depot ordered both oxygen and medicines and needs them delivered together.')),
    'meds_first': Brief(
        MS('Попутная доставка для медиков', 'A stop for the medics'),
        MS('Медики попросили взять их заказ попутным рейсом. Выгрузите лекарства при первой остановке. Воду и покупки экипажей везите дальше.',
           'The medics asked us for space on an outbound run. Deliver their order at the first stop. Keep the water and crew supplies aboard.')),
    'split_stores': Brief(
        MS('Два склада снабжения', 'Two supply depots'),
        MS('Покупки экипажей разобьют на две выдачи. Оставьте первую долю на ближнем складе, остальное передайте вместе с лекарствами.',
           'The crew orders are split between two depots. Leave the first share at the nearer depot. Deliver the rest with the medicines.')),
    'california': Brief(
        MS('Обход Калифорнии', 'California circuit'),
        MS('За один вылет предстоит снабдить ремонтников, аванпост и торговый склад. Для техников Сан-Франциско отложена отдельная партия.',
           'Supply the repair crews, outpost and trading depot in a single flight. A separate consignment is set aside for the San Francisco technicians.')),
    'gas_loop': Brief(
        MS('Обратный груз для Калифорнии', 'A return load for California'),
        MS('До Чикаго везём снабжение с дозагрузкой топлива на Магдебурге. Из Чикаго заберите сжиженный газ. На Калифорнии его ждёт другой причал.',
           'Take supplies to Chicago and collect fuel at Magdeburg en route. Pick up liquefied gas in Chicago. A different berth on California will take the return load.')),
    'glass_return': Brief(
        MS('Стекло обратным рейсом', 'Optical glass on the return run'),
        MS('Стекольщики подготовили заготовки для мастерской на Бисмарке. Сначала завезите на станцию воду. Обратно вас примет второй причал планеты.',
           'The glassworks has blanks ready for the shop on Bismarck. Deliver water to the station first. Use the planet’s second berth on your return.')),
    'gas_run': Brief(
        MS('Рейс через Магдебург', 'Via Magdeburg'),
        MS('Заберите в Берлине комплектующие для газопромыслов. На Магдебурге освободите место под топливо, которое заказала литейная Чикаго.',
           'Pick up gas field spares in Berlin. At Magdeburg, make room for the fuel ordered by the Chicago foundry.')),
    'air': Brief(
        MS('Смена воздушных фильтров', 'Air system service'),
        MS('Во время замены фильтров жилые отсеки переводят на баллонный кислород. Снабженцы объединили поставки для двух получателей.',
           'Living quarters run on bottled oxygen while the filters are changed. The supply office has combined deliveries for two customers.')),
    'freeport': Brief(
        MS('Почта для Фрипорта', 'A parcel for the freeport'),
        MS('После пополнения запасов воды в Сан-Диего зайдите на Фрипорт 3. Аптека ждёт лекарства. Остальные заказы заберут на Альбукерке.',
           'Once you’ve replenished San Diego’s water supply, call at Freeport 3. Its pharmacy is waiting for medicines. Albuquerque will take the remaining orders.')),
    'sigma': Brief(
        MS('Снабжение Сигмы-13', 'Supplies for Sigma-13'),
        MS('На Альбукерке ждут припасы для экипажей. На Магдебурге идёт обслуживание вентиляции, для техников мы отложили фильтры и кислород.',
           'Albuquerque is expecting crew supplies. Magdeburg is servicing its ventilation system. We’ve set aside filters and oxygen for the technicians.')),
    'relay_run': Brief(
        MS('Через Констанцу в Даллас', 'Dallas via Constantsa'),
        MS('Воду и кислород для Далласа везите до конца. По пути передайте покупки механикам Сан-Франциско и оставьте лекарства на Констанце.',
           'Keep the water and oxygen for Dallas. Drop off the mechanics’ orders at San Francisco and the medicines at Constantsa.')),
    'yakima': Brief(
        MS('Попутная партия с «Якимы»', 'A pickup at Yakima'),
        MS('После выгрузки медикаментов в Сан-Франциско у вас освободится место. Зайдите за бериллием на «Якиму». В Далласе примут и воду, и руду.',
           'Offloading medicines at San Francisco will free up space. Call at Yakima for beryllium. Dallas will take both the water and the ore.')),
    'yard': Brief(
        MS('Два заказа из Дортмунда', 'Two orders from Dortmund'),
        MS('Пока верфь готовит стапели, завезите стекло оптикам на Бисмарк. Панели обшивки оставьте на борту до Киля.',
           'While the yard prepares its slipways, take the glass to the opticians on Bismarck. Keep the plating aboard for Kiel.')),
    'iron': Brief(
        MS('Обратно с рудой', 'Return with ore'),
        MS('Отвезите медикаменты на Лейпциг. На обратном пути заберите со станции железную руду для Дортмунда.',
           'Leipzig has iron ore ready for Dortmund. On the outbound run, bring the station a consignment of medicines.')),
    'rostock': Brief(
        MS('Через Омегу-15 на верфь', 'Via Omega-15 to the shipyard'),
        MS('Перед отправкой кислорода в Росток мы приняли ещё три заявки из Омеги-15. Оставьте там воду, товары для экипажей и лекарства. Баллоны заберёт верфь.',
           'Three more orders came in from Omega-15 before we shipped the oxygen to Rostock. Leave water, crew supplies and medicines there. The yard takes the cylinders.')),
    'chicago': Brief(
        MS('Четыре адреса до Чикаго', 'Four stops to Chicago'),
        MS('На Фрипорте ждут лекарства, на Альбукерке пополняют запас воды. После Магдебурга на борту должен остаться только кислород для Чикаго.',
           'The freeport needs medicines and Albuquerque is topping up its water supply. After Magdeburg only the oxygen for Chicago should remain aboard.')),
}
