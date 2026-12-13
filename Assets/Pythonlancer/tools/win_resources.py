"""Win32 DLL resources and UTF-16 string tables. Load modules as data only."""
import ctypes as c
from ctypes import wintypes as w
import struct


k = c.WinDLL('kernel32', use_last_error=True)
ptr = c.c_void_p
type_cb = c.WINFUNCTYPE(w.BOOL, ptr, ptr, ptr)
name_cb = c.WINFUNCTYPE(w.BOOL, ptr, ptr, ptr, ptr)
lang_cb = c.WINFUNCTYPE(w.BOOL, ptr, ptr, ptr, w.WORD, ptr)


def api(name, args, result):
    fn = getattr(k, name)
    fn.argtypes, fn.restype = args, result
    return fn


load = api('LoadLibraryExW', [w.LPCWSTR, ptr, w.DWORD], ptr)
free = api('FreeLibrary', [ptr], w.BOOL)
types = api('EnumResourceTypesW', [ptr, type_cb, ptr], w.BOOL)
names = api('EnumResourceNamesW', [ptr, ptr, name_cb, ptr], w.BOOL)
langs = api('EnumResourceLanguagesW', [ptr, ptr, ptr, lang_cb, ptr], w.BOOL)
find = api('FindResourceExW', [ptr, ptr, ptr, w.WORD], ptr)
size = api('SizeofResource', [ptr, ptr], w.DWORD)
load_res = api('LoadResource', [ptr, ptr], ptr)
lock = api('LockResource', [ptr], ptr)
begin = api('BeginUpdateResourceW', [w.LPCWSTR, w.BOOL], ptr)
update = api('UpdateResourceW', [ptr, ptr, ptr, w.WORD, ptr, w.DWORD], w.BOOL)
end = api('EndUpdateResourceW', [ptr, w.BOOL], w.BOOL)


def check(value):
    if not value:
        raise c.WinError(c.get_last_error())
    return value


def resource_key(value):
    return value if value <= 65535 else c.wstring_at(value)


def resources(path):
    handle = check(load(str(path), None, 2))
    result, errors = {}, []
    @lang_cb
    def on_lang(h, t, n, lang, _):
        try:
            r = check(find(h, t, n, lang))
            result[(resource_key(t), resource_key(n), lang)] = c.string_at(check(lock(check(load_res(h, r)))), size(h, r))
            return True
        except Exception as e:
            errors.append(e)
            return False
    @name_cb
    def on_name(h, t, n, _):
        return langs(h, t, n, on_lang, None)
    @type_cb
    def on_type(h, t, _):
        return names(h, t, on_name, None)
    try:
        ok = types(handle, on_type, None)
        if errors:
            raise errors[0]
        check(ok)
    finally:
        check(free(handle))
    return result


def decode_block(data):
    result, offset = [], 0
    for _ in range(16):
        length, = struct.unpack_from('<H', data, offset)
        offset += 2
        result.append(data[offset:offset + 2 * length].decode('utf-16-le'))
        offset += 2 * length
    if offset > len(data) or any(data[offset:]):
        raise ValueError('Invalid string-table data')
    return result


def encode_block(strings):
    result = b''
    for s in strings:
        encoded = s.encode('utf-16-le')
        result += struct.pack('<H', len(encoded) // 2) + encoded
    return result
