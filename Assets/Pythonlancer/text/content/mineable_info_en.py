GAS_MINING_GUNS = (
    'Check your weapon descriptions before you set out. Equip at least one gun rated for gas mining. Without '
    'one, it takes much longer to liquefy the gas.'
)

AST_MISSILES = (
    'Even the cheapest missiles, mines and torpedoes can break up stationary asteroids quickly.'
)

DEBRIS_MISSILES = (
    'Even the cheapest missiles, mines and torpedoes can break up stationary scrap blocks quickly.'
)

KEY_SCANNER = (
    'If your scanner can detect valuable objects, it marks the one that holds the key in green on your radar.'
)

WRECK_SCANNER = (
    'If your scanner can detect valuable objects, it marks the wreck that holds the key in green on your '
    'radar.'
)

HOW_TO_HACK = (
    '<PARA/><PARA/>'
    '<TEXT>Approach the panel from the front. Stop within 100 m, point your ship at the panel and select "Hack" under '
    'Special equipment.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/hack01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Click a tile and listen for "Maximum". That is the color you need. Other signals tell you how close the color '
    'is. The longer the bar under a tile, the closer the match. Use the arrows to scroll through the colors. Turn '
    'on symbols to tell similar colors apart by shape and number.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/hack02.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Click all four tiles of the matching color. Five mistakes reset the panel and change the code. Once you '
    'succeed, the key goes straight into your cargo hold.</TEXT><PARA/><PARA/>'
    '<JUST loc="left"/>'
)

ROID_MINER = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>To dock with the asteroid miner, find the key hidden in a nearby asteroid. Fire at one asteroid at a time.</TEXT><PARA/><PARA/>'
    '<TEXT>A white flash means the asteroid is empty. Try another one.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ast01.jpg" width="50%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>A green flash means you found the right asteroid. Keep firing until the key breaks free, then tractor it in.</TEXT><PARA/><PARA/>'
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
    '<TEXT>To dock with the abandoned research base, find the key hidden in a nearby asteroid. Fire at one asteroid at a '
    'time.</TEXT><PARA/><PARA/>'
    '<TEXT>A white flash means the asteroid is empty. Try another one.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ast01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>A green flash means you found the right asteroid. Keep firing until the key breaks free, then tractor it in.</TEXT><PARA/><PARA/>'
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
    '<TEXT>To dock with the gas mining station, find the key hidden in a nearby ice asteroid. Fire at one ice asteroid at '
    'a time.</TEXT><PARA/><PARA/>'
    '<TEXT>A white flash means the asteroid is empty. Try another one.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/ice01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>A green flash means you found the right asteroid. Keep firing until the key breaks free, then tractor it in.</TEXT><PARA/><PARA/>'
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
    '<TEXT>To dock with the abandoned research base, find the key hidden in a nearby ice asteroid. Fire at one ice '
    'asteroid at a time.</TEXT><PARA/><PARA/>'
    '<TEXT>A white flash means the asteroid is empty. Try another one.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/xice01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>A green flash means you found the right asteroid. Keep firing until the key breaks free, then tractor it in.</TEXT><PARA/><PARA/>'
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
    '<TEXT>To dock with the smelter, find the key hidden in a nearby scrap block. Fire at one block at a time.</TEXT><PARA/><PARA/>'
    '<TEXT>A white flash means the block is empty. Try another one.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/deb01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>A green flash means you found the right block. Keep firing until the key breaks free, then tractor it in.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/deb02.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{DEBRIS_MISSILES}</TEXT><PARA/><PARA/>'
    f'<TEXT>{KEY_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/deb_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

BATTLESHIP_HACKABLE = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>'
    'Hack the panel near the battleship to get its docking key.'
    '</TEXT>'
    f'{HOW_TO_HACK}'
    '<POP/></RDL>'
)

BATTLESHIP_LOCKED = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>One of the nearby fighter wrecks holds the key to the battleship.</TEXT><PARA/><PARA/>'
    '<TEXT>Select each wreck and check the Target Status window. The key appears in blue on the wreck that carries it. '
    'Shoot the key loose and tractor it in.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/wreck01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{WRECK_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/deb_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

LUXURY_LOCKED = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>One of the nearby fighter wrecks holds the key to the luxury liner.</TEXT><PARA/><PARA/>'
    '<TEXT>Select each wreck and check the Target Status window. The key appears in blue on the wreck that carries it. '
    'Shoot the key loose and tractor it in.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/wreck01.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    f'<TEXT>{WRECK_SCANNER}</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/deb_radar.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

HACKABLE_LUXURY = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>'
    'Hack the panel near the luxury liner to get its docking key.'
    '</TEXT>'
    f'{HOW_TO_HACK}'
    '<POP/></RDL>'
)

HACKABLE_SOLAR_PLANT = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>'
    'Hack the panel near the solar plant to get its docking key.'
    '</TEXT>'
    f'{HOW_TO_HACK}'
    '<POP/></RDL>'
)

SOLAR_PLANT = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>One of the generators near the solar plant holds the docking key. Test each generator to find the right one.</TEXT><PARA/><PARA/>'
    '<TEXT>Select "Tractor magnet" under Special equipment. Aim the beam at an arrow on the central handle and drag it to '
    'turn the handle.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/sol_connect.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>A green flash identifies the right generator. If you see a white flash, try another one.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/sol02.jpg" width="70%"/><PARA/><PARA/>'
    '<JUST loc="left"/>'
    '<TEXT>Use the magnet to move batteries into the empty sockets until all three are full.</TEXT><PARA/><PARA/>'
    '<TEXT>Turn the handle again. A yellow flash means the generator has started. Tractor in the key that drops nearby.</TEXT><PARA/><PARA/>'
    '<JUST loc="center"/>'
    '<IMAGE src="infocards/sol_power.jpg" width="70%"/><PARA/>'
    '<JUST loc="left"/>'
    '<POP/></RDL>'
)

STATION_RUINS = 'Look for docking ports near the station ruins. You can hack the panels beside them to gain access.'

HACKABLE_STATION = (
    '<?xml version="1.0" encoding="UTF-16"?>'
    '<RDL><PUSH/>'
    '<TEXT>'
    'Hack the panel beside the docking port to get its access key.'
    '</TEXT>'
    f'{HOW_TO_HACK}'
    '<POP/></RDL>'
)
