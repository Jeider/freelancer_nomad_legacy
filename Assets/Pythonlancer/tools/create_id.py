import sys


# CFLIDMaker uses a 30-bit CRC. 0x28004000 is 0x8005 reflected over 30 bits.
def build_id_table():
    table = []
    for value in range(256):
        for bit in range(8):
            if value & 1:
                value = (value >> 1) ^ 0x28004000
            else:
                value >>= 1
        table.append(value)
    return table


ID_TABLE = build_id_table()


class CreateId(object):

    @staticmethod
    def create_id(nickname):
        encoding = 'mbcs' if sys.platform == 'win32' else 'utf-8'
        name = nickname.encode(encoding)[:255].lower()
        crc = 0
        for byte in name:
            index = (crc ^ byte) & 0xFF
            crc = ID_TABLE[index] ^ (crc >> 8)

        # The game reverses the byte order before setting the static ID flag.
        value = int.from_bytes(crc.to_bytes(4, 'little'), 'big')
        return (value >> 2) | 0x80000000

    @staticmethod
    def get_id(nickname):
        base, separator, room = nickname.partition('/')
        base_id = CreateId.create_id(base)
        if separator:
            return CreateId.create_id(f'{base_id:X}_{room}')
        return base_id

    @staticmethod
    def get_hex_id(nickname):
        return hex(CreateId.get_id(nickname))

    @staticmethod
    def get_audio_id(nickname):
        return f'0x{CreateId.get_id(nickname):X}'

    @staticmethod
    def get_int_id(nickname):
        return str(CreateId.get_id(nickname))

    @staticmethod
    def run_command(nickname):
        # Keep the original -h -oc columns for callers that read the raw result.
        value = CreateId.get_id(nickname)
        return [str(value), hex(value), f'"{nickname}"\r\n']
