"""Export parking contacts selected by Pythonlancer to an offline folder."""
from pathlib import Path
import argparse
import json
import re
import sys

NAME_ID = 238390


def data_folder_type(game):
    """Use Pythonlancer's single DATA writer, including when run from this repo."""
    pythonlancer = game / 'Assets/Pythonlancer'
    if str(pythonlancer) not in sys.path:
        sys.path.insert(0, str(pythonlancer))
    from tools.data_folder import DataFolder
    return DataFolder


def sections(path):
    data = path.read_bytes()
    try:
        text = data.decode('utf-8-sig')
    except UnicodeDecodeError:
        text = data.decode('cp1251')
    result = []
    for line in text.splitlines():
        line = line.split(';', 1)[0].strip()
        if line.startswith('[') and line.endswith(']'):
            result.append((line[1:-1].lower(), {}))
        elif '=' in line and result:
            key, value = line.split('=', 1)
            result[-1][1].setdefault(key.strip().lower(), []).append(value.strip())
    return result


def one(section, key, default=''):
    return section.get(key, [default])[-1]


def datafile(game, relative):
    root = (game / 'DATA').resolve()
    path = (root / relative.replace('\\', '/')).resolve()
    if not path.is_relative_to(root):
        raise ValueError('Path outside DATA: ' + relative)
    return path


def dialogue(base, seller):
    from files.rpg_reputation import parking_denial_ini
    text = f'[Dialog]\nnickname = {seller}_dialog\nstart = parking_start\nparking_base = {base}\nparking_seller = {seller}\n'
    nodes = {
        'parking_start': ('Стоянка: {base}. Куплено мест: {owned} из {maximum}. Занято: {used}. Цена места: {price} кредитов.',
                          'Parking: {base}. Owned: {owned} of {maximum}. Occupied: {used}. A slot costs {price} credits.'),
        'parking_confirm': ('Купить одно постоянное место на базе «{base}» за {price} кредитов?',
                            'Buy one permanent parking slot at {base} for {price} credits?'),
        'parking_success': ('Место оплачено. Теперь у вас {owned} из {maximum} мест на этой базе.',
                            'Slot purchased. You now own {owned} of {maximum} slots at this base.'),
        'parking_no_money': ('Недостаточно кредитов. Покупка не состоялась.', 'Not enough credits. No purchase was made.'),
        'parking_maximum': ('Вы уже приобрели максимальное число мест на этой базе.', 'You already own the maximum number of slots at this base.'),
        'parking_error': ('Покупка не состоялась. Уточните условия ещё раз.', 'No purchase was made. Please request a new quote.'),
        'parking_help': ('Место действует только на этой базе и остаётся вашим после вывоза корабля. Активный корабль места не занимает. На полной стоянке можно обменять корабли.',
                         'Slots belong to this base and remain yours after collecting a ship. Your active ship uses no slot. You can switch ships even when parking is full.'),
    }
    for name, (ru, en) in nodes.items():
        text += f'\n[DialogNode]\nnickname = {name}\ntext_ru = {ru}\ntext_en = {en}\n'

    def choice(node, ru, en, target='', action=''):
        return (f'\n[DialogChoice]\nnode = {node}\ntext_ru = {ru}\ntext_en = {en}\n' +
                (f'goto = {target}\n' if target else '') + (f'action = {action}\n' if action else ''))
    text += choice('parking_start', 'Купить место', 'Buy a slot', 'parking_confirm', 'quote_parking')
    text += choice('parking_start', 'Как работает стоянка?', 'How does parking work?', 'parking_help')
    text += choice('parking_start', 'До встречи', 'Goodbye', action='close')
    text += choice('parking_confirm', 'Подтверждаю покупку', 'Confirm purchase', action='buy_parking')
    text += choice('parking_confirm', 'Отмена', 'Cancel', 'parking_start')
    for name in nodes:
        if name in ('parking_start', 'parking_confirm'):
            continue
        text += choice(name, 'Назад', 'Back', 'parking_start')
        text += choice(name, 'До встречи', 'Goodbye', action='close')
    return parking_denial_ini(text)


def generate(game, output, *, folder=None):
    game, output = game.resolve(), output.resolve()
    if output.is_relative_to((game / 'DATA').resolve()):
        raise ValueError('Output must be a game/staging root, not a directory inside game DATA')
    if folder is None:
        folder = data_folder_type(game)(root=output)
    if folder.get_root().resolve() != output:
        raise ValueError('DataFolder destination must match the output root')
    if output == game:
        raise ValueError('Parking is published by the Pythonlancer universe generator')

    project = game / 'Assets/Pythonlancer'
    registry = json.loads((project / 'story/rpg/parking_commandants.json').read_text(encoding='utf-8'))

    from managers.parking_commandants import plan
    files, _, managers = plan(project, folder, registry)
    contacts = {name: content for name, content in files.items()
                if name in ('RPG/ship_parking.ini', 'RPG/parking_contacts.ini') or name.startswith('RPG/parking/')}
    folder.sync_ship_parking(contacts)
    report = dict(managers=managers)
    (output / 'parking_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    return {'DATA/' + path: content for path, content in contacts.items()}, report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game-root', type=Path, default=Path('D:/Games/FL_MOD'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    generate(args.game_root.resolve(), args.output.resolve())
