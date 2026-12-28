import json

from templates.solar.hacker_panel import HackerPanelManager

from universe.root import UniverseRoot
from universe.sirius import *  # initialize system objects
from universe.system import SiriusSystem
from universe.markets import Market

from tools.data_folder import DataFolder

from text.dividers import SINGLE_DIVIDER, DIVIDER


INITIAL_WORLD_TEMPLATE = 'hardcoded_inis/static_content/initialworld.ini'
NEW_PLAYER_TEMPLATE = 'hardcoded_inis/static_content/newplayer.fl'
DACOM_TEMPLATE = 'hardcoded_inis/static_content/dacom.ini'

UNIVERSE_TEMPLATE = 'hardcoded_inis/static_content/universe.ini'
MBASES_TEMPLATE = 'hardcoded_inis/static_content/mbases.ini'
EMPATHY_TEMPLATE = 'hardcoded_inis/static_content/empathy.ini'


class UniverseManager:

    def __init__(self, lancer_core):
        self.core = lancer_core

        self.ids = self.core.ids.universe
        self.key_ids = self.core.ids.key

        # self.hacker_panels_manager = HackerPanelManager()
        self.universe_root = UniverseRoot()

        self.misc_equip = self.core.misc_equip
        self.weapons = self.core.weapons
        self.shiparch = self.core.shiparch_v2
        self.population = self.core.population

        self.bases_db = {}
        self.bases_list = []

        self.equip_dealers = []
        self.commodity_dealers = []
        self.ship_dealers = []
        self.loadouts = []
        self.infocards_map_items = []

        self.asteroid_definitions = []
        self.templated_nebulas = []
        self.custom_encounters = []
        self.custom_enc_ship_loadouts = []
        self.interior_files = {}
        self.interior_definitions = []
        self.interior_extra_rooms = []
        self.mbases_content = []

        self.used_reward_groups_names = []
        self.used_extra_rooms = []

        self.objects_with_keys = []
        self.keys = []

        self.load_systems()

        self.get_universe_root().do_post_init_actions()

        self.core.store.compile_producers()

        for base in self.bases_list:
            base.compile_base()

        self.load_system_trade_connections()

        self.core.store.compile_consumers()

        for base in self.bases_list:
            base.post_store_load()

        self.load_interiors()
        self.load_custom_encounters()

        self.load_keys()

        self.sync_data()

    def get_random_hacker_panel(self):
        return self.hacker_panels_manager.get_random_hacker_panel()

    def get_universe_root(self):
        return self.universe_root

    def get_base_by_name(self, base_name):
        try:
            return self.bases_db[base_name]
        except IndexError:
            raise Exception('Base %s isnt presented in universe' % base_name)

    def append_reward_group_name(self, system, name):
        if name in self.used_reward_groups_names:
            raise Exception(f'Reward group name {name} already used in {system.NAME}')
        self.used_reward_groups_names.append(name)

    def load_systems(self):
        shop_ammo = self.core.weapons.get_ammo_items()
        for system_class in SiriusSystem.subclasses:
            system = system_class(self.core, self, ids=self.ids, key_ids=self.key_ids)
            self.universe_root.add_system(system)
            if system.have_dynamic_content():
                self.loadouts += system.loadouts
                self.asteroid_definitions += system.asteroid_definitions
                self.templated_nebulas += system.templated_nebulas
                self.objects_with_keys += system.objects_with_keys
                self.custom_encounters += system.custom_encounters

                for dockable in system.get_dockable_objects():
                    if infocard_map := dockable.get_infocard_map():
                        self.infocards_map_items.append(infocard_map)

                    if dockable.IS_BASE and dockable.have_equip_dealer():
                        self.equip_dealers.append(
                            Market(
                                base_nickname=dockable.get_base_nickname(),
                                items=dockable.EQUIP_SET.get_equip_items(
                                    core=self.core,
                                    root_weapon_faction=dockable.WEAPON_FACTION,
                                    root_misc_equip_type=dockable.get_equip_type(),
                                ),
                                shop_ammo=shop_ammo if dockable.SELL_AMMO else [],
                            )
                        )
                    if dockable.IS_BASE and dockable.have_shipdealer():
                        self.ship_dealers.append(
                            Market(
                                base_nickname=dockable.get_base_nickname(),
                                items=dockable.SHIP_SET.get_ships(
                                    core=self.core,
                                ),
                            )
                        )

                    if dockable.have_trader():
                        system.add_base(dockable)

    def get_bases(self):
        return self.bases_list

    def load_system_trade_connections(self):
        for the_system in self.universe_root.get_systems():
            the_system.load_trade_connections()

    def load_interiors(self):
        for the_system in self.universe_root.get_systems():
            if the_system.have_dynamic_content():
                interior_definitions, interior_files, interior_extra_rooms, mbases_content = the_system.get_interiors_data()

                for room in interior_extra_rooms:
                    room_name = room.get_name()
                    if room_name in self.used_extra_rooms:
                        raise Exception(f'Room {room_name} is already used. Wrong name?')

                    self.used_extra_rooms.append(room_name)

                self.interior_definitions += interior_definitions
                self.interior_files.update(interior_files)
                self.interior_extra_rooms += interior_extra_rooms
                self.mbases_content += mbases_content

    def load_custom_encounters(self):
        for custom_enc in self.custom_encounters:
            for ship in custom_enc.get_ships():
                if ship.is_dynamic():
                    npc = ship.npc

                    npc.set_equipment_package(self.population.get_equipment_package(npc))
                    loadout = npc.get_loadout(self.shiparch)

                    self.custom_enc_ship_loadouts.append(loadout)
                    self.core.population.add_npc_to_list(npc)

                faction = self.core.factions.get_by_code(custom_enc.get_faction_code())
                faction.add_npc_ship(ship.get_npc_shiparch_nickname())

    def load_keys(self):
        for static in self.objects_with_keys:
            self.keys.append(static.get_key())

    def get_market_equip(self):
        return DIVIDER.join([dealer.get_market_content() for dealer in self.equip_dealers])

    def get_market_ships(self):
        return DIVIDER.join([dealer.get_market_content() for dealer in self.ship_dealers])

    def get_market_commodities(self):
        return DIVIDER.join([base.get_commodity_market().get_market_content() for base in self.bases_list])

    def get_bases_store_debug_info(self):
        return DIVIDER.join([base.get_debug_table() for base in self.bases_list])

    def get_system_loadouts(self):
        return DIVIDER.join([loadout.build_loadout() for loadout in self.loadouts])

    def get_custom_enc_loadouts(self):
        return DIVIDER.join(self.custom_enc_ship_loadouts)

    def get_system_asteroid_definitions(self):
        return [asteroid_definition.get_file_content() for asteroid_definition in self.asteroid_definitions]

    def get_interior_definitions(self):
        return DIVIDER.join(self.interior_definitions)

    def get_system_definitions(self):
        return DIVIDER.join(system.get_universe_definition() for system in self.universe_root.get_all_systems())

    def get_universe_file_content(self):
        return self.core.tpl_manager.get_result(UNIVERSE_TEMPLATE, {
            'generated_bases': self.get_interior_definitions(),
            'generated_systems': self.get_system_definitions(),
        })

    def get_mbases_content(self):
        return DIVIDER.join(self.mbases_content)

    def get_mbases_file_content(self):
        return self.core.tpl_manager.get_result(MBASES_TEMPLATE, {'generated': self.get_mbases_content()})

    def get_initial_world_locked_docks(self):
        return DIVIDER.join([key.get_initial_world() for key in self.keys])

    def get_new_player_locked_docks(self):
        return DIVIDER.join([key.get_new_player() for key in self.keys])

    def get_key_equip(self):
        return DIVIDER.join([key.get_equip() for key in self.keys])

    def get_key_good(self):
        # return ';blank'
        # Remove key good to keep keys silent
        return DIVIDER.join([key.get_good() for key in self.keys])

    def get_story_locked_docks(self):
        return SINGLE_DIVIDER.join([key.get_story() for key in self.keys])

    def get_dock_key(self):
        return DIVIDER.join([key.get_dock_key() for key in self.keys])

    def get_dock_key_file_content(self):
        return '[locked_docks]\nkey = li_lightgun01\ndocks = sph_base01\nmounted = false\n\n' + self.get_dock_key()

    def get_infocard_map_content(self):
        return SINGLE_DIVIDER.join(['[InfocardMapTable]'] + self.infocards_map_items)

    def get_initial_world_content(self):
        context = {
            'locked_gates': self.get_initial_world_locked_docks(),
            'new_factions': self.core.factions.get_initial_world_content(),
            'new_rep_default': self.core.factions.get_initial_world_empty_reps(),
            'new_rep_hate': self.core.factions.get_initial_world_empty_reps(hate=True),
        }
        return self.core.tpl_manager.get_result(INITIAL_WORLD_TEMPLATE, context)

    def get_new_player_content(self):
        context = {
            'locked_gates': self.get_new_player_locked_docks(),
            'player_factions': self.core.factions.get_player_relations()
        }
        return self.core.tpl_manager.get_result(NEW_PLAYER_TEMPLATE, context)

    def get_dacom_content(self):
        context = {
            'russian': self.core.russian,
            'debug': self.core.dacom_debug,
        }
        return self.core.tpl_manager.get_result(DACOM_TEMPLATE, context)

    def get_empathy_content(self):
        context = {
            'generated': self.core.factions.get_empathy_content(),
        }
        return self.core.tpl_manager.get_result(EMPATHY_TEMPLATE, context)

    def sync_data(self):
        if not self.core.write:
            return

        data_folder = DataFolder(build_to_folder=self.core.build_folder)

        data_folder.sync_universe(self.get_universe_file_content())
        data_folder.sync_mbases(self.get_mbases_file_content())
        data_folder.sync_dock_key(self.get_dock_key_file_content())
        data_folder.sync_infocard_map(self.get_infocard_map_content())
        data_folder.sync_initial_world(self.get_initial_world_content())
        data_folder.sync_new_player(self.get_new_player_content())
        data_folder.sync_empathy(self.get_empathy_content())

        data_folder.sync_dacom(self.get_dacom_content())

        for the_system in self.universe_root.get_all_systems():
            if not the_system.ALLOW_SYNC:
                continue

            data_folder.sync_system(the_system.NAME, the_system.SYSTEMS_ROOT, the_system.SYSTEM_FOLDER, the_system.get_content())

        # Satellite generation fills the root objects' trade_points lists.
        from universe.content.trade_points import get_commodity_map, get_terminal_map
        from universe.content.cargo_routes import (
            BremenDelivery, EberbachDelivery, MarpingenDelivery, MatildaDelivery, RheinlandSupplyRoute,
            TuebingenDelivery, WadernDelivery
        )
        from universe.content.cargo_markets import init_contract_markets
        from universe.content.cargo_contracts import ContractBoard

        terminals = get_terminal_map(self)
        commodities = get_commodity_map(self)
        loadouts = DataFolder().data_path('SOLAR/loadouts.ini').read_bytes()
        connections = init_contract_markets(self, commodities, loadouts)
        board = ContractBoard(terminals, commodities, connections, self.core.ids.generic_misc)
        board.generate()

        data_folder.sync_data_file('MISSIONS/CargoRoute/contracts.ini', board.get_content())
        data_folder.sync_data_file('MISSIONS/CargoRoute/contracts.json', json.dumps(board.get_report(), ensure_ascii=False, indent=2))
        data_folder.sync_data_file('MISSIONS/CargoRoute/terminals.json', json.dumps(terminals, indent=2))
        data_folder.sync_data_file('MISSIONS/CargoRoute/commodities.json', json.dumps(commodities, ensure_ascii=False, indent=2))
        data_folder.sync_data_file('MISSIONS/CargoRoute/route.ini', BremenDelivery(terminals).get_content())
        data_folder.sync_data_file('MISSIONS/CargoRoute/legacy.ini', RheinlandSupplyRoute(terminals).get_content())
        data_folder.sync_data_file('MISSIONS/CargoRoute/matilda.ini', MatildaDelivery(terminals).get_content())
        data_folder.sync_data_file('MISSIONS/CargoRoute/eberbach.ini', EberbachDelivery(terminals).get_content())
        data_folder.sync_data_file('MISSIONS/CargoRoute/wadern.ini', WadernDelivery(terminals).get_content())
        data_folder.sync_data_file('MISSIONS/CargoRoute/marpingen.ini', MarpingenDelivery(terminals, commodities).get_content())
        data_folder.sync_data_file('MISSIONS/CargoRoute/tuebingen.ini', TuebingenDelivery(terminals, commodities).get_content())

        data_folder.sync_solar_gen_loadouts(self.get_system_loadouts())
        data_folder.sync_custom_enc_ships_loadouts(self.get_custom_enc_loadouts())

        from universe.content import debris
        if any(definition.NAME == 'debris' for definition in self.asteroid_definitions):
            debris.sync(data_folder)

        for definition in self.asteroid_definitions:
            data_folder.sync_asteroid_definition(definition.get_file_name(), definition.zone.SUBFOLDER, definition.get_file_content())

        for tpl_nebula in self.templated_nebulas:
            data_folder.sync_templated_nebula(tpl_nebula.get_file_name(), tpl_nebula.GENERATED_NEBULA_SUBFOLDER, tpl_nebula.get_file_content())

        for custom_enc in self.custom_encounters:
            for enc in custom_enc.get_defined_encounters():
                data_folder.sync_custom_encounters(enc.get_nickname(), enc.get_file_content())

        for file_name, content in self.interior_files.items():
            data_folder.sync_interior(file_name, content)

        for room in self.interior_extra_rooms:
            context = room.get_context()
            context['suffix'] = '' if self.core.russian else '_en'
            content = self.core.tpl_manager.get_result(f'room/{room.get_subfolder()}/{room.get_template()}.ini', context)
            data_folder.sync_interior_room(room.get_name(), content)

        from tools.rpg_contacts import CONTACT_CATALOG
        data_folder.sync_data_file('RPG/contacts.ini', CONTACT_CATALOG)

        from managers.parking_commandants import sync_from_universe
        sync_from_universe(self, data_folder)

        from managers.courier_owners import sync_from_universe as sync_courier_owners
        sync_courier_owners(self, data_folder)

        from managers.trade_brokers import sync_from_universe as sync_trade_brokers
        sync_trade_brokers(self, data_folder)

