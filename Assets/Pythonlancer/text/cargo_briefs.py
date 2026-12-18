"""Текст заказа. Общие строки и поводы для прямых поставок."""
from dataclasses import dataclass

from text.strings import MultiString as MS


@dataclass(frozen=True)
class Brief:
    title: MS
    message: MS


THEMES = {
    'supply': MS('Снабжение', 'Supplies'),
    'ore': MS('Руда', 'Ore'),
    'gas': MS('Газ', 'Gas'),
    'power': MS('Энергия', 'Power'),
    'luxury': MS('Роскошь', 'Luxury'),
    'industry': MS('Производство', 'Industry'),
}

WORK = {
    'direct': MS('Прямая доставка', 'Direct delivery'),
    'distribution': MS('Развозка', 'Multiple drops'),
    'collection': MS('Сбор партий', 'Collection run'),
    'exchange': MS('С догрузкой', 'Reload en route'),
    'production': MS('Для цеха', 'Factory run'),
}

ACTIONS = {
    'distribution': MS('Первая бригада забирает свою долю у причала. Остаток везите дальше.',
                       'The first crew will take its share at the dock. Carry the balance onward.'),
    'collection': MS('В одном месте всю партию не собрать. Проверьте накладную перед уходом с последнего причала.',
                     'No single dock holds the entire order. Check the manifest before leaving the last one.'),
}

RECYCLING = MS('Сначала сдайте металлолом на сортировку. На освободившиеся места возьмите обратный груз.',
               'Drop off the scrap for sorting first. Use the freed space for the return shipment.')

SITE_ORDERS = {
    'miner': MS('Рудокоп остаётся на жиле до конца смены. Передайте заказ бригаде и заберите уже полные контейнеры с рудой.',
                'The miner will stay on the seam until shift change. Drop off the crew order and take the full ore pods.'),
    'gas': MS('На промысле освободили место для снабжения. Сначала передайте груз в приёмный отсек, затем заберите партию газа из галереи.',
              'The gas crew has cleared a receiving bay. Deliver their order first, then collect the filled pods from the gallery.'),
    'solar': MS('Энергетики меняют блоки по очереди, чтобы не обесточить станцию. Передайте заказ смене и заберите заряженные генераторы.',
                'The crew swaps one bank at a time to keep the station online. Deliver their order and collect the charged power cells.'),
    'foundry': MS('У плавильщиков заканчивается смена. Сдайте груз у барабана и заберите с креплений партию для следующей остановки.',
                  'The furnace crew is about to change shifts. Unload at the drum and collect the outgoing batch from its racks.'),
}

BULK = {
    'comm_scrap_metal': MS('Плавильщики заказали целую плавку. Везите сразу всю партию, чтобы печь не простаивала между загрузками.',
                           'The mill ordered enough scrap for one melt. Bring the entire batch so the furnace can keep running.'),
    'comm_basic_oxygen': MS('Ремонтники будут работать снаружи в две смены. На причале уже выделили место под запас дыхательной смеси.',
                            'Two shifts of crews will be working outside. The dock has set aside space for their breathing gas reserve.'),
    'comm_basic_consumer': MS('К приходу каравана лавки заказали всё, от шнурков до дорожных сумок. Сдайте партию до того, как экипажи сойдут на берег.',
                              'The shops have ordered everything from laces to travel bags for the next convoy. Bring it in before the crews go ashore.'),
    'comm_basic_water': MS('Техники промыли резервную цистерну и ждут свежую воду. Привезите столько, чтобы её можно было опечатать до следующей ревизии.',
                           'The reserve tank has been flushed. Bring fresh water so the crew can fill it and seal it until the next inspection.'),
}

COLLECTION = {
    'comm_scrap_metal': MS('На разных причалах разбирали один и тот же корабль. Соберите секции в один состав, пока их не смешали с остальным ломом.',
                           'Several docks broke up the same ship. Collect its hull sections in one load before they get mixed in with other scrap.'),
    'comm_roid_niobium': MS('На заводе готовятся варить жаропрочный сплав. Соберите ниобий по всей ведомости, одной партии для плавки мало.',
                            'The works are preparing a high-temperature alloy. One lot is short of a full melt, so collect all the niobium on the manifest.'),
    'comm_power_solar': MS('Резервные генераторы заряжали на нескольких станциях. Соберите комплект и привезите его одной поставкой к испытанию сети.',
                           'Several stations charged the reserve cells. Collect the whole set and deliver it together for the grid test.'),
}

ROUNDS = {
    'comm_basic_oxygen': MS('На нескольких станциях одновременно меняют фильтры. Пока техники продувают магистрали, жилые отсеки питаются из баллонов. Развезите резерв по причалам.',
                            'Several stations are changing filters together. The crews will be breathing bottled air while technicians purge the lines. Distribute the reserves dock by dock.'),
    'comm_basic_water': MS('Водовоз отправили в сухой док. Вы за него до конца смены. Пополните питьевые баки по пути и оставьте последней станции её долю.',
                           'The water tender is in dry dock. You have its rounds this shift. Top up the drinking tanks along the way and save the last station its share.'),
    'comm_basic_meds': MS('Врач облетает станции на маленьком челноке. За ним остаются списки того, что пора заменить в медотсеках. Мы собрали всё по заявкам, развезите до следующего обхода.',
                          'Our doctor makes the rounds in a small shuttle, leaving a restock list at each infirmary. The orders are packed. Deliver them before the next visit.'),
    'comm_basic_consumer': MS('Вахта в поясе длится месяц. К её середине кончается всё, от бритв до кофейных фильтров. Списки закупок свели в один рейс, у каждого причала своя партия.',
                              'Halfway through a month in the belt the crews run out of everything from razors to coffee filters. We pooled their shopping lists. Each dock gets its own consignment.'),
}

REASONS = {
    'comm_scrap_metal': MS('Резчики закончили разборку старых секций. Уберите металл с причалов, пока на стапели не подали следующую партию.',
                           'The cutters have finished breaking up the old hull sections. Clear the scrap before the next batch goes on the slips.'),
    'comm_alloy_basic': MS('На ремонтных палубах кончились заготовки для переборок. Привезите прокат по мерке местного пресса.',
                           'The repair decks are out of bulkhead blanks. Bring rolled stock sized for the local press.'),
    'comm_alloy_temperature': MS('После испытаний на стенде меняют обшивку сопел. Обычный металл там держится до первого прожига.',
                                 'The test stand needs new nozzle liners. Ordinary metal lasts one firing.'),
    'comm_alloy_radiation': MS('Бригада собрала каркас защитного экрана. Для последнего слоя нужен сплав из этой партии.',
                               'The shielding frame is up. The crew needs this alloy for the final layer.'),
    'comm_alloy_conductor': MS('Новую силовую шину собирают по секциям. Довезите сплав, пока монтажники не закрыли кабельные каналы.',
                               'The new power bus is going in section by section. Deliver the alloy before the fitters close the cable ducts.'),
    'comm_light_alloy': MS('Конструкторы облегчают фермы внешнего причала. Подрядчик забронировал весь прокат нужной марки.',
                           'The engineers are trimming weight from the outer dock trusses. The contractor has reserved the entire run of this grade.'),
    'comm_terraform_minerals': MS('На новых грядках первая смена посадок. Доставьте удобрения для заправки питательных баков.',
                                  'The new beds are ready for their first crop. Bring fertiliser for the nutrient tanks.'),
    'comm_roid_diamonds': MS('Буровые коронки стираются быстрее расчёта. Мастерская ждёт партию технических алмазов.',
                             'The drill crowns are wearing faster than expected. The workshop needs industrial diamonds.'),
    'comm_station_panels': MS('На ремонтируемом участке корпуса пока стоят временные щиты. Панели уже раскроены под места креплений.',
                              'Temporary shields cover the damaged hull section. The replacement panels are cut to match the mounting points.'),
    'comm_water_extra': MS('В пассажирском салоне просят воду из настоящего источника. Пополните запас минеральной воды.',
                           'The passenger lounge is asking for real spring water. Replenish the mineral water stocks.'),
    'comm_roid_nicollum': MS('Для новой марки стали металлурги заказали никель с одной жилы. Партия уже проверена лабораторией.',
                             'The mill ordered nickel from one seam for a new grade of steel. The lab has cleared the shipment.'),
    'comm_tlr_parts': MS('На кольцах торгового пути идёт плановая замена узлов. Привезите сменные блоки ремонтникам.',
                         'The trade lane crews are servicing the rings. Deliver the replacement assemblies for the overhaul.'),
    'comm_engine_components': MS('Три двигателя ждут переборки на одной линии. Без этой партии стенд будет занят разобранными корпусами.',
                                 'Three engines are due for overhaul on one line. Until these parts arrive, stripped casings are tying up the bench.'),
    'comm_polymers': MS('Экструдеры переходят с трубок на уплотнения для шлюзов. Им нужна новая смесь полимеров.',
                        'The extruders are switching from tubing to airlock seals. Bring the new polymer blend.'),
    'comm_roid_uranium': MS('Под новый заказ выделили отдельную линию обогащения. Руду ждут к началу цикла.',
                            'A separate enrichment line has been set aside for this order. The ore is due for the start of the cycle.'),
    'comm_roid_plumbum': MS('Внутренние экраны отливают на месте. Литейщикам нужен свинец на всю серию.',
                             'The inner shields are cast on site. Bring enough lead for the production run.'),
    'comm_reactors': MS('Старый реактор разобран, а его сменщик всё ещё на складе по частям. Доставьте узлы монтажной бригаде.',
                        'The old reactor is out. Its replacement is still in crates at the warehouse. Deliver the assemblies to the installation crew.'),
    'comm_mox_fuel': MS('После большого каравана заправщики остались с пустыми цистернами. Доставьте топливо для следующей группы.',
                        'A large convoy drained the tenders. Bring fuel for the next group.'),
    'comm_munitions': MS('Артиллеристы заново пристреливают батареи. Расход снарядов на стенде уже превысил месячную норму.',
                         'The gunners are recalibrating the batteries. The range has already used its monthly allotment of shells.'),
    'comm_luxury_food': MS('Шеф-повар выкупил свежий урожай для пассажирского салона. Доставьте продукты прямо к кухонному складу.',
                           'The chef bought the fresh harvest for the passenger lounge. Bring it to the galley stores.'),
    'comm_greenhouse_parts': MS('В оранжерее готовят новый ярус. По проекту каждый лоток получит свой полив и свет.',
                                'The greenhouse is adding another tier. Each tray will have its own irrigation and lighting.'),
    'comm_defence_systems': MS('Посты охраны получили новые излучатели. Доставьте комплект защиты для их подключения.',
                               'The guard posts have new emitters. Bring the defensive systems needed to bring them online.'),
    'comm_roid_gold': MS('Золото пойдёт на контакты для бортовой электроники. Заводу нужно сырьё для следующей партии разъёмов.',
                         'The gold will plate avionics contacts. The plant needs feedstock for its next run of connectors.'),
    'comm_roid_silver': MS('В цехе напыляют зеркала для оптики. Пополните запас серебра для вакуумных камер.',
                           'The optics shop is coating mirrors. Replenish the silver for the vacuum chambers.'),
    'comm_solarplant_parts': MS('Бригада перебирает поворотные узлы солнечных батарей. Детали меняют попарно, сразу на обеих сторонах ступицы.',
                                'The crew is rebuilding the solar array pivots. Parts are fitted in pairs on opposite sides of the hub.'),
    'comm_textiles': MS('Швейный цех кроит гибкие рукава для переходных шлюзов. Доставьте рулоны технической ткани.',
                        'The sail loft is cutting flexible sleeves for docking collars. Bring the rolls of industrial fabric.'),
    'comm_dead_cells': MS('У этих блоков закончился ресурс. В ремонтном цехе из них извлекут всё, что годится для новых генераторов.',
                          'These cells have reached the end of their service life. The shop will reclaim parts for new generators.'),
    'comm_mech_return': MS('На смене поставили новые приводы. Возвратите старые на переборку, чтобы пополнить обменный фонд.',
                           'The shift fitted new drives. Return the worn units for rebuilding so the exchange pool stays stocked.'),
    'comm_organics': MS('Органические остатки пустят в переработку для оранжерей. Заберите герметичные баки из хозяйственного отсека.',
                        'Organic waste is bound for the greenhouse recycling line. Pick up the sealed tanks.'),
    'comm_hot_parts': MS('После демонтажа реактора осталась партия облучённых узлов. Их ждут в цехе разделки.',
                         'A dismantled reactor has left a load of irradiated parts for the recovery shop.'),
    'comm_e_scrap': MS('Техники списали целую стойку навигационных блоков. В платах ещё достаточно ценных металлов для переработки.',
                       'The technicians have retired a rack of navigation units. The boards hold enough precious metal to reclaim.'),
    'comm_samples': MS('Геологи спорят о границе жилы. Отвезите пробы на анализ, пока разведчики размечают следующий участок.',
                       'The geologists disagree on where the vein ends. Take the samples for analysis while they mark the next claim.'),
    'comm_pumps': MS('Запускают вторую ветку охлаждения. Под монтаж насосов уже освободили машинное отделение.',
                     'A second cooling loop is going in. The machinery bay is clear for pump installation.'),
    'comm_drives': MS('Манипуляторы теряют точность при работе с тонкими деталями. Перевезите комплект новых приводов.',
                      'The manipulators are losing precision on fine work. Deliver the new drives.'),
    'comm_bauxite': MS('Электролизная линия выходит на полную мощность. Металлургам нужен боксит для производства алюминия.',
                       'The smelter is returning to full output. Bring bauxite for aluminium production.'),
    'comm_quartz': MS('Стекловары готовят печь для новой варки. Песок уже промыли и отсеяли крупные зёрна.',
                      'The glassworks is preparing another melt. The sand has been washed and screened.'),
    'comm_copper': MS('Кабельный цех выбрал месячный запас меди за две недели. Доставьте руду на переработку.',
                      'The cable shop used a month of copper in a fortnight. Bring ore for refining.'),
    'comm_platinum': MS('Отдел очистки газов заказал новую серию катализаторов. Платина нужна к началу спекания.',
                        'The gas treatment division ordered new catalysts. The platinum is needed for sintering.'),
    'comm_rare_earth': MS('Производители магнитов делят партию концентрата. Доставьте её на общий склад до разделения.',
                          'Magnet makers are sharing a concentrate shipment. Deliver it to their common depot before separation.'),
    'comm_titanium': MS('На верфи утверждён облегчённый каркас. Завод заказал титан для первой серии силовых шпангоутов.',
                        'The yard approved a lighter frame. The mill needs titanium for the first run of structural ribs.'),
    'comm_phosphates': MS('В цехе удобрений подходит к концу запас фосфатов. Пополните его к следующему посеву.',
                          'The fertiliser works is running low on phosphates. Replenish stocks before the next sowing.'),
    'comm_cabins': MS('На следующей вахте людей прибавится. Для новых экипажей уже подвели коммуникации, осталось пристыковать жилые модули.',
                      'More hands are arriving next shift. Utilities are ready for their new quarters. Bring the living modules.'),
    'comm_wire': MS('Новая силовая магистраль проходит через весь док. Монтажники ждут кабель в бухтах.',
                    'A new power line will span the dock. The fitters are waiting for cable reels.'),
    'comm_ceramics': MS('Цех меняет футеровку печей по секциям. Керамику заказали точно по размеру старых плит.',
                        'The shop is relining the furnaces in sections. The ceramic tiles match the old ones exactly.'),
    'comm_catalysts': MS('В реакторах падает выход готового продукта. Технологи заказали свежий катализатор для смены загрузки.',
                         'The reactors are losing yield. The process crew needs fresh catalyst for a change of charge.'),
    'comm_reagents': MS('Лаборатория проверила пробы. Доставьте реагенты для очистки следующей партии сырья.',
                        'The lab has cleared the samples. Deliver reagents to purify the next batch of feedstock.'),
    'comm_carbon': MS('Формовщики готовят новые электроды. Им нужен технический углерод одной марки.',
                      'The moulding shop is making electrodes. It needs one consistent grade of carbon.'),
    'comm_wafers': MS('В чистом цехе освободилась линия фотолитографии. Привезите кремниевые пластины для следующей серии чипов.',
                      'A photolithography line is free in the clean room. Bring silicon wafers for the next run of chips.'),
}

ROUNDS_TITLE = MS('Развозка · {destination}', 'Supply run · {destination}')

NOTES = {
    'rounds': MS('У каждой смены своя заявка. Пока развозим припасы одним рейсом, местные буксиры остаются у причалов. Наберите груз до первой сдачи и оставляйте на каждой остановке ровно её долю.',
                 'Each shift has placed its own order. One delivery run keeps the local tugs on dock duty. Finish loading before your first drop and leave each crew its share.'),
    'supply': MS('Склад собирает припасы для следующей вахты. Доставьте партию снабженцам.',
                 'The depot is provisioning the next shift. Deliver the shipment to the supply crew.'),
    'ore': MS('Цех зарезервировал сырьё для следующей плавки. Доставьте его на приёмный склад.',
              'The mill has booked raw materials for its next melt. Deliver them to the receiving depot.'),
    'gas': MS('Завод подготовил партию для промышленного заказчика. Заберите её и передайте получателю.',
              'An industrial customer has booked this shipment. Collect it and deliver it to the receiving depot.'),
    'power': MS('Энергетики меняют резервные блоки. Доставьте им заказ со склада.',
                'Power crews are replacing reserve units. Bring their order from the depot.'),
    'luxury': MS('Салоны собрали общий заказ. Доставьте коллекцию в торговый дом.',
                 'The showrooms have pooled their orders. Deliver the collection to the trading house.'),
    'industry': MS('Отдел закупок комплектует следующую партию для цеха. Привезите заказ на склад предприятия.',
                   'Purchasing is preparing the next production run. Deliver the order to the plant depot.'),
    'distribution': MS('Мы объединили заявки двух складов. В первом порту оставьте его долю, остальное передайте следующему получателю.',
                       'We combined two depot orders. Drop the first share at the first port and deliver the balance to the next customer.'),
    'collection': MS('На одном причале весь заказ не поместился. Соберите партии по пути и сдайте их вместе.',
                     'The shipment takes up several docks. Collect each part along the way and deliver them together.'),
    'production': MS('У мастерской уже готова партия на отгрузку. Сначала завезите материалы для следующей серии, затем заберите готовые изделия.',
                     'The workshop has a shipment ready. Deliver materials for its next run, then collect the finished goods.'),
    'exchange': MS('Обратно везём продукцию предприятия. Перед погрузкой оставьте припасы для бригады.',
                   'The plant has a shipment ready for the return leg. Leave the crew supplies before loading.'),
}

HEADING = MS('{theme} · {destination}', '{theme} · {destination}')
OFFER = MS('[{slots}] {title}', '[{slots}] {title}')

# У каждой фразы своя грамматика. Подставляем названия только в свободные позиции.
CLIENT = MS('{company}', '{company}')
BERTH = MS('{point} · терминал {letter}', '{point} · Terminal {letter}')
PICKUP = MS('Взять · {cargo}', 'Collect · {cargo}')
DELIVERY = MS('Сдать · {cargo}', 'Deliver · {cargo}')
ITEM = MS('{good} × {count}', '{good} × {count}')
STOP = MS('{number}. {place}', '{number}. {place}')
SHORT_BERTH = MS('{point} · {letter}', '{point} · {letter}')


# Записка от заказчика. Можно выбрать её для прямой поставки или показать
# в подробностях партии. Название товара и количество берутся из накладной.
GOODS = {
    'comm_basic_water': Brief(
        MS('Запас питьевой воды', 'Drinking water reserve'),
        MS('После каждого захода транспорта мы пополняем его питьевые баки. Привезите воду для следующей смены экипажей.',
           'Every transport that calls here takes on drinking water. Bring a fresh supply for the next crews.')),
    'comm_basic_consumer': Brief(
        MS('Заказы экипажей', 'Crew orders'),
        MS('Вахтенные оставляют у нас списки покупок перед вылетом. На этот раз мелких заказов набралось на целую партию.',
           'Crews leave us their shopping lists before they fly out. This time the small orders add up to a full shipment.')),
    'comm_basic_meds': Brief(
        MS('По заявке медслужбы', 'Medical stores'),
        MS('Медики меняют содержимое бортовых аптечек при каждом техосмотре. Нужна новая партия со склада.',
           'Our medics restock shipboard first-aid kits at every inspection. Bring the next shipment from the depot.')),
    'comm_basic_oxygen': Brief(
        MS('Запас для шлюзов', 'Airlock reserves'),
        MS('При каждом выходе ремонтной бригады часть воздуха уходит за борт. Пополните резерв шлюзовой службы.',
           'Every time a maintenance crew cycles the airlock, a little air escapes. Replenish the airlock reserve.')),
    'comm_filters': Brief(
        MS('Чистый контур', 'Clean air'),
        MS('Пыль оседает даже на внутренних решётках. Техники меняют кассеты сразу во всём вентиляционном контуре.',
           'Dust is settling even on the inner grilles. Maintenance is replacing cartridges throughout the ventilation system.')),
    'comm_lubricants': Brief(
        MS('Сервис тяжёлых приводов', 'Heavy drive service'),
        MS('У ремонтников на очереди приводы грузовых захватов. На одну такую машину уходит бочка смазки.',
           'The cargo grapple drives are next in the workshop. A single assembly takes a drum of lubricant.')),
    'comm_coolant': Brief(
        MS('Второй контур', 'Secondary loop'),
        MS('После промывки магистралей инженеры заново заполняют систему охлаждения. Для этого им нужен свежий теплоноситель.',
           'The engineers have flushed the cooling lines and need fresh coolant to refill the system.')),
    'comm_smelter_parts': Brief(
        MS('Ремонт плавильной печи', 'Furnace overhaul'),
        MS('Пока одна печь остывает, бригада готовит сменные узлы. Доставьте заводской комплект для ремонта.',
           'A furnace is cooling down and the maintenance team is laying out the replacements. Deliver the factory overhaul kit.')),
    'comm_glass': Brief(
        MS('Стекло для оптики', 'Optical blanks'),
        MS('Из одной заготовки выходят десятки линз. Оптики заказали партию для новой серии приборов.',
           'One blank yields dozens of lenses. The optical shop has ordered stock for a new run of instruments.')),
    'comm_research_equip': Brief(
        MS('Поверка приборов', 'Calibration bench'),
        MS('Лаборатория открывает второй стенд поверки. Сюда будут поступать приборы с ремонтных баз.',
           'The lab is adding a second calibration bench for instruments sent in by repair yards.')),
    'comm_med_kits': Brief(
        MS('Медпункт на выезде', 'Field diagnostics'),
        MS('Медики вылетают к дальним бригадам вместе с ремонтниками. С этими наборами осмотр можно провести на месте.',
           'Medics travel out with repair teams to visit remote crews. These kits let them run tests on site.')),
    'comm_optical_chips': Brief(
        MS('Серия приёмников', 'Receiver production'),
        MS('Оптическая мастерская получила заказ на приёмники. Чипы для всей серии отгружают одной партией.',
           'The optical shop has a new order for receivers. The chips for the entire run are shipping together.')),
    'comm_sensors': Brief(
        MS('Глаза ремонтной бригады', 'Workshop instruments'),
        MS('После ремонта каждой буровой головки мастера проверяют вибрацию под нагрузкой. Им нужны новые датчики.',
           'After each drill head overhaul, the fitters measure vibration under load. They need a fresh set of sensors.')),
    'comm_electronics': Brief(
        MS('Сменные платы', 'Replacement boards'),
        MS('Ремонтные мастерские собирают запас плат, чтобы менять блоки управления прямо у причала.',
           'Repair shops are stocking boards so they can swap out control units right at the berth.')),
    'comm_prod_machines': Brief(
        MS('Новая линия', 'A new production line'),
        MS('В сборочном цехе освободили целый пролёт. Привезите станки для второй линии.',
           'The assembly shop has cleared an entire bay. Bring in the machinery for a second line.')),
    'comm_shiphull_panels': Brief(
        MS('Новая обшивка', 'Hull plating'),
        MS('На стапелях меняют обшивку грузовых судов. Верфь заказала готовые секции, чтобы ставить их сразу с разгрузки.',
           'Freighters on the slipways are being replated. The yard wants prefabricated sections that can go straight onto the hulls.')),
    'comm_jumpgate_parts': Brief(
        MS('Резерв для гиперврат', 'Jump gate spares'),
        MS('Служба переходов держит запас узлов по обе стороны врат. Пополните склад на дальнем конце линии.',
           'Gate crews keep spares on both sides of the jump. Replenish the depot at the far end of the line.')),
    'comm_gasminer_parts': Brief(
        MS('Ремонт на промысле', 'Field repairs'),
        MS('Выездная бригада забирает со склада целые узлы насосов. Отработанные агрегаты она привозит в цех на переборку.',
           'Field teams take complete pump assemblies out to the gas miners and bring the old units back for overhaul.')),
    'comm_inert': Brief(
        MS('Защитная среда', 'Shielding gas'),
        MS('Для сварки тонких деталей цех заполняет камеры инертным газом. Нужен запас на следующую серию.',
           'The workshop fills its welding chambers with inert gas to protect delicate parts. Supply the next production run.')),
    'comm_gas_balloons': Brief(
        MS('Сырьё для газового завода', 'Refinery feedstock'),
        MS('Промыслы сжижают газ перед отправкой. На заводе его разделят на фракции для топлива и промышленности.',
           'The miners liquefy the gas for transport. The refinery will separate it into fuel and industrial gases.')),
    'comm_gas_fuel': Brief(
        MS('Заправочная линия', 'Fuel depot'),
        MS('У причала открыли ещё одну линию заправки. Для неё заказали отдельную партию топлива.',
           'The berth has opened another fuelling line. This shipment will fill its storage tanks.')),
    'comm_roidminer_parts': Brief(
        MS('Ремонт добывающего флота', 'Mining fleet overhaul'),
        MS('Летучки развозят запчасти от ремонтной базы прямо к рудокопам. Привезите комплекты для следующего вылета.',
           'Service craft carry spares from the repair base to the miners. Bring the kits for their next flight.')),
    'comm_roid_niobium': Brief(
        MS('Ниобий для литейной', 'Niobium for the foundry'),
        MS('Литейщики добавляют ниобий в жаропрочные сплавы. Для новой плавки они выкупили партию прямо у добытчиков.',
           'The foundry adds niobium to heat-resistant alloys. It bought this batch for its next melt directly from the miners.')),
    'comm_roid_berilium': Brief(
        MS('Лёгкие сплавы', 'Light alloys'),
        MS('Завод получил заказ на лёгкие детали для корабельных приборов. Бериллий для них уже собран на промыслах.',
           'The plant has an order for lightweight ship instrument parts. The miners have the beryllium ready.')),
    'comm_iron': Brief(
        MS('Попутная руда', 'Ore for the return run'),
        MS('На рудном складе скопилось железо. Литейная готова принять всю партию одним рейсом.',
           'Iron ore has been building up at the depot. The foundry can take the whole shipment in a single run.')),
    'comm_alloy_heavy': Brief(
        MS('Усиленный каркас', 'Reinforced frames'),
        MS('Мастерским нужен прочный сплав для силовых элементов корпуса. Прокат уже прошёл приёмку на заводе.',
           'The workshops need a heavy alloy for structural members. The rolled stock has passed inspection at the mill.')),
    'comm_luxury_consumer': Brief(
        MS('По заказу салонов', 'Showroom orders'),
        MS('Торговый дом собрал заказы нескольких салонов. После разгрузки каждое заведение заберёт свою долю со склада.',
           'A trading house has pooled orders from several showrooms. Each will collect its share from the warehouse.')),
    'comm_luxury_diamonds': Brief(
        MS('Коллекция с алмазами', 'The diamond collection'),
        MS('Ювелиры разослали эскизы по салонам, и первые изделия уже проданы по каталогу. Доставьте коллекцию в торговый дом.',
           'The jewellers circulated sketches to their showrooms and the first pieces have already sold. Bring the collection to the trading house.')),
    'comm_luxury_gold': Brief(
        MS('Работа ювелиров', 'Goldsmiths’ orders'),
        MS('Мастерские собрали украшения разных домов в одну отправку. На месте коллекцию разберут по салонам.',
           'Several goldsmiths have pooled their pieces in one shipment. Staff at the destination will sort them by showroom.')),
    'comm_power_solar': Brief(
        MS('Энергетический резерв', 'Reserve power'),
        MS('Пока один комплект питает станцию, второй заряжают на солнечных установках. Привезите сменный комплект.',
           'While one bank of cells powers the station, another charges at the solar plants. Collect the replacement bank.')),
    'comm_power_solar_empty': Brief(
        MS('Возврат на зарядку', 'Return for charging'),
        MS('Сервисные бригады сняли разряженные генераторы и передали их на склад. Верните их на солнечные установки.',
           'Service crews have taken the empty cells out of service and left them at the depot. Return them to the solar plants.')),
}
