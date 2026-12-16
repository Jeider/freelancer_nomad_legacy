"""Export the terminals already created by each base. Never generate satellites here."""


def get_terminal_map(universe):
    bases = {}
    for base in universe.bases_list:
        root = base.get_system_object()
        if not base.system.ALLOW_SYNC:
            continue
        bases[base.get_name()] = {
            'system': base.system.NAME,
            'object': root.get_space_object_name(),
            'voice_name': base.get_base_msg_relative(),
            'terminals': [
                {'nickname': point.nickname, 'archetype': point.archetype, 'position': point.position}
                for point in root.get_trade_points()
            ],
        }
    return {'version': 1, 'bases': bases}


def get_commodity_map(universe):
    from universe.content import main_objects, meta, mineable

    store = universe.core.store
    goods = {}
    markets = {}
    sites = {}
    fields = {}

    for item in store.get_commodities():
        name = item.get_ru_name_clean()
        inputs = meta.CONSUMES_PER_PRODUCE.get(item.ALIAS, [])
        goods[item.get_nickname()] = {
            'name_ru': name.get_ru(),
            'name_en': name.get_en(),
            'description_ru': item.RU_INFO.get_ru(),
            'description_en': item.RU_INFO.get_en(),
            'ids_name': item.get_ids_name(),
            'ids_info': item.get_ids_info(),
            'category': item.courier_class(),
            'base_price': item.get_default_price(),
            'variance_percent': item.PRICE_VARIANCE_PERCENT,
            'pod_appearance': 'cargopod_' + item.get_pod(),
            'units_per_container': item.get_units_per_container(),
            'inputs': [store.get_by_name(key).get_nickname() for key in inputs],
        }

    for base in universe.bases_list:
        if not base.system.ALLOW_SYNC or base.system.IS_STORY or base.is_story():
            continue
        if not base.calc_store() or isinstance(base.props, (meta.GenericLockedBase, meta.PirateStation)):
            continue

        supply = {}
        demand = {}
        resale = {}
        for item in base.get_commodities_values():
            nickname = item.get_nickname()
            if item.is_produce():
                supply[nickname] = item.get_produce_price()
            if item.consume:
                demand[nickname] = item.get_purchase_price()
            if item.resell and not item.is_produce():
                resale[nickname] = item.get_purchase_price()

        root = base.get_system_object()
        markets[base.get_name()] = {
            'system': base.system.NAME,
            'object': root.get_space_object_name(),
            'terminals': [point.nickname for point in root.get_trade_points()],
            'supply': supply,
            'demand': demand,
            'resale': resale,
        }

    for system in universe.get_universe_root().get_systems():
        if not system.ALLOW_SYNC or system.IS_STORY:
            continue

        for obj in system.get_dockable_objects():
            if not obj.CARGO_MARKET or obj.is_story():
                continue
            if obj.CARGO_MARKET not in markets:
                raise ValueError(f'Unknown cargo market {obj.CARGO_MARKET} for {obj.get_space_object_name()}')

            sites[obj.get_space_object_name()] = {
                'system': system.NAME,
                'market': obj.CARGO_MARKET,
                'archetype': obj.ARCHETYPE,
                'position': obj.get_position(),
                'exports': [store.get_by_name(key).get_nickname() for key in obj.CARGO_EXPORTS],
                'imports': [store.get_by_name(key).get_nickname() for key in obj.CARGO_IMPORTS],
            }
            if isinstance(obj, main_objects.DebrisManufactoring):
                sites[obj.get_space_object_name()]['pods'] = {
                    hp: item.get_nickname() for hp, item in obj.get_cargo_pods().items()
                }

        for field in system.get_mineable_objects():
            if not isinstance(field, mineable.AsteroidRewardField):
                continue
            commodity = field.rewards_group.REWARD_ITEM
            if commodity not in goods:
                continue
            fields[field.get_reward_field_name()] = {
                'system': system.NAME,
                'position': field.get_position(),
                'commodity': commodity,
            }

    return {
        'version': 1,
        'goods': goods,
        'markets': markets,
        'sites': sites,
        'fields': fields,
    }
