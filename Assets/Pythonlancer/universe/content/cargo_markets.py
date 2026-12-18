"""Дополнительные данные торговых точек для составления контрактов."""
from managers.courier_owners import courier_employer
from managers.parking_commandants import parse, one
from universe.content import main_objects


def get_cargo_pods(loadouts):
    result = {}
    for kind, row in parse(loadouts):
        if kind != 'loadout':
            continue

        mounts = set()
        for item in row.get('equip', []):
            parts = item.split(',')
            if len(parts) >= 2 and parts[0].strip().lower().startswith('cargopod_'):
                mounts.add(parts[1].strip())

        pods = {}
        for item in row.get('cargo', []):
            parts = item.split(',')
            if len(parts) < 3 or parts[2].strip() not in mounts:
                continue
            if int(parts[1]) > 0:
                pods[parts[2].strip()] = parts[0].strip()

        if pods:
            result[one(row, 'nickname').lower()] = pods
    return result


def get_market_info(obj):
    name = obj.get_ru_name()
    return {
        'name_ru': name.get_ru().replace('+', '').strip(),
        'name_en': name.get_en().replace('+', '').strip(),
        'ids_name': obj.get_base_string_id(),
        'traders': courier_employer(obj.get_space_faction_code()),
    }


def init_contract_markets(universe, commodities, loadouts):
    markets = commodities['markets']
    sites = commodities['sites']
    cargo_pods = get_cargo_pods(loadouts)

    for base in universe.bases_list:
        if base.get_name() in markets:
            markets[base.get_name()].update(get_market_info(base.get_system_object()))

    connections = {}
    for system in universe.get_universe_root().get_systems():
        if not system.ALLOW_SYNC or system.IS_STORY:
            continue

        connections[system.NAME] = sorted(target.NAME for target in system.lawful_connections)
        for obj in system.get_dockable_objects():
            if not obj.CARGO_MARKET or obj.is_story():
                continue

            site = sites[obj.get_space_object_name()]
            site.update(get_market_info(obj))
            if isinstance(obj, main_objects.DebrisManufactoring):
                site['profile'] = 'foundry'
                continue
            if isinstance(obj, main_objects.SolarPlant):
                site['profile'] = 'solar'
                # У солнечной установки нет фракции. Договоры ведут торговцы её рынка.
                site['traders'] = markets[site['market']]['traders']
            elif isinstance(obj, main_objects.GasMinerOld):
                site['profile'] = 'gas'
            elif isinstance(obj, main_objects.RoidMiner):
                site['profile'] = 'miner'
            else:
                raise ValueError(f'No cargo profile for {obj.get_space_object_name()}')

            loadout = obj.get_loadout()
            site['pods'] = cargo_pods.get(loadout.lower(), {}) if loadout else {}

    return connections
