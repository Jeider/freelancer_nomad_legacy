"""Грузовые рейсы по заявкам производств и складов."""
import hashlib
from collections import Counter, defaultdict, deque
from dataclasses import replace

from text import cargo_briefs as brief
from text.cargo_stories import SHORT_MESSAGES, STORIES
from text.strings import MultiString as MS
from universe.content.cargo_operators import OPERATORS
from universe.content.cargo_routes import Lot, Port, TerminalRoute, MINER_INTAKE


CONTRACT_TEMPLATE = '''[Route]
nickname = {nickname}
revision = 1
employer = {traders}
base = {base}
capacity = {capacity}
reward = {reward}
title = {title}
description = {description}
cargo_type = {cargo_type}
work_type = {work_type}
{steps}

{lots}
{ports}
[EndRoute]
'''

# Номера названий фильтров в text/static.py
CARGO = dict(supply=239520, ore=239521, gas=239522, power=239523, luxury=239524, industry=239525)
WORK = dict(direct=239526, distribution=239527, collection=239528, exchange=239529, production=239530)

# Компания подписывает весь рейс. У диспетчера остаётся местная фракция.
TRADING_HOUSES = {
    'tr_grp_rh': 'keel',
    'tr_grp_li': 'hudson',
    'tr_grp_br': 'crown',
    'tr_grp_ku': 'asahi',
    'co_grp': 'interspace',
}

CREW_SUPPLIES = ['comm_basic_water', 'comm_basic_oxygen', 'comm_basic_meds']


def delivery_range(good):
    if good['category'] in ('basic', 'water_extra'):
        return 1
    if good['base_price'] < 75:
        return 2
    if good['base_price'] < 175:
        return 3
    return None


def get_theme(name, good):
    if name in ('comm_gas_balloons', 'comm_gas_fuel', 'comm_inert'):
        return 'gas'
    if name in ('comm_power_solar', 'comm_power_solar_empty'):
        return 'power'
    if good['category'] == 'luxury':
        return 'luxury'
    if good['category'] == 'roid':
        return 'ore'
    if good['category'] in ('basic', 'water_extra'):
        return 'supply'
    return 'industry'


def get_paths(connections):
    paths = {}
    for start in sorted(connections):
        paths[start, start] = [start]
        queue = deque([start])
        while queue:
            system = queue.popleft()
            for target in sorted(connections[system]):
                if target not in connections or (start, target) in paths:
                    continue
                paths[start, target] = paths[start, system] + [target]
                queue.append(target)
    return paths


def get_reward(boxes, legs, jumps):
    return 2000 + 3000 * boxes + 2000 * legs + 2500 * jumps


class ContractBoard(TerminalRoute):
    def __init__(self, terminals, commodities, connections, ids):
        self.ids = ids
        self.goods = commodities['goods']
        self.markets = commodities['markets']
        self.sites = commodities['sites']
        self.paths = get_paths(connections)
        self.ports = {}
        self.roots = {}
        self.depots = defaultdict(list)
        self.contracts = []
        self.offers = []
        self.issues = []
        self.names = set()
        self.titles = {}
        self.buyers = defaultdict(list)

        for base, market in sorted(self.markets.items()):
            for index, name in enumerate(market['terminals']):
                port = self.terminal(terminals, base, name, market['ids_name'], index)
                if port.object != name:
                    raise ValueError(f'Trade point mismatch at {base}')
                if index == 0:
                    port = replace(port, berth_hardpoint='HpDockPointA02', berth=(0, 60, 0), berth_rotation=(0, 90, 0))
                self.ports[name] = port
                self.roots[name] = base
                self.depots[base].append(name)
            if not market['terminals']:
                self.issues.append(f'{base}: no terminal')
                continue
            for good in market['demand']:
                if good not in market['supply']:
                    self.buyers[good].append(base)

        for name, site in sorted(self.sites.items()):
            self.roots[name] = name
            for good in site['exports']:
                if good not in site['pods'].values():
                    self.issues.append(f'{name}: no mounted {good}')

    def point(self, name):
        if name in self.sites:
            return self.sites[name]
        return self.markets[self.roots[name]]

    def get_port(self, name, lots):
        if name in self.ports:
            return self.ports[name]

        site = self.sites[name]
        mounts = []
        for lot in lots:
            if lot.source != name:
                continue
            free = [hp for hp, good in site['pods'].items() if good == lot.commodity and hp not in mounts]
            if len(free) < lot.boxes:
                raise ValueError(f'{name}: not enough mounted {lot.commodity}')
            mounts.extend(free[:lot.boxes])

        system = site['system']
        ids = site['ids_name']
        pos = tuple(site['position'])
        mounts = tuple(mounts)
        if site['profile'] == 'miner':
            return Port(name, system, name, ids, pos, intake=MINER_INTAKE, source_hardpoints=mounts)
        if site['profile'] == 'solar':
            return self.solar_plant(name, system, name, ids, pos, mounts)
        if site['profile'] == 'gas':
            return self.gas_miner(name, system, name, ids, pos, mounts)
        if site['profile'] == 'foundry':
            return self.foundry(name, name, ids, pos, system, mounts)
        raise ValueError(f'No port profile for {name}')

    def distance(self, start, end):
        pair = self.point(start)['system'], self.point(end)['system']
        if pair not in self.paths:
            return None
        return len(self.paths[pair]) - 1

    def destinations(self, source, good):
        point = self.point(source)
        targets = []
        for base in self.buyers[good]:
            market = self.markets[base]
            if source in self.sites:
                if good not in point['exports']:
                    continue
            elif market['demand'][good] <= point['supply'][good]:
                continue
            target = self.depots[base][0]
            jumps = self.distance(source, target)
            if jumps is not None:
                targets.append((jumps, target))
        limit = delivery_range(self.goods[good])
        return sorted((jumps, port) for jumps, port in targets if limit is None or jumps <= limit)

    def point_name(self, name, lang, short):
        value = self.point(name)['name_' + lang]
        if name in self.sites:
            return value
        index = self.depots[self.roots[name]].index(name)
        template = brief.SHORT_BERTH if short else brief.BERTH
        return getattr(template, lang).format(point=value, letter=chr(65 + index))

    def description(self, steps, lots, client, note, lang, short=False):
        result = [getattr(brief.CLIENT, lang).format(company=getattr(OPERATORS[client], lang)),
                  getattr(note, lang), '']
        stops = []
        for delivery, port in steps:
            goods = Counter()
            for lot in lots:
                if (lot.destination if delivery else lot.source) == port:
                    goods[lot.commodity] += lot.boxes
            items = []
            for good, count in goods.items():
                name = self.goods[good]['name_' + lang]
                items.append(getattr(brief.ITEM, lang).format(good=name, count=count))
            action = brief.DELIVERY if delivery else brief.PICKUP
            task = getattr(action, lang).format(cargo=', '.join(items))
            if not stops or stops[-1][0] != port:
                stops.append((port, []))
            stops[-1][1].append(task)

        for number, (port, tasks) in enumerate(stops, 1):
            place = self.point_name(port, lang, short)
            label = getattr(brief.STOP, lang).format(number=number, place=place)
            result.append(label + '   ' + '  /  '.join(tasks))
        return '\n'.join(result)

    def travel(self, base, stops):
        previous = self.markets[base]['system']
        distance = 0
        arrivals = {}
        for name in stops:
            system = self.point(name)['system']
            if (previous, system) not in self.paths:
                return None
            distance += len(self.paths[previous, system]) - 1
            arrivals[name] = distance
            previous = system
        return arrivals

    def in_range(self, base, stops, lots):
        arrivals = self.travel(base, stops)
        if arrivals is None:
            return False
        for lot in lots:
            limit = delivery_range(self.goods[lot.commodity])
            if limit is not None and arrivals[lot.destination] - arrivals[lot.source] > limit:
                return False
        return True

    def crew_supplies(self, base, site):
        market = self.markets[base]
        # У своего склада бригада получает и привозные припасы из запасов базы.
        stock = set(market['supply'])
        if base == site['market']:
            stock.update(market['demand'])
        return [good for good in CREW_SUPPLIES if good in stock]

    def outward_load(self, base, stops, loads):
        start = self.depots[base][0]
        market = self.markets[base]
        first = stops[0]
        if first in self.sites:
            lots = []
            for name in stops:
                if name not in self.sites:
                    continue
                site = self.sites[name]
                good = next((item for item in site['imports'] if item in market['supply']), None)
                if not good:
                    supplies = self.crew_supplies(base, site)
                    if not supplies:
                        raise ValueError(f'No crew supplies at {base} for {name}')
                    good = supplies[len(lots) % len(supplies)]
                lots.append(Lot(good, start, name, 1))
            return lots

        # Склад, выдающий обратную партию, принимает вторсырьё для сортировки.
        # Обычный заказ покупателя имеет приоритет перед возвратом металлолома.
        # По одному контейнеру на каждые четыре места обратной партии.
        boxes = (sum(lot.boxes for lot in loads) + 3) // 4
        for good in sorted(market['supply']):
            if (0, first) in self.destinations(start, good):
                return [Lot(good, start, first, boxes)]
        if 'comm_scrap_metal' in market['supply'] and self.distance(start, first) == 0:
            return [Lot('comm_scrap_metal', start, first, boxes)]
        raise ValueError(f'No outward cargo from {start} to {first}')

    def add(self, base, stops, lots, main, story=None):
        origin = self.depots[base][0]
        if len(set(stops)) != len(stops):
            raise ValueError(f'Duplicate work point in {stops}')

        if not self.in_range(base, stops, lots):
            raise ValueError(f'Cargo exceeds range on {stops}')

        steps = []
        aboard = peak = 0
        ports = []
        jumps = 0
        previous = self.ports[origin].system
        # При возврате на тот же причал его описание общее, а визиты разные.
        outward = []
        if stops[0] != origin:
            outward = self.outward_load(base, stops, lots)
            aboard = peak = sum(lot.boxes for lot in outward)
            if not aboard or aboard > len(self.ports[origin].terminal_slots):
                raise ValueError(f'Invalid outward load at {origin}')
            steps.append((0, origin))
            ports.append(self.ports[origin])
        shipments = outward + lots
        arrivals = {}
        for name in stops:
            port = self.get_port(name, shipments)
            path = self.paths.get((previous, port.system))
            if not path:
                self.issues.append(f'{base}: no legal path {previous} -> {port.system}')
                return
            jumps += len(path) - 1
            arrivals[name] = jumps
            previous = port.system
            if name == origin and ports:
                ports[0] = replace(port, via=tuple(path[1:-1]))
            else:
                ports.append(replace(port, via=tuple(path[1:-1])))

            unload = sum(lot.boxes for lot in shipments if lot.destination == name)
            load = sum(lot.boxes for lot in lots if lot.source == name)
            if unload:
                steps.append((1, name))
                aboard -= unload
            if load:
                steps.append((0, name))
                aboard += load
                peak = max(peak, aboard)
                if name in self.ports and load > len(port.terminal_slots):
                    raise ValueError(f'Terminal capacity exceeded at {name}')
            if not load and not unload:
                raise ValueError(f'Empty stop at {name}')
            if name != stops[-1] and aboard <= 0:
                raise ValueError(f'Empty departure from {name}')

        for lot in shipments:
            good = lot.commodity
            source = self.point(lot.source)
            target = self.point(lot.destination)
            pickup = steps.index((0, lot.source))
            delivery = steps.index((1, lot.destination))
            if lot.boxes <= 0 or pickup >= delivery:
                raise ValueError(f'Invalid cargo order {lot}')
            if lot in outward:
                limit = delivery_range(self.goods[good])
                if limit is not None and arrivals[lot.destination] > limit:
                    raise ValueError(f'Outward cargo exceeds range: {lot}')
            if lot.destination in self.sites and lot.source in self.ports:
                if good in self.crew_supplies(self.roots[lot.source], target):
                    continue
            if good not in source.get('exports', source.get('supply', {})):
                raise ValueError(f'{lot.source} does not supply {good}')
            if lot in outward and good == 'comm_scrap_metal' and lot.destination in self.ports:
                continue
            if good not in target.get('imports', target.get('demand', {})):
                raise ValueError(f'{lot.destination} does not request {good}')
            if lot.source in self.ports and lot.destination in self.ports:
                if good in target['supply'] or source['supply'][good] >= target['demand'][good]:
                    raise ValueError(f'No direct demand for {lot}')

        lots = shipments
        stop_count = len(stops) + int(stops[0] != origin)
        if aboard or not 1 <= peak <= 40 or stop_count + jumps > 32 or len(steps) > 32:
            raise ValueError(f'Invalid route {stops}')
        signature = [base, steps, [vars(lot) for lot in lots]]
        nickname = 'freight_' + hashlib.blake2s(repr(signature).encode(), digest_size=8).hexdigest()
        if nickname in self.names:
            return
        self.names.add(nickname)
        theme = get_theme(main, self.goods[main])
        if story in ('production', 'sensors', 'medical'):
            work = 'production'
        elif story == 'rounds':
            work = 'distribution'
        elif len({lot.source for lot in lots}) > 1 and len({lot.destination for lot in lots}) == 1:
            work = 'collection'
        elif len({lot.destination for lot in lots}) > 1 and len({lot.source for lot in lots}) == 1:
            work = 'distribution'
        elif len(lots) > 1:
            work = 'exchange'
        else:
            work = 'direct'

        if story in ('ore_split', 'dallas', 'baden_reserve', 'distribution'):
            client = 'meridian'
        elif story in ('eberbach', 'berlin'):
            client = 'interspace'
        elif story == 'rounds':
            client = 'wayfarer'
        else:
            client = TRADING_HOUSES[self.markets[base]['traders']]

        note = brief.NOTES[theme]
        if story in STORIES:
            note = STORIES[story].message
        elif outward and stops[0] in self.sites:
            note = brief.SITE_ORDERS[self.sites[stops[0]]['profile']]
        elif outward and outward[0].commodity == 'comm_scrap_metal':
            note = brief.RECYCLING
        elif story == 'rounds':
            note = brief.ROUNDS.get(main, brief.NOTES[story])
        elif story == 'exchange':
            profile = self.sites[stops[1]]['profile']
            note = brief.SITE_ORDERS[profile]
        elif story == 'collection' and main in brief.COLLECTION:
            note = brief.COLLECTION[main]
        elif story in ('distribution', 'collection'):
            if main in brief.GOODS:
                note = brief.GOODS[main].message
            elif main in brief.REASONS:
                note = brief.REASONS[main]
            else:
                note = brief.NOTES[story]
            if note != brief.NOTES[story]:
                action = brief.ACTIONS[story]
                note = MS(note.get_ru() + ' ' + action.get_ru(), note.get_en() + ' ' + action.get_en())
        elif story:
            note = brief.NOTES[story]
        elif peak >= 4 and main in brief.BULK:
            note = brief.BULK[main]
        elif main in brief.REASONS:
            note = brief.REASONS[main]
        elif main in brief.GOODS and len(lots) == 1:
            note = brief.GOODS[main].message

        title = []
        for lang in ('ru', 'en'):
            destination = self.point(stops[-1])['name_' + lang]
            if story == 'rounds':
                name = getattr(brief.ROUNDS_TITLE, lang).format(destination=destination)
            elif story in STORIES:
                name = getattr(STORIES[story].title, lang)
            else:
                name = getattr(brief.HEADING, lang).format(theme=self.goods[main]['name_' + lang], destination=destination)
            title.append(getattr(brief.OFFER, lang).format(slots=peak, title=name))
        for short in (False, True):
            if short and story in SHORT_MESSAGES:
                note = SHORT_MESSAGES[story]
            elif short and story in brief.NOTES:
                note = brief.NOTES[story]
            body = [self.description(steps, lots, client, note, lang, short) for lang in ('ru', 'en')]
            if all(len(line.replace('\n', '\r\n').encode('utf-16-le')) < 2048 for line in body):
                break
        else:
            raise ValueError(f'Briefing exceeds mission window at {nickname}')

        if tuple(title) not in self.titles:
            self.titles[tuple(title)] = self.ids.new_name(MS(*title)).id
        title_id = self.titles[tuple(title)]
        description_id = self.ids.new_name(MS(*body)).id
        boxes = sum(lot.boxes for lot in lots)
        reward = get_reward(boxes, stop_count - 1, jumps)
        self.contracts.append(CONTRACT_TEMPLATE.format(
            nickname=nickname, traders=self.markets[base]['traders'], base=base, capacity=peak,
            reward=reward, title=title_id, description=description_id,
            cargo_type=CARGO[theme], work_type=WORK[work],
            steps='\n'.join(f'step = {action}, {name}' for action, name in steps),
            lots='\n'.join(lot.get_content() for lot in lots),
            ports='\n'.join(port.get_content() for port in ports),
        ))
        returns = self.roots[stops[-1]] == base or (jumps > 0 and ports[-1].system == ports[0].system)
        self.offers.append(dict(nickname=nickname, base=base, terminal=origin, client=client, theme=theme, story=story,
                                stops=stop_count, returns=returns,
                                peak=peak, boxes=boxes, jumps=jumps, reward=reward, steps=steps,
                                title=title_id, description=description_id, work=work,
                                lots=[vars(lot) for lot in lots]))

    def bismarck_orders(self):
        base = 'rh_biz_01_base'
        start, back = self.depots[base][:2]
        dortmund = self.depots['rh_biz_07_base'][0]
        muenster = self.depots['rh_biz_04_base'][0]
        leipzig = self.depots['om15_01_base'][0]
        magdeburg = self.depots['sig13_01_base'][0]
        berlin = self.depots['rh_ber_01_base'][0]

        self.add(base, [start, dortmund, back], [
            Lot('comm_smelter_parts', start, dortmund, 2),
            Lot('comm_glass', dortmund, back, 2),
        ], 'comm_glass', 'kiln')

        self.add(base, [start, muenster, leipzig], [
            Lot('comm_basic_meds', start, muenster, 1),
            Lot('comm_research_equip', start, muenster, 1),
            Lot('comm_med_kits', muenster, leipzig, 2),
        ], 'comm_med_kits', 'medical')

        for size in (2, 4, 8, 12):
            self.add(base, [start, dortmund, muenster, leipzig], [
                Lot('comm_optical_chips', start, muenster, size // 2),
                Lot('comm_glass', dortmund, muenster, size // 2),
                Lot('comm_sensors', muenster, leipzig, size),
            ], 'comm_sensors', 'sensors')

        for size in (2, 4, 8):
            self.add(base, [start, 'om15_66', dortmund], [
                Lot('comm_basic_consumer', start, 'om15_66', 1),
                Lot('comm_roid_niobium', 'om15_66', dortmund, size),
            ], 'comm_roid_niobium', 'matilda')

            self.add(base, [start, berlin, 'sig13_52', magdeburg], [
                Lot('comm_luxury_diamonds', start, berlin, 1),
                Lot('comm_basic_consumer', berlin, 'sig13_52', 1),
                Lot('comm_gas_balloons', 'sig13_52', magdeburg, size),
            ], 'comm_gas_balloons', 'eberbach')

        starke = self.depots['sig8_01_base'][0]
        self.add(base, [start, starke, berlin], [
            Lot('comm_luxury_diamonds', start, berlin, 1),
            Lot('comm_basic_meds', start, starke, 1),
        ], 'comm_luxury_diamonds', 'berlin')

    def direct_orders(self, base):
        start = self.depots[base][0]
        candidates = []
        for good in sorted(self.markets[base]['supply']):
            targets = self.destinations(start, good)
            if targets:
                candidates.append((good, targets))

        # Короткий рейс на каждый доступный товар. У дальних рейсов отдельная выборка.
        for good, targets in candidates:
            target = targets[0][1]
            self.add(base, [start, target], [Lot(good, start, target, 2)], good)
        for index, (good, targets) in enumerate(candidates[:4]):
            for size, position in [(1, 0), (4, len(targets) // 2), (8, -1)]:
                target = targets[position][1]
                self.add(base, [start, target], [Lot(good, start, target, size)], good)

            if len(targets) > 1:
                first = targets[0][1]
                last = targets[1][1]
                lots = [Lot(good, start, first, 1), Lot(good, start, last, 1 if index == 0 else 3)]
                if self.in_range(base, [start, first, last], lots):
                    self.add(base, [start, first, last], lots, good, 'distribution')

        # На длинном плече нужны редкие грузы даже для маленького транспорта.
        valuable = [(good, targets) for good, targets in candidates if delivery_range(self.goods[good]) is None]
        for good, targets in valuable:
            if targets[-1][0] >= 4:
                self.add(base, [start, targets[-1][1]], [Lot(good, start, targets[-1][1], 2)], good)

        large = [(good, targets) for good, targets in candidates if get_theme(good, self.goods[good]) != 'supply']
        if not candidates or all(good == 'comm_scrap_metal' for good, targets in candidates):
            for size in (2, 4, 8):
                self.incoming_order(base, size, optional=bool(candidates))
        for index, size in enumerate(range(12, 41, 4)):
            covered = self.neighbourhood(base, size)

            if not valuable and not covered and size >= 16:
                covered = self.incoming_order(base, size, optional=True)

            # Состав можно заполнить и на нескольких причалах по пути.
            for goods in [valuable, large]:
                if covered and not valuable:
                    break
                if not goods:
                    continue
                offset = index % len(goods)
                for good, targets in goods[offset:] + goods[:offset]:
                    target = targets[-1][1]
                    lots = self.collect_from_depots(base, good, target, size)
                    if lots:
                        story = 'collection' if len(lots) > 1 else None
                        self.add(base, [lot.source for lot in lots] + [target], lots, good, story)
                        covered = True
                        break
                else:
                    continue
                break

            if not covered:
                self.incoming_order(base, size)

    def incoming_order(self, base, size, optional=False):
        # Подобрать обратную партию у местного производителя.
        target = self.depots[base][0]
        for other in sorted(self.depots):
            if other == base or self.markets[other]['system'] != self.markets[base]['system']:
                continue
            start = self.depots[other][0]
            for good in sorted(self.markets[other]['supply']):
                if (0, target) not in self.destinations(start, good):
                    continue
                if size > 8 and get_theme(good, self.goods[good]) == 'supply':
                    if self.neighbourhood(other, size, issuer=base):
                        return True
                    continue
                lots = self.collect_from_depots(other, good, target, size)
                if lots:
                    stops = [lot.source for lot in lots] + [target]
                    self.add(base, stops, lots, good, 'collection' if len(lots) > 1 else None)
                    return True
        if not optional:
            self.issues.append(f'{base}: no local order for {size} slots')
        return False

    def collect_from_depots(self, base, good, target, size):
        start = self.depots[base][0]
        sources = list(self.depots[base])
        capacity = sum(len(self.ports[name].terminal_slots) for name in sources)
        if capacity < size:
            extra = []
            distance = self.distance(start, target)
            for other in sorted(self.depots):
                if other == base or good not in self.markets[other]['supply']:
                    continue
                if self.markets[other]['supply'][good] >= self.point(target)['demand'][good]:
                    continue
                pickup = self.depots[other][0]
                before = self.distance(start, pickup)
                after = self.distance(pickup, target)
                if before is not None and after is not None and before + after <= distance + 1:
                    extra.append((before + after, before, other))
            for total, before, other in sorted(extra):
                trial = sources + self.depots[other]
                if not self.in_range(base, trial + [target], [Lot(good, start, target, 1)]):
                    continue
                sources = trial
                capacity += sum(len(self.ports[name].terminal_slots) for name in self.depots[other])
                if capacity >= size:
                    break

        lots = []
        remaining = size
        for source in sources:
            boxes = min(remaining, len(self.ports[source].terminal_slots))
            lots.append(Lot(good, source, target, boxes))
            remaining -= boxes
            if not remaining:
                return lots
        return []

    def neighbourhood(self, base, size, issuer=None):
        # Одна система погрузки, одна соседняя по пути. Каждый склад получает свою долю.
        system = self.markets[base]['system']
        goods = [good for good in self.markets[base]['supply'] if get_theme(good, self.goods[good]) == 'supply']
        if not goods:
            return False
        goods.sort()
        offset = (size // 4) % len(goods)
        for good in goods[offset:] + goods[:offset]:
            start = self.depots[base][0]
            buyers = defaultdict(list)
            for jumps, target in self.destinations(start, good):
                buyers[self.point(target)['system']].append(target)
            local = buyers.pop(system, [])
            neighbours = sorted(buyers, key=lambda key: (-len(buyers[key]), key))
            choices = [local] + [local + buyers[key] for key in neighbours]
            count = (size + 7) // 8
            for targets in choices:
                if len(targets) < count:
                    continue
                if issuer:
                    home = self.depots[issuer][0]
                    if home not in targets:
                        continue
                    targets = [home] + [target for target in targets if target != home]
                selected = targets[:count]
                cost = min(self.point(target)['demand'][good] for target in selected)
                sources = list(self.depots[base])
                for other in sorted(self.depots):
                    market = self.markets[other]
                    if other != base and market['system'] == system and good in market['supply']:
                        if market['supply'][good] < cost:
                            sources.extend(self.depots[other])

                # Никогда не загружаем больше, чем вмещают выдающие причалы.
                remaining = size
                loads = []
                for source in sources:
                    boxes = min(remaining, len(self.ports[source].terminal_slots))
                    loads.append((source, boxes))
                    remaining -= boxes
                    if not remaining:
                        break
                if remaining:
                    continue

                lots = []
                index = 0
                source, stock = loads[index]
                for number, target in enumerate(selected):
                    due = (size + number) // count
                    while due:
                        if not stock:
                            index += 1
                            source, stock = loads[index]
                        boxes = min(stock, due)
                        lots.append(Lot(good, source, target, boxes))
                        stock -= boxes
                        due -= boxes
                self.add(issuer or base, [port for port, boxes in loads] + selected, lots, good, 'rounds')
                return True
        return False

    def production_orders(self, base):
        start = self.depots[base][0]
        count = 0
        for factory in sorted(self.depots):
            if factory == base or self.markets[factory]['system'] != self.markets[base]['system']:
                continue
            workshop = self.depots[factory][0]
            for product in sorted(self.markets[factory]['supply']):
                inputs = self.goods[product]['inputs']
                if not inputs or len(inputs) > 4:
                    continue
                if not all(item in self.markets[base]['supply'] and
                           (self.distance(start, workshop), workshop) in self.destinations(start, item) for item in inputs):
                    continue
                targets = self.destinations(workshop, product)
                targets = [target for jumps, target in targets if target != start]
                if not targets:
                    continue
                target = targets[0]
                lots = [Lot(item, start, workshop, 1) for item in inputs]
                lots.append(Lot(product, workshop, target, len(inputs)))
                self.add(base, [start, workshop, target], lots, product, 'production')
                count += 1
                if count == 2:
                    return

    def industrial_orders(self):
        groups = defaultdict(list)
        for name, site in sorted(self.sites.items()):
            for good in site['exports']:
                stock = list(site['pods'].values()).count(good)
                if not stock:
                    continue
                targets = self.destinations(name, good)
                if not targets:
                    self.issues.append(f'{name}: no buyer for {good}')
                    continue
                base = site['market']
                if base not in self.depots:
                    self.issues.append(f'{name}: no issuing terminal at {base}')
                    continue
                target = targets[0][1]
                self.add(base, [name, target], [Lot(good, name, target, min(2, stock))], good)
                groups[site['system'], good].append((name, stock))

                # Только явно разрешённое снабжение. Второй груз уже закреплён на предприятии.
                suppliers = []
                for source in sorted(self.depots):
                    point = self.depots[source][0]
                    if point == target:
                        continue
                    jumps = self.distance(point, name)
                    if jumps is None:
                        continue
                    for item in site['imports']:
                        limit = delivery_range(self.goods[item])
                        if limit is not None and jumps > limit:
                            continue
                        if item in self.markets[source]['supply']:
                            suppliers.append((jumps, source, item))
                if suppliers:
                    jumps, source, item = min(suppliers)
                    point = self.depots[source][0]
                    self.add(source, [point, name, target], [
                        Lot(item, point, name, 1),
                        Lot(good, name, target, min(2, stock)),
                    ], good, 'exchange')

        for (system, good), sources in groups.items():
            if len(sources) < 2:
                continue
            name = sources[0][0]
            base = self.sites[name]['market']
            targets = self.destinations(name, good)
            for size in (4, 8, 12, 16, 20, 24, 28, 32, 36, 40):
                target = targets[-1][1] if size >= 16 else targets[0][1]
                lots = []
                remaining = size
                for source, stock in sources:
                    if target not in [port for jumps, port in self.destinations(source, good)]:
                        continue
                    boxes = min(stock, remaining, (size + 2) // 3)
                    lots.append(Lot(good, source, target, boxes))
                    remaining -= boxes
                    if not remaining:
                        break
                if not remaining:
                    self.add(base, [lot.source for lot in lots] + [target], lots, good, 'collection')

    def mining_orders(self):
        base = 'li_cal_01_base'
        start = self.depots[base][0]
        service = self.depots['li_cal_02_base'][0]
        dallas = self.depots['li_col_06_base'][0]
        miners = ['li_cal_61', 'li_cal_62', 'li_cal_63']
        for size in (4, 8, 12, 16, 20, 24, 28, 32, 36, 40):
            coolant = max(1, size // 10)
            lots = [Lot('comm_basic_meds', start, service, 1),
                    Lot('comm_coolant', start, dallas, coolant)]
            for index, miner in enumerate(miners):
                boxes = (size - coolant + index) // 3
                lots.append(Lot(CREW_SUPPLIES[index], service, miner, 1))
                lots.append(Lot('comm_roid_berilium', miner, dallas, boxes))
            self.add(base, [start, service, *miners, dallas], lots, 'comm_roid_berilium', 'dallas')

        base = 'rh_biz_01_base'
        start = self.depots[base][0]
        leipzig = self.depots['om15_01_base'][0]
        chicago = self.depots['li_for_03_base'][0]
        boston = self.depots['li_mnh_08_base'][0]
        manhattan = self.depots['li_mnh_01_base'][0]
        for size in (16, 20, 24, 28, 32, 36, 40):
            part = size // 3
            self.add(base, [start, leipzig, 'om15_66', 'om15_67', 'om15_61', chicago, boston, manhattan], [
                Lot('comm_basic_meds', start, leipzig, 2),
                Lot('comm_basic_consumer', start, 'om15_66', 2),
                Lot('comm_basic_water', start, 'om15_67', 1),
                Lot('comm_basic_oxygen', start, 'om15_61', 1),
                Lot('comm_roid_niobium', 'om15_66', boston, size - 2 * part),
                Lot('comm_roid_niobium', 'om15_67', boston, part),
                Lot('comm_roid_niobium', 'om15_61', chicago, 4),
                Lot('comm_roid_niobium', 'om15_61', boston, part - 4),
                Lot('comm_alloy_heavy', chicago, manhattan, 4),
            ], 'comm_roid_niobium', 'ore_split')

    def solar_orders(self):
        base = 'rh_stut_01_base'
        target = self.depots['rh_stut_06_base'][0]
        sources = ['rh_stut_62', 'rh_stut_61', 'rh_stut_65', 'rh_stut_63', 'rh_stut_64']
        for size in (2, 4, 8, 12, 15):
            lots = []
            remaining = size
            for source in sources:
                lots.append(Lot('comm_power_solar', source, target, min(remaining, 3)))
                remaining -= lots[-1].boxes
                if not remaining:
                    break
            self.add(base, [lot.source for lot in lots] + [target], lots, 'comm_power_solar', 'baden_reserve')

    def generate(self):
        self.bismarck_orders()
        self.mining_orders()
        self.solar_orders()
        for base in sorted(self.depots):
            self.direct_orders(base)
            self.production_orders(base)
        self.industrial_orders()

    def get_content(self):
        lines = ['[Catalog]', f'count = {len(self.contracts)}']
        for name in sorted(self.roots):
            point = self.point(name)
            lines.append(f"point = {name}, {self.roots[name]}, {point['traders']}")
        return '\n'.join(lines) + '\n\n' + '\n'.join(self.contracts)

    def get_report(self):
        companies = {offer['client'] for offer in self.offers}
        return {
            'version': 2,
            'work': {key: {'ru': name.get_ru(), 'en': name.get_en()} for key, name in brief.WORK.items()},
            'themes': {key: {'ru': name.get_ru(), 'en': name.get_en()} for key, name in brief.THEMES.items()},
            'operators': {key: {'ru': name.get_ru(), 'en': name.get_en()}
                          for key, name in OPERATORS.items() if key in companies},
            'issues': self.issues,
            'offers': self.offers,
        }
