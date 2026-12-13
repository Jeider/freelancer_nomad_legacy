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
            'terminals': [
                {'nickname': point.nickname, 'archetype': point.archetype, 'position': point.position}
                for point in root.get_trade_points()
            ],
        }
    return {'version': 1, 'bases': bases}
