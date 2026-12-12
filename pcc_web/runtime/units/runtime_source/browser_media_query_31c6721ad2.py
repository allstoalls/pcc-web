# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_media_query_ts_JsBrowserM_7c5b060e29(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566366436353634363936313566373137353635373237393566373437335f7334613733343237323666373737333635373234643635363436393631353137353635373237393566333433323332"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(0)

    @property
    def _slot_light_99a7026172(self):
        return self._cell(1)

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(2)

class Type_t2p_rt_browser_media_query_ts_Tokens_494_1f4bc27b47(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566366436353634363936313566373137353635373237393566373437335f733534366636623635366537333566333433393334"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(0)

    @property
    def _slot_at_b1d6b91b67(self):
        return self._cell(1)

    @property
    def _slot_valid_ec654fac95(self):
        return self._cell(2)

def fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, local_t2p_l5858_01300d9f9d_0, local_t2p_l5859_9939220a60_1, local_t2p_l5860_78dc0d1db3_2):
    "Generated function: fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf"
    with state._heap.frame(state, (local_t2p_l5858_01300d9f9d_0, local_t2p_l5859_9939220a60_1, local_t2p_l5860_78dc0d1db3_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l5858_01300d9f9d_0.get()
                        value_5 = local_t2p_l5859_9939220a60_1.get()
                        value_6 = local_t2p_l5860_78dc0d1db3_2.get()
                        value_7 = Type_t2p_rt_browser_media_query_ts_JsBrowserM_7c5b060e29(value_4, value_5, value_6)
                        local_t2p_l5861_d23180bb33_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l5861_d23180bb33_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_query_ts_tokens_663_c11647b170 = False
def fn_t2p_rt_browser_media_query_ts_tokens_663_c11647b170(state, local_t2p_l5862_a82f60927a_0):
    "Generated function: fn_t2p_rt_browser_media_query_ts_tokens_663_c11647b170"
    global _linked_fn_t2p_rt_browser_media_query_ts_tokens_663_c11647b170, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_media_query_ts_tokens_663_c11647b170:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_media_query_ts_tokens_663_c11647b170 = True
    with state._heap.frame(state, (local_t2p_l5862_a82f60927a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l5862_a82f60927a_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l5863_e6e800d492_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l5863_e6e800d492_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l5864_4a0ef52252_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l5865_a0bd44729e_10 = _roots.bind(_Cell(value_10))
                    finally:
                        _roots.heap.poll()
                    value_12 = _roots.keep(local_t2p_l5865_a0bd44729e_10)
                    value_13 = _roots.keep(value_12)
                local_t2p_l5866_51993bf050_13 = _roots.bind(_Cell(value_13))
            try:
                local_t2p_l5867_653b478ae5_14 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_16 = local_t2p_l5867_653b478ae5_14
                        value_17 = local_t2p_l5864_4a0ef52252_8.get()
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        value_19 = len(value_18.cells)
                        value_20 = int(value_19) & ((1 << 64) - 1)
                        value_21 = float(value_20)
                        value_22 = value_16 < value_21
                        value_23 = value_22
                    finally:
                        _roots.heap.poll()
                    if not value_23:
                        break
                    try:
                        try:
                            value_24 = local_t2p_l5864_4a0ef52252_8.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = local_t2p_l5867_653b478ae5_14
                            value_27 = value_26
                            if math.isnan(value_27):
                                value_27 = 0
                            elif math.isinf(value_27):
                                value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                            else:
                                value_27 = int(value_27)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            if value_28 < 0 or value_28 >= len(value_25.cells):
                                raise PortableFault(1, None)
                            value_29 = value_25.cells[value_28].get()
                            local_t2p_l5868_fdfb5036ec_29 = value_29
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_31 = local_t2p_l5868_fdfb5036ec_29
                            value_32 = value_31 == 9.0
                            value_33 = value_32
                            if not value_32:
                                value_34 = local_t2p_l5868_fdfb5036ec_29
                                value_35 = value_34 == 10.0
                                value_33 = value_35
                            value_36 = value_33
                            if not value_33:
                                value_37 = local_t2p_l5868_fdfb5036ec_29
                                value_38 = value_37 == 12.0
                                value_36 = value_38
                            value_39 = value_36
                            if not value_36:
                                value_40 = local_t2p_l5868_fdfb5036ec_29
                                value_41 = value_40 == 13.0
                                value_39 = value_41
                            value_42 = value_39
                            if not value_39:
                                value_43 = local_t2p_l5868_fdfb5036ec_29
                                value_44 = value_43 == 32.0
                                value_42 = value_44
                            if value_42:
                                try:
                                    value_45 = local_t2p_l5867_653b478ae5_14
                                    value_46 = value_45 + 1.0
                                    local_t2p_l5867_653b478ae5_14 = value_46
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    raise _Continue()
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_47 = local_t2p_l5868_fdfb5036ec_29
                            value_48 = value_47 == 40.0
                            value_49 = value_48
                            if not value_48:
                                value_50 = local_t2p_l5868_fdfb5036ec_29
                                value_51 = value_50 == 41.0
                                value_49 = value_51
                            value_52 = value_49
                            if not value_49:
                                value_53 = local_t2p_l5868_fdfb5036ec_29
                                value_54 = value_53 == 58.0
                                value_52 = value_54
                            value_55 = value_52
                            if not value_52:
                                value_56 = local_t2p_l5868_fdfb5036ec_29
                                value_57 = value_56 == 44.0
                                value_55 = value_57
                            if value_55:
                                with _roots.heap.statement_context:
                                    value_58 = local_t2p_l5866_51993bf050_13.get()
                                    _roots.operands[-1].append(value_58)
                                    if value_58 is None:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.get()
                                    _roots.operands[-1].append(value_59)
                                    value_60 = local_t2p_l5864_4a0ef52252_8.get()
                                    _roots.operands[-1].append(value_60)
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = local_t2p_l5867_653b478ae5_14
                                    value_63 = _roots.keep(value_62)
                                    if math.isnan(value_63):
                                        value_63 = 0
                                    elif math.isinf(value_63):
                                        value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                    else:
                                        value_63 = int(value_63)
                                    value_64 = int(value_63) & ((1 << 64) - 1)
                                    value_65 = local_t2p_l5867_653b478ae5_14
                                    value_66 = value_65 + 1.0
                                    value_67 = _roots.keep(value_66)
                                    if math.isnan(value_67):
                                        value_67 = 0
                                    elif math.isinf(value_67):
                                        value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                    else:
                                        value_67 = int(value_67)
                                    value_68 = int(value_67) & ((1 << 64) - 1)
                                    if value_64 < 0 or value_68 < value_64 or value_68 > len(value_61.cells):
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_69 = _roots.keep(bytearray())
                                    for value_70 in range(value_64, value_68):
                                        value_71 = _roots.keep(value_61.cells[value_70].get())
                                        if not (0 <= value_71 <= 65535) or int(value_71) != value_71:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_72 = _roots.keep(int(value_71))
                                        value_69.append(value_72 & 255)
                                        value_69.append(value_72 >> 8)
                                    try:
                                        value_73 = value_69.decode('utf-16-le')
                                    except UnicodeDecodeError:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_74 = _roots.keep(value_59.capacity)
                                    try:
                                        value_59.cells.append(_Cell(value_73))
                                        value_75 = _roots.keep(len(value_59.cells))
                                        value_59.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                                        if value_59.capacity != value_74:
                                            value_59.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                try:
                                    value_76 = local_t2p_l5867_653b478ae5_14
                                    value_77 = value_76 + 1.0
                                    local_t2p_l5867_653b478ae5_14 = value_77
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    raise _Continue()
                            else:
                                pass
                        try:
                            value_78 = local_t2p_l5867_653b478ae5_14
                            local_t2p_l5869_4ddde018ba_78 = value_78
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_80 = local_t2p_l5867_653b478ae5_14
                                    value_81 = local_t2p_l5864_4a0ef52252_8.get()
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    value_83 = len(value_82.cells)
                                    value_84 = int(value_83) & ((1 << 64) - 1)
                                    value_85 = float(value_84)
                                    value_86 = value_80 < value_85
                                    value_87 = value_86
                                finally:
                                    _roots.heap.poll()
                                if not value_87:
                                    break
                                try:
                                    try:
                                        value_88 = local_t2p_l5864_4a0ef52252_8.get()
                                        if value_88 is None:
                                            raise PortableFault(1, None)
                                        value_89 = value_88.get()
                                        value_90 = local_t2p_l5867_653b478ae5_14
                                        value_91 = value_90
                                        if math.isnan(value_91):
                                            value_91 = 0
                                        elif math.isinf(value_91):
                                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                        else:
                                            value_91 = int(value_91)
                                        value_92 = int(value_91) & ((1 << 64) - 1)
                                        if value_92 < 0 or value_92 >= len(value_89.cells):
                                            raise PortableFault(1, None)
                                        value_93 = value_89.cells[value_92].get()
                                        local_t2p_l5870_7b3fed382e_93 = value_93
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_95 = local_t2p_l5870_7b3fed382e_93
                                        value_96 = value_95 >= 65.0
                                        value_97 = value_96
                                        if value_96:
                                            value_98 = local_t2p_l5870_7b3fed382e_93
                                            value_99 = value_98 <= 90.0
                                            value_97 = value_99
                                        value_100 = value_97
                                        if not value_97:
                                            value_101 = local_t2p_l5870_7b3fed382e_93
                                            value_102 = value_101 >= 97.0
                                            value_103 = value_102
                                            if value_102:
                                                value_104 = local_t2p_l5870_7b3fed382e_93
                                                value_105 = value_104 <= 122.0
                                                value_103 = value_105
                                            value_100 = value_103
                                        value_106 = value_100
                                        if not value_100:
                                            value_107 = local_t2p_l5870_7b3fed382e_93
                                            value_108 = value_107 == 45.0
                                            value_106 = value_108
                                        value_109 = value_106
                                        if not value_106:
                                            value_110 = local_t2p_l5870_7b3fed382e_93
                                            value_111 = value_110 == 95.0
                                            value_109 = value_111
                                        value_112 = _roots.keep(not (value_109))
                                        if value_112:
                                            def value_113():
                                                nonlocal local_t2p_l5867_653b478ae5_14, local_t2p_l5868_fdfb5036ec_29, local_t2p_l5869_4ddde018ba_78, local_t2p_l5870_7b3fed382e_93
                                                with _roots.heap.statement_context:
                                                    raise _Break()
                                            value_113()
                                        else:
                                            pass
                                    try:
                                        value_114 = local_t2p_l5867_653b478ae5_14
                                        value_115 = value_114 + 1.0
                                        local_t2p_l5867_653b478ae5_14 = value_115
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    pass
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        with _roots.heap.statement_context:
                            value_116 = local_t2p_l5867_653b478ae5_14
                            value_117 = local_t2p_l5869_4ddde018ba_78
                            value_118 = value_116 == value_117
                            if value_118:
                                with _roots.heap.statement_context:
                                    value_119 = _Cell("t2p: media query token/feature is outside the qualified browser grammar")
                                    _roots.operands[-1].append(value_119)
                                    value_120 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_119)
                                    _roots.operands[-1].append(value_120)
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_121():
                                                nonlocal local_t2p_l5867_653b478ae5_14, local_t2p_l5868_fdfb5036ec_29, local_t2p_l5869_4ddde018ba_78
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_122 = _Vector([], 0)
                                                        local_t2p_l5871_875ffe2e1f_122 = _roots.bind(_Cell(value_122))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_124 = _roots.keep(local_t2p_l5871_875ffe2e1f_122)
                                                    value_125 = _roots.keep(value_124)
                                                return value_125
                                            value_126 = _roots.keep(value_121())
                                            value_127 = _roots.keep(Type_t2p_rt_browser_media_query_ts_Tokens_494_1f4bc27b47(value_126, 0.0, False))
                                            local_t2p_l5872_97d50bcbc2_127 = _roots.bind(_Cell(value_127))
                                        value_129 = _roots.keep(local_t2p_l5872_97d50bcbc2_127)
                                        value_130 = _roots.keep(value_129)
                                    _roots.operands[0].append(value_130)
                                    return value_130
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_131 = local_t2p_l5866_51993bf050_13.get()
                            _roots.operands[-1].append(value_131)
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131.get()
                            _roots.operands[-1].append(value_132)
                            value_133 = local_t2p_l5864_4a0ef52252_8.get()
                            _roots.operands[-1].append(value_133)
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133.get()
                            _roots.operands[-1].append(value_134)
                            value_135 = local_t2p_l5869_4ddde018ba_78
                            value_136 = _roots.keep(value_135)
                            if math.isnan(value_136):
                                value_136 = 0
                            elif math.isinf(value_136):
                                value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                            else:
                                value_136 = int(value_136)
                            value_137 = int(value_136) & ((1 << 64) - 1)
                            value_138 = local_t2p_l5867_653b478ae5_14
                            value_139 = _roots.keep(value_138)
                            if math.isnan(value_139):
                                value_139 = 0
                            elif math.isinf(value_139):
                                value_139 = ((1 << 64) - 1) if value_139 > 0 else 0
                            else:
                                value_139 = int(value_139)
                            value_140 = int(value_139) & ((1 << 64) - 1)
                            if value_137 < 0 or value_140 < value_137 or value_140 > len(value_134.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_141 = _roots.keep(bytearray())
                            for value_142 in range(value_137, value_140):
                                value_143 = _roots.keep(value_134.cells[value_142].get())
                                if not (0 <= value_143 <= 65535) or int(value_143) != value_143:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_144 = _roots.keep(int(value_143))
                                value_141.append(value_144 & 255)
                                value_141.append(value_144 >> 8)
                            try:
                                value_145 = value_141.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_146 = _roots.keep(value_132.capacity)
                            try:
                                value_132.cells.append(_Cell(value_145))
                                value_147 = _roots.keep(len(value_132.cells))
                                value_132.capacity = value_146 if value_147 <= value_146 else max(value_147, max(1, value_146 * 2))
                                if value_132.capacity != value_146:
                                    value_132.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_148 = local_t2p_l5866_51993bf050_13.get()
                        value_149 = Type_t2p_rt_browser_media_query_ts_Tokens_494_1f4bc27b47(value_148, 0.0, True)
                        local_t2p_l5873_8304b07c79_149 = _roots.bind(_Cell(value_149))
                    finally:
                        _roots.heap.poll()
                    value_151 = _roots.keep(local_t2p_l5873_8304b07c79_149)
                    value_152 = _roots.keep(value_151)
                _roots.operands[0].append(value_152)
                return value_152
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a = False
def fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, local_t2p_l5874_6cbe9d484c_0) -> str:
    "Generated function: fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a"
    global _linked_fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a:
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a = True
    with state._heap.frame(state, (local_t2p_l5874_6cbe9d484c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5874_6cbe9d484c_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = local_t2p_l5874_6cbe9d484c_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = _roots.keep(len(value_8.cells))
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_4 < value_11
                if value_12:
                    value_14 = local_t2p_l5874_6cbe9d484c_0.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    _roots.operands[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l5874_6cbe9d484c_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = _roots.keep(value_20)
                    if math.isnan(value_21):
                        value_21 = 0
                    elif math.isinf(value_21):
                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                    else:
                        value_21 = int(value_21)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    if value_22 < 0 or value_22 >= len(value_17.cells):
                        raise PortableFault(1, None)
                    value_23 = value_17.cells[value_22].get()
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_24)
                    value_13 = value_25
                else:
                    value_13 = ""
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, local_t2p_l5875_5d744c53c6_0) -> str:
    "Generated function: fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2"
    with state._heap.frame(state, (local_t2p_l5875_5d744c53c6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5875_5d744c53c6_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_3)
                local_t2p_l5876_5554a05eec_4 = value_4
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l5875_5d744c53c6_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l5875_5d744c53c6_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_13 + 1.0
                if value_6 is not None:
                    raise value_6
                value_7._cell(1).value = value_14
            finally:
                _roots.heap.poll()
            try:
                value_15 = local_t2p_l5876_5554a05eec_4
                return value_15
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_media_query_ts_original_1_f9c34a2657(state, local_t2p_l5877_6b78de0577_0) -> str:
    "Generated function: fn_t2p_rt_browser_media_query_ts_original_1_f9c34a2657"
    with state._heap.frame(state, (local_t2p_l5877_6b78de0577_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5877_6b78de0577_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = local_t2p_l5877_6b78de0577_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = _roots.keep(len(value_8.cells))
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_4 < value_11
                if value_12:
                    value_14 = local_t2p_l5877_6b78de0577_0.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    _roots.operands[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l5877_6b78de0577_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = _roots.keep(value_20)
                    if math.isnan(value_21):
                        value_21 = 0
                    elif math.isinf(value_21):
                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                    else:
                        value_21 = int(value_21)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    if value_22 < 0 or value_22 >= len(value_17.cells):
                        raise PortableFault(1, None)
                    value_23 = value_17.cells[value_22].get()
                    value_13 = value_23
                else:
                    value_13 = ""
                local_t2p_l5878_1b3ed7a252_23 = value_13
            try:
                value_25 = None
                try:
                    value_27 = local_t2p_l5877_6b78de0577_0.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = local_t2p_l5877_6b78de0577_0.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                value_33 = value_32 + 1.0
                if value_25 is not None:
                    raise value_25
                value_26._cell(1).value = value_33
            finally:
                _roots.heap.poll()
            try:
                value_34 = local_t2p_l5878_1b3ed7a252_23
                return value_34
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_query_ts_feature_16_515c9f1de5 = False
def fn_t2p_rt_browser_media_query_ts_feature_16_515c9f1de5(state, local_t2p_l5879_25e3102f43_0):
    "Generated function: fn_t2p_rt_browser_media_query_ts_feature_16_515c9f1de5"
    global _linked_fn_t2p_rt_browser_media_query_ts_feature_16_515c9f1de5, unit_73e301235121, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_media_query_ts_feature_16_515c9f1de5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_media_query_ts_feature_16_515c9f1de5 = True
    with state._heap.frame(state, (local_t2p_l5879_25e3102f43_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5879_25e3102f43_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_3)
                value_5 = value_4 != "("
                if value_5:
                    try:
                        value_6 = None
                        try:
                            value_8 = local_t2p_l5879_25e3102f43_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_7 = value_9
                        except PortableFault as value_10:
                            value_6 = value_10
                            value_7 = None
                        if value_6 is not None:
                            raise value_6
                        value_7._cell(2).value = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_11 = _Cell("not all")
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(False)
                        _roots.operands[-1].append(value_13)
                        value_14 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_11, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l5879_25e3102f43_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_16)
                value_18 = value_17 == ")"
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l5879_25e3102f43_0.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_20)
                    with _roots.heap.statement_context:
                        value_22 = _Cell("()")
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(False)
                        _roots.operands[-1].append(value_24)
                        value_25 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_22, value_23, value_24)
                        _roots.operands[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l5879_25e3102f43_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_27)
                local_t2p_l5880_342b73d6e0_28 = value_28
            with _roots.heap.statement_context:
                value_30 = local_t2p_l5880_342b73d6e0_28
                value_31 = value_30 == ""
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l5880_342b73d6e0_28
                    value_34 = value_33 == ")"
                    value_32 = value_34
                value_35 = value_32
                if not value_32:
                    value_36 = local_t2p_l5880_342b73d6e0_28
                    value_37 = value_36 == "("
                    value_35 = value_37
                value_38 = value_35
                if not value_35:
                    value_39 = local_t2p_l5880_342b73d6e0_28
                    value_40 = value_39 == ","
                    value_38 = value_40
                value_41 = value_38
                if not value_38:
                    value_42 = local_t2p_l5880_342b73d6e0_28
                    value_43 = value_42 == ":"
                    value_41 = value_43
                if value_41:
                    try:
                        value_44 = None
                        try:
                            value_46 = local_t2p_l5879_25e3102f43_0.get()
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_45 = value_47
                        except PortableFault as value_48:
                            value_44 = value_48
                            value_45 = None
                        if value_44 is not None:
                            raise value_44
                        value_45._cell(2).value = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_49 = _Cell("not all")
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(False)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(False)
                        _roots.operands[-1].append(value_51)
                        value_52 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_49, value_50, value_51)
                        _roots.operands[-1].append(value_52)
                        _roots.operands[0].append(value_52)
                        return value_52
                else:
                    pass
            with _roots.heap.statement_context:
                value_53 = local_t2p_l5880_342b73d6e0_28
                value_54 = value_53 != "prefers-color-scheme"
                if value_54:
                    with _roots.heap.statement_context:
                        value_55 = _Cell("t2p: media feature needs original evaluation and serialization admission")
                        _roots.operands[-1].append(value_55)
                        value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_55)
                        _roots.operands[-1].append(value_56)
                    try:
                        value_57 = None
                        try:
                            value_59 = local_t2p_l5879_25e3102f43_0.get()
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            value_58 = value_60
                        except PortableFault as value_61:
                            value_57 = value_61
                            value_58 = None
                        if value_57 is not None:
                            raise value_57
                        value_58._cell(2).value = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_62 = _Cell("")
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(False)
                        _roots.operands[-1].append(value_64)
                        value_65 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_62, value_63, value_64)
                        _roots.operands[-1].append(value_65)
                        _roots.operands[0].append(value_65)
                        return value_65
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l5879_25e3102f43_0.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_67)
                value_69 = value_68 == ")"
                if value_69:
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l5879_25e3102f43_0.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_71)
                    with _roots.heap.statement_context:
                        value_73 = _Cell("(prefers-color-scheme)")
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(True)
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(True)
                        _roots.operands[-1].append(value_75)
                        value_76 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_73, value_74, value_75)
                        _roots.operands[-1].append(value_76)
                        _roots.operands[0].append(value_76)
                        return value_76
                else:
                    pass
            with _roots.heap.statement_context:
                value_77 = local_t2p_l5879_25e3102f43_0.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_78)
                value_80 = value_79 != ":"
                if value_80:
                    try:
                        value_81 = None
                        try:
                            value_83 = local_t2p_l5879_25e3102f43_0.get()
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            value_82 = value_84
                        except PortableFault as value_85:
                            value_81 = value_85
                            value_82 = None
                        if value_81 is not None:
                            raise value_81
                        value_82._cell(2).value = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_86 = _Cell("not all")
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell(False)
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell(False)
                        _roots.operands[-1].append(value_88)
                        value_89 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_86, value_87, value_88)
                        _roots.operands[-1].append(value_89)
                        _roots.operands[0].append(value_89)
                        return value_89
                else:
                    pass
            with _roots.heap.statement_context:
                value_90 = local_t2p_l5879_25e3102f43_0.get()
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = fn_t2p_rt_browser_media_query_ts_original_1_f9c34a2657(state, value_91)
                local_t2p_l5881_56a2804643_92 = value_92
            with _roots.heap.statement_context:
                value_94 = local_t2p_l5881_56a2804643_92
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_95)
                local_t2p_l5882_3a4bf48825_96 = value_96
            with _roots.heap.statement_context:
                value_98 = local_t2p_l5882_3a4bf48825_96
                value_99 = value_98 == "dark"
                value_100 = value_99
                if not value_99:
                    value_101 = local_t2p_l5882_3a4bf48825_96
                    value_102 = value_101 == "light"
                    value_100 = value_102
                if value_100:
                    value_104 = local_t2p_l5882_3a4bf48825_96
                    value_103 = value_104
                else:
                    value_105 = local_t2p_l5881_56a2804643_92
                    value_103 = value_105
                local_t2p_l5883_9028cb13bc_105 = value_103
            with _roots.heap.statement_context:
                value_107 = local_t2p_l5879_25e3102f43_0.get()
                _roots.operands[-1].append(value_107)
                value_108 = _Cell(value_107)
                _roots.operands[-1].append(value_108)
                value_109 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_108)
                value_110 = value_109 != ")"
                value_111 = value_110
                if not value_110:
                    value_112 = local_t2p_l5883_9028cb13bc_105
                    value_113 = value_112 == ""
                    value_111 = value_113
                value_114 = value_111
                if not value_111:
                    value_115 = local_t2p_l5883_9028cb13bc_105
                    value_116 = value_115 == "("
                    value_114 = value_116
                value_117 = value_114
                if not value_114:
                    value_118 = local_t2p_l5883_9028cb13bc_105
                    value_119 = value_118 == ","
                    value_117 = value_119
                value_120 = value_117
                if not value_117:
                    value_121 = local_t2p_l5883_9028cb13bc_105
                    value_122 = value_121 == ":"
                    value_120 = value_122
                if value_120:
                    try:
                        value_123 = None
                        try:
                            value_125 = local_t2p_l5879_25e3102f43_0.get()
                            if value_125 is None:
                                raise PortableFault(1, None)
                            value_126 = value_125.get()
                            value_124 = value_126
                        except PortableFault as value_127:
                            value_123 = value_127
                            value_124 = None
                        if value_123 is not None:
                            raise value_123
                        value_124._cell(2).value = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_128 = _Cell("not all")
                        _roots.operands[-1].append(value_128)
                        value_129 = _Cell(False)
                        _roots.operands[-1].append(value_129)
                        value_130 = _Cell(False)
                        _roots.operands[-1].append(value_130)
                        value_131 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_128, value_129, value_130)
                        _roots.operands[-1].append(value_131)
                        _roots.operands[0].append(value_131)
                        return value_131
                else:
                    pass
            with _roots.heap.statement_context:
                value_132 = local_t2p_l5883_9028cb13bc_105
                value_133 = "(prefers-color-scheme: " + value_132
                value_134 = value_133 + ")"
                value_135 = _Cell(value_134)
                _roots.operands[-1].append(value_135)
                value_136 = local_t2p_l5883_9028cb13bc_105
                value_137 = value_136 == "light"
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = local_t2p_l5883_9028cb13bc_105
                value_140 = value_139 == "dark"
                value_141 = _Cell(value_140)
                _roots.operands[-1].append(value_141)
                value_142 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_135, value_138, value_141)
                _roots.operands[-1].append(value_142)
                _roots.operands[0].append(value_142)
                return value_142
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_query_ts_query_2551_57814c5f78 = False
def fn_t2p_rt_browser_media_query_ts_query_2551_57814c5f78(state, local_t2p_l5884_8d5b4c8380_0):
    "Generated function: fn_t2p_rt_browser_media_query_ts_query_2551_57814c5f78"
    global _linked_fn_t2p_rt_browser_media_query_ts_query_2551_57814c5f78, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_media_query_ts_query_2551_57814c5f78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_media_query_ts_query_2551_57814c5f78 = True
    with state._heap.frame(state, (local_t2p_l5884_8d5b4c8380_0,)) as _roots:
        try:
            try:
                local_t2p_l5885_6b00ad584b_1 = ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5884_8d5b4c8380_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_4)
                value_6 = value_5 == "not"
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l5884_8d5b4c8380_0.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _roots.operands[-1].append(value_9)
                    value_10 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_9)
                    value_11 = value_10 == "only"
                    value_7 = value_11
                if value_7:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l5884_8d5b4c8380_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_13)
                        local_t2p_l5885_6b00ad584b_1 = value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = _Cell("")
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(True)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(True)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_15, value_16, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l5886_84654ab800_18 = _roots.bind(_Cell(value_18))
            try:
                local_t2p_l5887_03a9f76394_19 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l5888_af8015def9_20 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_22 = local_t2p_l5884_8d5b4c8380_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_23)
                value_25 = value_24 != "("
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l5884_8d5b4c8380_0.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_27)
                        local_t2p_l5889_32e5aa0c16_28 = value_28
                    try:
                        local_t2p_l5887_03a9f76394_19 = True
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_30 = local_t2p_l5889_32e5aa0c16_28
                        value_31 = value_30 == ""
                        value_32 = value_31
                        if not value_31:
                            value_33 = local_t2p_l5889_32e5aa0c16_28
                            value_34 = value_33 == ","
                            value_32 = value_34
                        value_35 = value_32
                        if not value_32:
                            value_36 = local_t2p_l5889_32e5aa0c16_28
                            value_37 = value_36 == ")"
                            value_35 = value_37
                        value_38 = value_35
                        if not value_35:
                            value_39 = local_t2p_l5889_32e5aa0c16_28
                            value_40 = value_39 == ":"
                            value_38 = value_40
                        value_41 = value_38
                        if not value_38:
                            value_42 = local_t2p_l5889_32e5aa0c16_28
                            value_43 = value_42 == "not"
                            value_41 = value_43
                        value_44 = value_41
                        if not value_41:
                            value_45 = local_t2p_l5889_32e5aa0c16_28
                            value_46 = value_45 == "only"
                            value_44 = value_46
                        value_47 = value_44
                        if not value_44:
                            value_48 = local_t2p_l5889_32e5aa0c16_28
                            value_49 = value_48 == "and"
                            value_47 = value_49
                        value_50 = value_47
                        if not value_47:
                            value_51 = local_t2p_l5889_32e5aa0c16_28
                            value_52 = value_51 == "or"
                            value_50 = value_52
                        if value_50:
                            try:
                                value_53 = None
                                try:
                                    value_55 = local_t2p_l5884_8d5b4c8380_0.get()
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    value_54 = value_56
                                except PortableFault as value_57:
                                    value_53 = value_57
                                    value_54 = None
                                if value_53 is not None:
                                    raise value_53
                                value_54._cell(2).value = False
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_58 = _Cell("not all")
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell(False)
                                _roots.operands[-1].append(value_59)
                                value_60 = _Cell(False)
                                _roots.operands[-1].append(value_60)
                                value_61 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_58, value_59, value_60)
                                _roots.operands[-1].append(value_61)
                                _roots.operands[0].append(value_61)
                                return value_61
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_62 = local_t2p_l5889_32e5aa0c16_28
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = local_t2p_l5889_32e5aa0c16_28
                        value_65 = value_64 == "all"
                        value_66 = value_65
                        if not value_65:
                            value_67 = local_t2p_l5889_32e5aa0c16_28
                            value_68 = value_67 == "screen"
                            value_66 = value_68
                        value_69 = _Cell(value_66)
                        _roots.operands[-1].append(value_69)
                        value_70 = local_t2p_l5889_32e5aa0c16_28
                        value_71 = value_70 == "all"
                        value_72 = value_71
                        if not value_71:
                            value_73 = local_t2p_l5889_32e5aa0c16_28
                            value_74 = value_73 == "screen"
                            value_72 = value_74
                        value_75 = _Cell(value_72)
                        _roots.operands[-1].append(value_75)
                        value_76 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_63, value_69, value_75)
                        _roots.operands[-1].append(value_76)
                        local_t2p_l5886_84654ab800_18.value = value_76
                else:
                    with _roots.heap.statement_context:
                        value_77 = local_t2p_l5884_8d5b4c8380_0.get()
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = fn_t2p_rt_browser_media_query_ts_feature_16_515c9f1de5(state, value_78)
                        _roots.operands[-1].append(value_79)
                        local_t2p_l5886_84654ab800_18.value = value_79
                    try:
                        value_80 = local_t2p_l5886_84654ab800_18.get()
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                        value_83 = not (value_82)
                        value_84 = value_83
                        if value_83:
                            value_85 = local_t2p_l5886_84654ab800_18.get()
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
                            value_88 = not (value_87)
                            value_84 = value_88
                        local_t2p_l5888_af8015def9_20 = value_84
                    finally:
                        _roots.heap.poll()
            with _roots.heap.statement_context:
                value_89 = local_t2p_l5887_03a9f76394_19
                value_90 = _roots.keep(not (value_89))
                value_91 = value_90
                if value_90:
                    value_92 = local_t2p_l5885_6b00ad584b_1
                    value_93 = value_92 == "only"
                    value_91 = value_93
                if value_91:
                    try:
                        value_94 = None
                        try:
                            value_96 = local_t2p_l5884_8d5b4c8380_0.get()
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_95 = value_97
                        except PortableFault as value_98:
                            value_94 = value_98
                            value_95 = None
                        if value_94 is not None:
                            raise value_94
                        value_95._cell(2).value = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_99 = _Cell("not all")
                        _roots.operands[-1].append(value_99)
                        value_100 = _Cell(False)
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(False)
                        _roots.operands[-1].append(value_101)
                        value_102 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_99, value_100, value_101)
                        _roots.operands[-1].append(value_102)
                        _roots.operands[0].append(value_102)
                        return value_102
                else:
                    pass
            try:
                local_t2p_l5890_4488ead2d2_102 = ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    with _roots.heap.statement_context:
                        value_104 = local_t2p_l5884_8d5b4c8380_0.get()
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        value_106 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_105)
                        value_107 = value_106 == "and"
                        value_108 = value_107
                        if not value_107:
                            value_109 = local_t2p_l5884_8d5b4c8380_0.get()
                            _roots.operands[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _roots.operands[-1].append(value_110)
                            value_111 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_110)
                            value_112 = value_111 == "or"
                            value_108 = value_112
                        value_113 = value_108
                    if not value_113:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_114 = local_t2p_l5887_03a9f76394_19
                                value_115 = _roots.keep(not (value_114))
                                value_116 = value_115
                                if value_115:
                                    value_117 = local_t2p_l5885_6b00ad584b_1
                                    value_118 = value_117 == "not"
                                    value_116 = value_118
                                if value_116:
                                    with _roots.heap.statement_context:
                                        value_119 = _Cell("t2p: media negation grouping needs its original grammar")
                                        _roots.operands[-1].append(value_119)
                                        value_120 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_119)
                                        _roots.operands[-1].append(value_120)
                                    with _roots.heap.statement_context:
                                        value_121 = _Cell("")
                                        _roots.operands[-1].append(value_121)
                                        value_122 = _Cell(False)
                                        _roots.operands[-1].append(value_122)
                                        value_123 = _Cell(False)
                                        _roots.operands[-1].append(value_123)
                                        value_124 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_121, value_122, value_123)
                                        _roots.operands[-1].append(value_124)
                                        _roots.operands[0].append(value_124)
                                        return value_124
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_125 = local_t2p_l5884_8d5b4c8380_0.get()
                                _roots.operands[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _roots.operands[-1].append(value_126)
                                value_127 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_126)
                                local_t2p_l5891_ba80340dc6_127 = value_127
                            with _roots.heap.statement_context:
                                value_129 = local_t2p_l5887_03a9f76394_19
                                value_130 = value_129
                                if value_129:
                                    value_131 = local_t2p_l5891_ba80340dc6_127
                                    value_132 = value_131 != "and"
                                    value_130 = value_132
                                value_133 = value_130
                                if not value_130:
                                    value_134 = local_t2p_l5890_4488ead2d2_102
                                    value_135 = value_134 != ""
                                    value_136 = value_135
                                    if value_135:
                                        value_137 = local_t2p_l5891_ba80340dc6_127
                                        value_138 = local_t2p_l5890_4488ead2d2_102
                                        value_139 = value_137 != value_138
                                        value_136 = value_139
                                    value_133 = value_136
                                if value_133:
                                    try:
                                        value_140 = None
                                        try:
                                            value_142 = local_t2p_l5884_8d5b4c8380_0.get()
                                            if value_142 is None:
                                                raise PortableFault(1, None)
                                            value_143 = value_142.get()
                                            value_141 = value_143
                                        except PortableFault as value_144:
                                            value_140 = value_144
                                            value_141 = None
                                        if value_140 is not None:
                                            raise value_140
                                        value_141._cell(2).value = False
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_145 = _Cell("not all")
                                        _roots.operands[-1].append(value_145)
                                        value_146 = _Cell(False)
                                        _roots.operands[-1].append(value_146)
                                        value_147 = _Cell(False)
                                        _roots.operands[-1].append(value_147)
                                        value_148 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_145, value_146, value_147)
                                        _roots.operands[-1].append(value_148)
                                        _roots.operands[0].append(value_148)
                                        return value_148
                                else:
                                    pass
                            try:
                                value_149 = local_t2p_l5891_ba80340dc6_127
                                local_t2p_l5890_4488ead2d2_102 = value_149
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_150 = local_t2p_l5884_8d5b4c8380_0.get()
                                _roots.operands[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _roots.operands[-1].append(value_151)
                                value_152 = fn_t2p_rt_browser_media_query_ts_feature_16_515c9f1de5(state, value_151)
                                _roots.operands[-1].append(value_152)
                                local_t2p_l5892_3056281db6_152 = _roots.bind(_Cell(value_152))
                            with _roots.heap.statement_context:
                                value_154 = local_t2p_l5892_3056281db6_152.get()
                                _roots.operands[-1].append(value_154)
                                if value_154 is None:
                                    raise PortableFault(1, None)
                                value_155 = value_154.get()
                                _roots.operands[-1].append(value_155)
                                value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                                value_157 = _roots.keep(not (value_156))
                                value_158 = value_157
                                if value_157:
                                    value_159 = local_t2p_l5892_3056281db6_152.get()
                                    _roots.operands[-1].append(value_159)
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    _roots.operands[-1].append(value_160)
                                    value_161 = (value_160._fields[2].get() if value_160._addressed & (1 << 2) else value_160._fields[2])
                                    value_162 = _roots.keep(not (value_161))
                                    value_158 = value_162
                                if value_158:
                                    try:
                                        local_t2p_l5888_af8015def9_20 = True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_163 = local_t2p_l5886_84654ab800_18.get()
                                _roots.operands[-1].append(value_163)
                                if value_163 is None:
                                    raise PortableFault(1, None)
                                value_164 = value_163.get()
                                _roots.operands[-1].append(value_164)
                                value_165 = (value_164._fields[0].get() if value_164._addressed & (1 << 0) else value_164._fields[0])
                                value_166 = value_165 + " "
                                value_167 = local_t2p_l5891_ba80340dc6_127
                                value_168 = value_166 + value_167
                                value_169 = value_168 + " "
                                value_170 = local_t2p_l5892_3056281db6_152.get()
                                _roots.operands[-1].append(value_170)
                                if value_170 is None:
                                    raise PortableFault(1, None)
                                value_171 = value_170.get()
                                _roots.operands[-1].append(value_171)
                                value_172 = (value_171._fields[0].get() if value_171._addressed & (1 << 0) else value_171._fields[0])
                                value_173 = value_169 + value_172
                                value_174 = _Cell(value_173)
                                _roots.operands[-1].append(value_174)
                                value_175 = local_t2p_l5891_ba80340dc6_127
                                value_176 = value_175 == "and"
                                if value_176:
                                    value_178 = local_t2p_l5886_84654ab800_18.get()
                                    _roots.operands[-1].append(value_178)
                                    if value_178 is None:
                                        raise PortableFault(1, None)
                                    value_179 = value_178.get()
                                    _roots.operands[-1].append(value_179)
                                    value_180 = (value_179._fields[1].get() if value_179._addressed & (1 << 1) else value_179._fields[1])
                                    value_181 = value_180
                                    if value_180:
                                        value_182 = local_t2p_l5892_3056281db6_152.get()
                                        _roots.operands[-1].append(value_182)
                                        if value_182 is None:
                                            raise PortableFault(1, None)
                                        value_183 = value_182.get()
                                        _roots.operands[-1].append(value_183)
                                        value_184 = (value_183._fields[1].get() if value_183._addressed & (1 << 1) else value_183._fields[1])
                                        value_181 = value_184
                                    value_177 = value_181
                                else:
                                    value_185 = local_t2p_l5886_84654ab800_18.get()
                                    _roots.operands[-1].append(value_185)
                                    if value_185 is None:
                                        raise PortableFault(1, None)
                                    value_186 = value_185.get()
                                    _roots.operands[-1].append(value_186)
                                    value_187 = (value_186._fields[1].get() if value_186._addressed & (1 << 1) else value_186._fields[1])
                                    value_188 = value_187
                                    if not value_187:
                                        value_189 = local_t2p_l5892_3056281db6_152.get()
                                        _roots.operands[-1].append(value_189)
                                        if value_189 is None:
                                            raise PortableFault(1, None)
                                        value_190 = value_189.get()
                                        _roots.operands[-1].append(value_190)
                                        value_191 = (value_190._fields[1].get() if value_190._addressed & (1 << 1) else value_190._fields[1])
                                        value_188 = value_191
                                    value_177 = value_188
                                value_192 = _Cell(value_177)
                                _roots.operands[-1].append(value_192)
                                value_193 = local_t2p_l5891_ba80340dc6_127
                                value_194 = value_193 == "and"
                                if value_194:
                                    value_196 = local_t2p_l5886_84654ab800_18.get()
                                    _roots.operands[-1].append(value_196)
                                    if value_196 is None:
                                        raise PortableFault(1, None)
                                    value_197 = value_196.get()
                                    _roots.operands[-1].append(value_197)
                                    value_198 = (value_197._fields[2].get() if value_197._addressed & (1 << 2) else value_197._fields[2])
                                    value_199 = value_198
                                    if value_198:
                                        value_200 = local_t2p_l5892_3056281db6_152.get()
                                        _roots.operands[-1].append(value_200)
                                        if value_200 is None:
                                            raise PortableFault(1, None)
                                        value_201 = value_200.get()
                                        _roots.operands[-1].append(value_201)
                                        value_202 = (value_201._fields[2].get() if value_201._addressed & (1 << 2) else value_201._fields[2])
                                        value_199 = value_202
                                    value_195 = value_199
                                else:
                                    value_203 = local_t2p_l5886_84654ab800_18.get()
                                    _roots.operands[-1].append(value_203)
                                    if value_203 is None:
                                        raise PortableFault(1, None)
                                    value_204 = value_203.get()
                                    _roots.operands[-1].append(value_204)
                                    value_205 = (value_204._fields[2].get() if value_204._addressed & (1 << 2) else value_204._fields[2])
                                    value_206 = value_205
                                    if not value_205:
                                        value_207 = local_t2p_l5892_3056281db6_152.get()
                                        _roots.operands[-1].append(value_207)
                                        if value_207 is None:
                                            raise PortableFault(1, None)
                                        value_208 = value_207.get()
                                        _roots.operands[-1].append(value_208)
                                        value_209 = (value_208._fields[2].get() if value_208._addressed & (1 << 2) else value_208._fields[2])
                                        value_206 = value_209
                                    value_195 = value_206
                                value_210 = _Cell(value_195)
                                _roots.operands[-1].append(value_210)
                                value_211 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_174, value_192, value_210)
                                _roots.operands[-1].append(value_211)
                                local_t2p_l5886_84654ab800_18.value = value_211
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            with _roots.heap.statement_context:
                value_212 = local_t2p_l5885_6b00ad584b_1
                value_213 = value_212 == "not"
                value_214 = value_213
                if value_213:
                    value_215 = local_t2p_l5888_af8015def9_20
                    value_214 = value_215
                if value_214:
                    with _roots.heap.statement_context:
                        value_216 = _Cell("t2p: negation of an unknown media condition needs its original three-valued semantics")
                        _roots.operands[-1].append(value_216)
                        value_217 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_216)
                        _roots.operands[-1].append(value_217)
                else:
                    pass
            with _roots.heap.statement_context:
                value_218 = local_t2p_l5885_6b00ad584b_1
                value_219 = value_218 != ""
                if value_219:
                    with _roots.heap.statement_context:
                        value_220 = local_t2p_l5885_6b00ad584b_1
                        value_221 = value_220 + " "
                        value_222 = local_t2p_l5886_84654ab800_18.get()
                        _roots.operands[-1].append(value_222)
                        if value_222 is None:
                            raise PortableFault(1, None)
                        value_223 = value_222.get()
                        _roots.operands[-1].append(value_223)
                        value_224 = (value_223._fields[0].get() if value_223._addressed & (1 << 0) else value_223._fields[0])
                        value_225 = value_221 + value_224
                        value_226 = _Cell(value_225)
                        _roots.operands[-1].append(value_226)
                        value_227 = local_t2p_l5885_6b00ad584b_1
                        value_228 = value_227 == "not"
                        if value_228:
                            value_230 = local_t2p_l5886_84654ab800_18.get()
                            _roots.operands[-1].append(value_230)
                            if value_230 is None:
                                raise PortableFault(1, None)
                            value_231 = value_230.get()
                            _roots.operands[-1].append(value_231)
                            value_232 = (value_231._fields[1].get() if value_231._addressed & (1 << 1) else value_231._fields[1])
                            value_233 = _roots.keep(not (value_232))
                            value_229 = value_233
                        else:
                            value_234 = local_t2p_l5886_84654ab800_18.get()
                            _roots.operands[-1].append(value_234)
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234.get()
                            _roots.operands[-1].append(value_235)
                            value_236 = (value_235._fields[1].get() if value_235._addressed & (1 << 1) else value_235._fields[1])
                            value_229 = value_236
                        value_237 = _Cell(value_229)
                        _roots.operands[-1].append(value_237)
                        value_238 = local_t2p_l5885_6b00ad584b_1
                        value_239 = value_238 == "not"
                        if value_239:
                            value_241 = local_t2p_l5886_84654ab800_18.get()
                            _roots.operands[-1].append(value_241)
                            if value_241 is None:
                                raise PortableFault(1, None)
                            value_242 = value_241.get()
                            _roots.operands[-1].append(value_242)
                            value_243 = (value_242._fields[2].get() if value_242._addressed & (1 << 2) else value_242._fields[2])
                            value_244 = _roots.keep(not (value_243))
                            value_240 = value_244
                        else:
                            value_245 = local_t2p_l5886_84654ab800_18.get()
                            _roots.operands[-1].append(value_245)
                            if value_245 is None:
                                raise PortableFault(1, None)
                            value_246 = value_245.get()
                            _roots.operands[-1].append(value_246)
                            value_247 = (value_246._fields[2].get() if value_246._addressed & (1 << 2) else value_246._fields[2])
                            value_240 = value_247
                        value_248 = _Cell(value_240)
                        _roots.operands[-1].append(value_248)
                        value_249 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_226, value_237, value_248)
                        _roots.operands[-1].append(value_249)
                        local_t2p_l5886_84654ab800_18.value = value_249
                else:
                    pass
            try:
                value_250 = local_t2p_l5886_84654ab800_18.get()
                _roots.operands[0].append(value_250)
                return value_250
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_media_query_ts_jsBrowserP_a615d0b405(state, local_t2p_l5893_f80ed0bb0b_0):
    "Generated function: fn_t2p_rt_browser_media_query_ts_jsBrowserP_a615d0b405"
    with state._heap.frame(state, (local_t2p_l5893_f80ed0bb0b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5893_f80ed0bb0b_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_media_query_ts_tokens_663_c11647b170(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l5894_38fc37a2e6_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l5894_38fc37a2e6_4.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(len(value_9.cells))
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 == 0.0
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = _Cell("")
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(True)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(True)
                        _roots.operands[-1].append(value_16)
                        value_17 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_14, value_15, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            try:
                local_t2p_l5895_ff2b9860dd_17 = ""
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l5896_eb1c1e77bd_18 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l5897_3bfe9d5c78_19 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_21 = local_t2p_l5894_38fc37a2e6_4.get()
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                        value_24 = local_t2p_l5894_38fc37a2e6_4.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        value_28 = len(value_27.cells)
                        value_29 = int(value_28) & ((1 << 64) - 1)
                        value_30 = float(value_29)
                        value_31 = value_23 < value_30
                        value_32 = value_31
                    finally:
                        _roots.heap.poll()
                    if not value_32:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_33 = None
                                try:
                                    value_35 = local_t2p_l5894_38fc37a2e6_4.get()
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_34 = value_36
                                except PortableFault as value_37:
                                    value_33 = value_37
                                    value_34 = None
                                if value_33 is not None:
                                    raise value_33
                                value_34._cell(2).value = True
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_38 = local_t2p_l5894_38fc37a2e6_4.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_39)
                                value_41 = value_40 == ","
                                if value_41:
                                    value_43 = _Cell("not all")
                                    _roots.operands[-1].append(value_43)
                                    value_44 = _Cell(False)
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _Cell(False)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_43, value_44, value_45)
                                    _roots.operands[-1].append(value_46)
                                    value_42 = value_46
                                else:
                                    value_47 = local_t2p_l5894_38fc37a2e6_4.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = fn_t2p_rt_browser_media_query_ts_query_2551_57814c5f78(state, value_48)
                                    _roots.operands[-1].append(value_49)
                                    value_42 = value_49
                                local_t2p_l5898_2ccffa6fc6_49 = _roots.bind(_Cell(value_42))
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l5894_38fc37a2e6_4.get()
                                _roots.operands[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _roots.operands[-1].append(value_52)
                                value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                                value_54 = _roots.keep(not (value_53))
                                value_55 = value_54
                                if not value_54:
                                    value_56 = local_t2p_l5894_38fc37a2e6_4.get()
                                    _roots.operands[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_57)
                                    value_59 = value_58 != ""
                                    value_60 = value_59
                                    if value_59:
                                        value_61 = local_t2p_l5894_38fc37a2e6_4.get()
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _roots.operands[-1].append(value_62)
                                        value_63 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_62)
                                        value_64 = value_63 != ","
                                        value_60 = value_64
                                    value_55 = value_60
                                if value_55:
                                    with _roots.heap.statement_context:
                                        while True:
                                            with _roots.heap.statement_context:
                                                value_65 = local_t2p_l5894_38fc37a2e6_4.get()
                                                _roots.operands[-1].append(value_65)
                                                value_66 = _Cell(value_65)
                                                _roots.operands[-1].append(value_66)
                                                value_67 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_66)
                                                value_68 = value_67 != ""
                                                value_69 = value_68
                                                if value_68:
                                                    value_70 = local_t2p_l5894_38fc37a2e6_4.get()
                                                    _roots.operands[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _roots.operands[-1].append(value_71)
                                                    value_72 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_71)
                                                    value_73 = value_72 != ","
                                                    value_69 = value_73
                                                value_74 = value_69
                                            if not value_74:
                                                break
                                            try:
                                                def value_75():
                                                    nonlocal local_t2p_l5895_ff2b9860dd_17, local_t2p_l5896_eb1c1e77bd_18, local_t2p_l5897_3bfe9d5c78_19
                                                    with _roots.heap.statement_context:
                                                        value_76 = local_t2p_l5894_38fc37a2e6_4.get()
                                                        _roots.operands[-1].append(value_76)
                                                        value_77 = _Cell(value_76)
                                                        _roots.operands[-1].append(value_77)
                                                        value_78 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_77)
                                                value_75()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                pass
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                    with _roots.heap.statement_context:
                                        value_79 = _Cell("not all")
                                        _roots.operands[-1].append(value_79)
                                        value_80 = _Cell(False)
                                        _roots.operands[-1].append(value_80)
                                        value_81 = _Cell(False)
                                        _roots.operands[-1].append(value_81)
                                        value_82 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_79, value_80, value_81)
                                        _roots.operands[-1].append(value_82)
                                        local_t2p_l5898_2ccffa6fc6_49.value = value_82
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_83 = local_t2p_l5895_ff2b9860dd_17
                                value_84 = local_t2p_l5895_ff2b9860dd_17
                                value_85 = value_84 == ""
                                if value_85:
                                    value_86 = ""
                                else:
                                    value_86 = ", "
                                value_87 = local_t2p_l5898_2ccffa6fc6_49.get()
                                _roots.operands[-1].append(value_87)
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                _roots.operands[-1].append(value_88)
                                value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                                value_90 = value_86 + value_89
                                value_91 = value_83 + value_90
                                local_t2p_l5895_ff2b9860dd_17 = value_91
                            try:
                                value_92 = local_t2p_l5896_eb1c1e77bd_18
                                value_93 = value_92
                                if not value_92:
                                    value_94 = local_t2p_l5898_2ccffa6fc6_49.get()
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                                    value_93 = value_96
                                local_t2p_l5896_eb1c1e77bd_18 = value_93
                            finally:
                                _roots.heap.poll()
                            try:
                                value_97 = local_t2p_l5897_3bfe9d5c78_19
                                value_98 = value_97
                                if not value_97:
                                    value_99 = local_t2p_l5898_2ccffa6fc6_49.get()
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    value_101 = (value_100._fields[2].get() if value_100._addressed & (1 << 2) else value_100._fields[2])
                                    value_98 = value_101
                                local_t2p_l5897_3bfe9d5c78_19 = value_98
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_102 = local_t2p_l5894_38fc37a2e6_4.get()
                                _roots.operands[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _roots.operands[-1].append(value_103)
                                value_104 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_103)
                                value_105 = value_104 == ","
                                if value_105:
                                    with _roots.heap.statement_context:
                                        value_106 = local_t2p_l5894_38fc37a2e6_4.get()
                                        _roots.operands[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _roots.operands[-1].append(value_107)
                                        value_108 = fn_t2p_rt_browser_media_query_ts_take_1446__8818431fc2(state, value_107)
                                    with _roots.heap.statement_context:
                                        value_109 = local_t2p_l5894_38fc37a2e6_4.get()
                                        _roots.operands[-1].append(value_109)
                                        value_110 = _Cell(value_109)
                                        _roots.operands[-1].append(value_110)
                                        value_111 = fn_t2p_rt_browser_media_query_ts_peek_1347__06b9b7991a(state, value_110)
                                        value_112 = value_111 == ""
                                        if value_112:
                                            def value_113():
                                                nonlocal local_t2p_l5895_ff2b9860dd_17, local_t2p_l5896_eb1c1e77bd_18, local_t2p_l5897_3bfe9d5c78_19
                                                try:
                                                    value_114 = local_t2p_l5895_ff2b9860dd_17
                                                    value_115 = value_114 + ", not all"
                                                    local_t2p_l5895_ff2b9860dd_17 = value_115
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    raise _Break()
                                            value_113()
                                        else:
                                            pass
                                else:
                                    pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            with _roots.heap.statement_context:
                value_116 = local_t2p_l5895_ff2b9860dd_17
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = local_t2p_l5896_eb1c1e77bd_18
                value_119 = _Cell(value_118)
                _roots.operands[-1].append(value_119)
                value_120 = local_t2p_l5897_3bfe9d5c78_19
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = fn_t2p_rt_browser_media_query_ts_node_561___27195a20bf(state, value_117, value_119, value_121)
                _roots.operands[-1].append(value_122)
                _roots.operands[0].append(value_122)
                return value_122
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
