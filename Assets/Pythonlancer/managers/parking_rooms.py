"""Check the ship dealer in the actual room used by a base. Never rewrite a room."""
from managers.parking_commandants import parse, one


def parking_rooms(rooms, read):
    result = []
    for kind, room in rooms:
        if kind != 'room':
            continue
        nickname = one(room, 'nickname')
        path = one(room, 'file').replace('\\', '/')
        hotspots = [row for key, row in parse(read(path)) if key == 'hotspot']
        dealers = [row for row in hotspots if one(row, 'behavior').lower() == 'startshipdealer']
        if not dealers:
            continue

        virtual_room = one(dealers[0], 'virtual_room')
        if (virtual_room or nickname).lower() != 'shipdealer':
            raise ValueError('Ship sales outside ShipDealer: ' + path)

        parking = [row for row in hotspots if one(row, 'behavior').lower() == 'startshippark']
        if len(parking) != 1:
            raise ValueError('Expected one parking hotspot at ShipDealer: ' + path)

        # Fixed planet interiors can have a shared hotspot. The client also checks the active tab.
        tab = one(parking[0], 'virtual_room')
        generated = path.lower().startswith('universe/generated_rooms/')
        if (tab or generated) and tab.lower() != virtual_room.lower():
            raise ValueError('Parking must use the same virtual room as ship sales: ' + path)

        result.append(dict(room=nickname, file=path, virtual_room=virtual_room))
    return result
