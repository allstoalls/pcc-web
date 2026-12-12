# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_window_ts_BrowserCurrentE_d0868fdd69(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663737363936653634366637373566373437335f7334323732366637373733363537323433373537323732363536653734343537363635366537343566333633333338"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

class Type_t2p_rt_browser_window_ts_JsBrowserWindow_5a3d36cb46(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663737363936653634366637373566373437335f733461373334323732366637373733363537323537363936653634366637373532363536363635373236353665363336353566333633393333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(1)

    @property
    def _slot_eventTarget_541de13582(self):
        return self._cell(2)

    @property
    def _slot_swapEvent_db698a9b9c(self):
        return self._cell(3)

    @property
    def _slot_timers_e17f74aa87(self):
        return self._cell(4)

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3c1dcee8f9 = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_3c1dcee8f9(state, local_t2p_l5721_a47ff63655_0, local_t2p_l5722_67c79b6fcf_1) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_3c1dcee8f9"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3c1dcee8f9, unit_73e301235121, unit_8bbb157562b1, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3c1dcee8f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3c1dcee8f9 = True
    with state._heap.frame(state, (local_t2p_l5721_a47ff63655_0, local_t2p_l5722_67c79b6fcf_1,)) as _roots:
        try:
            try:
                value_3 = local_t2p_l5721_a47ff63655_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                local_t2p_l5723_15b036640d_6 = _roots.bind(_Cell(value_6))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_8 = local_t2p_l5723_15b036640d_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l5722_67c79b6fcf_1.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                    value_14 = value_13 != 6
                    value_11 = value_14
                value_15 = value_11
                if not value_11:
                    value_16 = local_t2p_l5722_67c79b6fcf_1.get()
                    _roots.operands[-1].append(value_16)
                    if value_16.tag != 6:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_798546d244897c(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_21 = value_20.tag
                    value_22 = value_21 != 35
                    value_15 = value_22
                if value_15:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("t2p: browser document binding requires original branded objects")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_23)
                        _roots.operands[-1].append(value_24)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = _Cell("Window.global")
                _roots.operands[-1].append(value_25)
                value_26 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_25)
                _roots.operands[-1].append(value_26)
                local_t2p_l5724_40f57f0e77_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5725_44426f688c_27 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_29 = local_t2p_l5725_44426f688c_27
                            value_30 = local_t2p_l5723_15b036640d_6.get()
                            if value_30.tag != 6:
                                raise PortableFault(1, None)
                            value_31 = value_30._read(0)
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = len(value_34.cells)
                            value_36 = int(value_35) & ((1 << 64) - 1)
                            value_37 = float(value_36)
                            value_38 = value_29 < value_37
                            value_39 = value_38
                        finally:
                            _roots.heap.poll()
                        if not value_39:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_40 = local_t2p_l5723_15b036640d_6.get()
                                    if value_40.tag != 6:
                                        raise PortableFault(1, None)
                                    value_41 = value_40._read(0)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_43 = (value_42._fields[3].get() if value_42._addressed & (1 << 3) else value_42._fields[3])
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_45 = local_t2p_l5725_44426f688c_27
                                    value_46 = value_45
                                    if math.isnan(value_46):
                                        value_46 = 0
                                    elif math.isinf(value_46):
                                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                    else:
                                        value_46 = int(value_46)
                                    value_47 = int(value_46) & ((1 << 64) - 1)
                                    if value_47 < 0 or value_47 >= len(value_44.cells):
                                        raise PortableFault(1, None)
                                    value_48 = value_44.cells[value_47].get()
                                    local_t2p_l5726_ca97b8c932_48 = _roots.bind(_Cell(value_48))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_50 = local_t2p_l5726_ca97b8c932_48.get()
                                    _roots.operands[-1].append(value_50)
                                    if value_50 is None:
                                        raise PortableFault(1, None)
                                    value_51 = value_50.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _storage._read_tag_37f69ecb266d05(value_52, _roots.operands[-1])
                                    value_54 = value_53 == 4
                                    value_55 = value_54
                                    if value_54:
                                        value_56 = local_t2p_l5726_ca97b8c932_48.get()
                                        _roots.operands[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _roots.operands[-1].append(value_57)
                                        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                        _roots.operands[-1].append(value_58)
                                        if value_58.tag != 4:
                                            raise PortableFault(1, None)
                                        value_59 = value_58._read(0)
                                        value_60 = value_59 == "document"
                                        value_55 = value_60
                                    if value_55:
                                        def value_61():
                                            nonlocal local_t2p_l5725_44426f688c_27
                                            with _roots.heap.statement_context:
                                                value_62 = local_t2p_l5726_ca97b8c932_48.get()
                                                _roots.operands[-1].append(value_62)
                                                if value_62 is None:
                                                    raise PortableFault(1, None)
                                                value_63 = value_62.get()
                                                _roots.operands[-1].append(value_63)
                                                value_64 = (value_63._fields[8].get() if value_63._addressed & (1 << 8) else value_63._fields[8])
                                                value_65 = value_64 == ""
                                                value_66 = value_65
                                                if not value_65:
                                                    value_67 = local_t2p_l5726_ca97b8c932_48.get()
                                                    _roots.operands[-1].append(value_67)
                                                    if value_67 is None:
                                                        raise PortableFault(1, None)
                                                    value_68 = value_67.get()
                                                    _roots.operands[-1].append(value_68)
                                                    value_69 = (value_68._fields[4].get() if value_68._addressed & (1 << 4) else value_68._fields[4])
                                                    value_70 = _roots.keep(not (value_69))
                                                    value_66 = value_70
                                                if value_66:
                                                    with _roots.heap.statement_context:
                                                        value_71 = _Cell("t2p: browser document binding is already initialized")
                                                        _roots.operands[-1].append(value_71)
                                                        value_72 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_71)
                                                        _roots.operands[-1].append(value_72)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l5727_cc588257fc_72 = 0.0
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_74 = local_t2p_l5727_cc588257fc_72
                                                            value_75 = local_t2p_l5724_40f57f0e77_26.get()
                                                            if value_75 is None:
                                                                raise PortableFault(1, None)
                                                            value_76 = value_75.get()
                                                            value_77 = len(value_76.cells)
                                                            value_78 = int(value_77) & ((1 << 64) - 1)
                                                            value_79 = float(value_78)
                                                            value_80 = value_74 < value_79
                                                            value_81 = value_80
                                                        finally:
                                                            _roots.heap.poll()
                                                        if not value_81:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_82 = local_t2p_l5724_40f57f0e77_26.get()
                                                                _roots.operands[-1].append(value_82)
                                                                if value_82 is None:
                                                                    raise PortableFault(1, None)
                                                                value_83 = value_82.get()
                                                                _roots.operands[-1].append(value_83)
                                                                value_84 = local_t2p_l5727_cc588257fc_72
                                                                value_85 = _roots.keep(value_84)
                                                                if math.isnan(value_85):
                                                                    value_85 = 0
                                                                elif math.isinf(value_85):
                                                                    value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                                                else:
                                                                    value_85 = int(value_85)
                                                                value_86 = int(value_85) & ((1 << 64) - 1)
                                                                if value_86 < 0 or value_86 >= len(value_83.cells):
                                                                    raise PortableFault(1, None)
                                                                value_87 = value_83.cells[value_86].get()
                                                                _roots.operands[-1].append(value_87)
                                                                if value_87 is None:
                                                                    raise PortableFault(1, None)
                                                                value_88 = value_87.get()
                                                                _roots.operands[-1].append(value_88)
                                                                value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                                                                value_90 = value_89 == "document"
                                                                if value_90:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_91 = local_t2p_l5724_40f57f0e77_26.get()
                                                                            if value_91 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_92 = value_91.get()
                                                                            value_93 = local_t2p_l5727_cc588257fc_72
                                                                            value_94 = value_93
                                                                            if math.isnan(value_94):
                                                                                value_94 = 0
                                                                            elif math.isinf(value_94):
                                                                                value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                                                            else:
                                                                                value_94 = int(value_94)
                                                                            value_95 = int(value_94) & ((1 << 64) - 1)
                                                                            if value_95 < 0 or value_95 >= len(value_92.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_96 = value_92.cells[value_95].get()
                                                                            local_t2p_l5728_62d787f6c5_96 = _roots.bind(_Cell(value_96))
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        with _roots.heap.statement_context:
                                                                            value_98 = _roots.keep(None)
                                                                            try:
                                                                                value_100 = local_t2p_l5726_ca97b8c932_48.get()
                                                                                _roots.operands[-1].append(value_100)
                                                                                if value_100 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_101 = value_100.get()
                                                                                _roots.operands[-1].append(value_101)
                                                                                value_99 = value_101
                                                                            except PortableFault as value_102:
                                                                                value_98 = value_102
                                                                                value_99 = None
                                                                            value_103 = local_t2p_l5728_62d787f6c5_96.get()
                                                                            _roots.operands[-1].append(value_103)
                                                                            if value_103 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_104 = value_103.get()
                                                                            _roots.operands[-1].append(value_104)
                                                                            value_105 = (value_104._fields[8].get() if value_104._addressed & (1 << 8) else value_104._fields[8])
                                                                            value_106 = _Cell(value_105)
                                                                            _roots.operands[-1].append(value_106)
                                                                            value_107 = local_t2p_l5728_62d787f6c5_96.get()
                                                                            _roots.operands[-1].append(value_107)
                                                                            if value_107 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_108 = value_107.get()
                                                                            _roots.operands[-1].append(value_108)
                                                                            value_109 = (value_108._fields[9].get() if value_108._addressed & (1 << 9) else value_108._fields[9])
                                                                            value_110 = _Cell(value_109)
                                                                            _roots.operands[-1].append(value_110)
                                                                            value_111 = local_t2p_l5728_62d787f6c5_96.get()
                                                                            _roots.operands[-1].append(value_111)
                                                                            if value_111 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_112 = value_111.get()
                                                                            _roots.operands[-1].append(value_112)
                                                                            value_113 = (value_112._fields[10].get() if value_112._addressed & (1 << 10) else value_112._fields[10])
                                                                            value_114 = _Cell(value_113)
                                                                            _roots.operands[-1].append(value_114)
                                                                            value_115 = _Cell(False)
                                                                            _roots.operands[-1].append(value_115)
                                                                            value_116 = _Cell(True)
                                                                            _roots.operands[-1].append(value_116)
                                                                            value_117 = local_t2p_l5722_67c79b6fcf_1.get()
                                                                            _roots.operands[-1].append(value_117)
                                                                            value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                                                            _roots.operands[-1].append(value_118)
                                                                            value_119 = _Cell(value_118)
                                                                            _roots.operands[-1].append(value_119)
                                                                            value_120 = local_t2p_l5723_15b036640d_6.get()
                                                                            _roots.operands[-1].append(value_120)
                                                                            value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                                                            _roots.operands[-1].append(value_121)
                                                                            value_122 = _Cell(value_121)
                                                                            _roots.operands[-1].append(value_122)
                                                                            def value_123(capture0, capture1):
                                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                                    return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_af868415b1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                def clone():
                                                                                    value_124 = capture0.get()
                                                                                    value_125 = _storage._copy_37f69ecb266d05(value_124, True)
                                                                                    value_126 = _Cell(value_125)
                                                                                    value_127 = capture1.get()
                                                                                    value_128 = _storage._copy_37f69ecb266d05(value_127, True)
                                                                                    value_129 = _Cell(value_128)
                                                                                    return value_123(value_126, value_129)
                                                                                return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_af868415b1, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_af868415b1), (state, capture0, capture1,))
                                                                            value_130 = _roots.keep(value_123(value_119, value_122))
                                                                            value_131 = _Cell(value_130)
                                                                            _roots.operands[-1].append(value_131)
                                                                            value_132 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_106, value_110, value_114, value_115, value_116, value_131)
                                                                            _roots.operands[-1].append(value_132)
                                                                            if value_98 is not None:
                                                                                raise value_98
                                                                            value_99._cell(2).value = _storage._store_37f69ecb266d05(value_99._cell(2).value, value_132)
                                                                        try:
                                                                            value_133 = None
                                                                            try:
                                                                                value_135 = local_t2p_l5726_ca97b8c932_48.get()
                                                                                if value_135 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_136 = value_135.get()
                                                                                value_134 = value_136
                                                                            except PortableFault as value_137:
                                                                                value_133 = value_137
                                                                                value_134 = None
                                                                            if value_133 is not None:
                                                                                raise value_133
                                                                            value_134._cell(8).value = ""
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                else:
                                                                    pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_138 = local_t2p_l5727_cc588257fc_72
                                                                value_139 = value_138 + 1.0
                                                                local_t2p_l5727_cc588257fc_72 = value_139
                                                            finally:
                                                                _roots.heap.poll()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_61()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_140 = local_t2p_l5725_44426f688c_27
                                value_141 = value_140 + 1.0
                                local_t2p_l5725_44426f688c_27 = value_141
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_142 = _Cell("t2p: original Window document descriptor is missing")
                _roots.operands[-1].append(value_142)
                value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_142)
                _roots.operands[-1].append(value_143)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_unbound_2231____c1a3d71254 = False
def fn_t2p_rt_browser_window_ts_unbound_2231____c1a3d71254(state, local_t2p_l5729_dc0f5e1ce0_0) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_unbound_2231____c1a3d71254"
    global _linked_fn_t2p_rt_browser_window_ts_unbound_2231____c1a3d71254, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_window_ts_unbound_2231____c1a3d71254:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_window_ts_unbound_2231____c1a3d71254 = True
    with state._heap.frame(state, (local_t2p_l5729_dc0f5e1ce0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("t2p: browser Window storage is still being constructed")
                _roots.operands[-1].append(value_2)
                value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
                _roots.operands[-1].append(value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_propertyKey_233_f7d8c6d26f = False
def fn_t2p_rt_browser_window_ts_propertyKey_233_f7d8c6d26f(state, local_t2p_l5730_171a148829_0):
    "Generated function: fn_t2p_rt_browser_window_ts_propertyKey_233_f7d8c6d26f"
    global _linked_fn_t2p_rt_browser_window_ts_propertyKey_233_f7d8c6d26f, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_window_ts_propertyKey_233_f7d8c6d26f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_window_ts_propertyKey_233_f7d8c6d26f = True
    with state._heap.frame(state, (local_t2p_l5730_171a148829_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5730_171a148829_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                if value_4:
                    value_6 = local_t2p_l5730_171a148829_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                    value_9 = _Cell(value_8)
                    _roots.operands[-1].append(value_9)
                    value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_9)
                    _roots.operands[-1].append(value_10)
                    value_5 = value_10
                else:
                    value_11 = local_t2p_l5730_171a148829_0.get()
                    _roots.operands[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_14)
                    _roots.operands[-1].append(value_15)
                    value_5 = value_15
                _roots.operands[0].append(value_5)
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_blank_2459____dd8e09babe = False
def fn_t2p_rt_browser_window_ts_blank_2459____dd8e09babe(state, local_t2p_l5731_1e5275a3ff_0, local_t2p_l5732_ecdcf36550_1):
    "Generated function: fn_t2p_rt_browser_window_ts_blank_2459____dd8e09babe"
    global _linked_fn_t2p_rt_browser_window_ts_blank_2459____dd8e09babe, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_window_ts_blank_2459____dd8e09babe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_window_ts_blank_2459____dd8e09babe = True
    with state._heap.frame(state, (local_t2p_l5731_1e5275a3ff_0, local_t2p_l5732_ecdcf36550_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l5731_1e5275a3ff_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = fn_t2p_rt_browser_window_ts_propertyKey_233_f7d8c6d26f(state, value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l5731_1e5275a3ff_0.get()
                        _roots.operands[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l5731_1e5275a3ff_0.get()
                        _roots.operands[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                        value_15 = local_t2p_l5731_1e5275a3ff_0.get()
                        _roots.operands[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                        value_18 = local_t2p_l5731_1e5275a3ff_0.get()
                        _roots.operands[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                        value_21 = local_t2p_l5731_1e5275a3ff_0.get()
                        _roots.operands[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                        value_24 = local_t2p_l5731_1e5275a3ff_0.get()
                        _roots.operands[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
                        if value_26:
                            value_27 = ""
                        else:
                            value_28 = local_t2p_l5732_ecdcf36550_1.get()
                            value_29 = value_28 + "."
                            value_30 = local_t2p_l5731_1e5275a3ff_0.get()
                            _roots.operands[-1].append(value_30)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                            value_33 = value_29 + value_32
                            value_27 = value_33
                        value_34 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_5, value_9, value_10, value_11, value_14, value_17, value_20, value_23, value_27))
                        local_t2p_l5733_9beea4ab5b_34 = _roots.bind(_Cell(value_34))
                    value_36 = _roots.keep(local_t2p_l5733_9beea4ab5b_34)
                    value_37 = _roots.keep(value_36)
                _roots.operands[0].append(value_37)
                return value_37
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_originalPropert_9929d74545 = False
def fn_t2p_rt_browser_window_ts_originalPropert_9929d74545(state, local_t2p_l5734_93e510f37d_0, local_t2p_l5735_7ddc4ccea6_1) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_originalPropert_9929d74545"
    global _linked_fn_t2p_rt_browser_window_ts_originalPropert_9929d74545, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_originalPropert_9929d74545:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_originalPropert_9929d74545 = True
    with state._heap.frame(state, (local_t2p_l5734_93e510f37d_0, local_t2p_l5735_7ddc4ccea6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5735_7ddc4ccea6_1.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l5736_b6c8b1404e_5 = _roots.bind(_Cell(value_5))
            try:
                value_7 = local_t2p_l5734_93e510f37d_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                local_t2p_l5737_0a57306929_9 = _roots.bind(_Cell(value_9))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l5738_f0dcab4d95_11 = _roots.bind(_Cell(value_11))
                    finally:
                        _roots.heap.poll()
                    value_13 = _roots.keep(local_t2p_l5738_f0dcab4d95_11)
                    value_14 = _roots.keep(value_13)
                local_t2p_l5739_51adb641c6_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5740_f5dbb64aad_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l5740_f5dbb64aad_15
                            value_18 = local_t2p_l5736_b6c8b1404e_5.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = local_t2p_l5736_b6c8b1404e_5.get()
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l5740_f5dbb64aad_15
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    local_t2p_l5741_0337e70838_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_32 = local_t2p_l5741_0337e70838_30.get()
                                    _roots.operands[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _roots.operands[-1].append(value_33)
                                    value_34 = local_t2p_l5735_7ddc4ccea6_1.get()
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = fn_t2p_rt_browser_window_ts_blank_2459____dd8e09babe(state, value_33, value_35)
                                    _roots.operands[-1].append(value_36)
                                    local_t2p_l5742_3f504e3ccd_36 = _roots.bind(_Cell(value_36))
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l5743_a9cd2ae16d_37 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_39 = local_t2p_l5743_a9cd2ae16d_37
                                                value_40 = local_t2p_l5737_0a57306929_9.get()
                                                if value_40 is None:
                                                    raise PortableFault(1, None)
                                                value_41 = value_40.get()
                                                value_42 = len(value_41.cells)
                                                value_43 = int(value_42) & ((1 << 64) - 1)
                                                value_44 = float(value_43)
                                                value_45 = value_39 < value_44
                                                value_46 = value_45
                                            finally:
                                                _roots.heap.poll()
                                            if not value_46:
                                                break
                                            try:
                                                def value_47():
                                                    nonlocal local_t2p_l5740_f5dbb64aad_15, local_t2p_l5743_a9cd2ae16d_37
                                                    with _roots.heap.statement_context:
                                                        value_48 = local_t2p_l5737_0a57306929_9.get()
                                                        _roots.operands[-1].append(value_48)
                                                        if value_48 is None:
                                                            raise PortableFault(1, None)
                                                        value_49 = value_48.get()
                                                        _roots.operands[-1].append(value_49)
                                                        value_50 = local_t2p_l5743_a9cd2ae16d_37
                                                        value_51 = _roots.keep(value_50)
                                                        if math.isnan(value_51):
                                                            value_51 = 0
                                                        elif math.isinf(value_51):
                                                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                                        else:
                                                            value_51 = int(value_51)
                                                        value_52 = int(value_51) & ((1 << 64) - 1)
                                                        if value_52 < 0 or value_52 >= len(value_49.cells):
                                                            raise PortableFault(1, None)
                                                        value_53 = value_49.cells[value_52].get()
                                                        _roots.operands[-1].append(value_53)
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        _roots.operands[-1].append(value_54)
                                                        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                                        _roots.operands[-1].append(value_55)
                                                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                                                        _roots.operands[-1].append(value_56)
                                                        value_57 = _Cell(value_56)
                                                        _roots.operands[-1].append(value_57)
                                                        value_58 = local_t2p_l5742_3f504e3ccd_36.get()
                                                        _roots.operands[-1].append(value_58)
                                                        if value_58 is None:
                                                            raise PortableFault(1, None)
                                                        value_59 = value_58.get()
                                                        _roots.operands[-1].append(value_59)
                                                        value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                                                        _roots.operands[-1].append(value_60)
                                                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                                        _roots.operands[-1].append(value_61)
                                                        value_62 = _Cell(value_61)
                                                        _roots.operands[-1].append(value_62)
                                                        value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_57, value_62)
                                                        if value_63:
                                                            try:
                                                                value_64 = local_t2p_l5737_0a57306929_9.get()
                                                                if value_64 is None:
                                                                    raise PortableFault(1, None)
                                                                value_65 = value_64.get()
                                                                value_66 = local_t2p_l5743_a9cd2ae16d_37
                                                                value_67 = value_66
                                                                if math.isnan(value_67):
                                                                    value_67 = 0
                                                                elif math.isinf(value_67):
                                                                    value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                                                else:
                                                                    value_67 = int(value_67)
                                                                value_68 = int(value_67) & ((1 << 64) - 1)
                                                                if value_68 < 0 or value_68 >= len(value_65.cells):
                                                                    raise PortableFault(1, None)
                                                                value_69 = value_65.cells[value_68].get()
                                                                local_t2p_l5742_3f504e3ccd_36.value = value_69
                                                            finally:
                                                                _roots.heap.poll()
                                                            with _roots.heap.statement_context:
                                                                value_70 = local_t2p_l5742_3f504e3ccd_36.get()
                                                                _roots.operands[-1].append(value_70)
                                                                if value_70 is None:
                                                                    raise PortableFault(1, None)
                                                                value_71 = value_70.get()
                                                                _roots.operands[-1].append(value_71)
                                                                value_72 = (value_71._fields[4].get() if value_71._addressed & (1 << 4) else value_71._fields[4])
                                                                value_73 = local_t2p_l5741_0337e70838_30.get()
                                                                _roots.operands[-1].append(value_73)
                                                                if value_73 is None:
                                                                    raise PortableFault(1, None)
                                                                value_74 = value_73.get()
                                                                _roots.operands[-1].append(value_74)
                                                                value_75 = (value_74._fields[5].get() if value_74._addressed & (1 << 5) else value_74._fields[5])
                                                                value_76 = value_72 != value_75
                                                                if value_76:
                                                                    with _roots.heap.statement_context:
                                                                        value_77 = _Cell("t2p: browser Window descriptor kind changed")
                                                                        _roots.operands[-1].append(value_77)
                                                                        value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_77)
                                                                        _roots.operands[-1].append(value_78)
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return(None)
                                                                else:
                                                                    pass
                                                            try:
                                                                value_79 = None
                                                                try:
                                                                    value_81 = local_t2p_l5742_3f504e3ccd_36.get()
                                                                    if value_81 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_82 = value_81.get()
                                                                    value_80 = value_82
                                                                except PortableFault as value_83:
                                                                    value_79 = value_83
                                                                    value_80 = None
                                                                value_84 = local_t2p_l5741_0337e70838_30.get()
                                                                if value_84 is None:
                                                                    raise PortableFault(1, None)
                                                                value_85 = value_84.get()
                                                                value_86 = (value_85._fields[2].get() if value_85._addressed & (1 << 2) else value_85._fields[2])
                                                                if value_79 is not None:
                                                                    raise value_79
                                                                value_80._cell(5).value = value_86
                                                            finally:
                                                                _roots.heap.poll()
                                                            try:
                                                                value_87 = None
                                                                try:
                                                                    value_89 = local_t2p_l5742_3f504e3ccd_36.get()
                                                                    if value_89 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_90 = value_89.get()
                                                                    value_88 = value_90
                                                                except PortableFault as value_91:
                                                                    value_87 = value_91
                                                                    value_88 = None
                                                                value_92 = local_t2p_l5741_0337e70838_30.get()
                                                                if value_92 is None:
                                                                    raise PortableFault(1, None)
                                                                value_93 = value_92.get()
                                                                value_94 = (value_93._fields[3].get() if value_93._addressed & (1 << 3) else value_93._fields[3])
                                                                if value_87 is not None:
                                                                    raise value_87
                                                                value_88._cell(6).value = value_94
                                                            finally:
                                                                _roots.heap.poll()
                                                            try:
                                                                value_95 = None
                                                                try:
                                                                    value_97 = local_t2p_l5742_3f504e3ccd_36.get()
                                                                    if value_97 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_98 = value_97.get()
                                                                    value_96 = value_98
                                                                except PortableFault as value_99:
                                                                    value_95 = value_99
                                                                    value_96 = None
                                                                value_100 = local_t2p_l5741_0337e70838_30.get()
                                                                if value_100 is None:
                                                                    raise PortableFault(1, None)
                                                                value_101 = value_100.get()
                                                                value_102 = (value_101._fields[4].get() if value_101._addressed & (1 << 4) else value_101._fields[4])
                                                                if value_95 is not None:
                                                                    raise value_95
                                                                value_96._cell(7).value = value_102
                                                            finally:
                                                                _roots.heap.poll()
                                                        else:
                                                            pass
                                                value_47()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_103():
                                                    nonlocal local_t2p_l5740_f5dbb64aad_15, local_t2p_l5743_a9cd2ae16d_37
                                                    try:
                                                        value_104 = local_t2p_l5743_a9cd2ae16d_37
                                                        value_105 = value_104 + 1.0
                                                        local_t2p_l5743_a9cd2ae16d_37 = value_105
                                                    finally:
                                                        _roots.heap.poll()
                                                value_103()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_106 = local_t2p_l5739_51adb641c6_14.get()
                                    _roots.operands[-1].append(value_106)
                                    if value_106 is None:
                                        raise PortableFault(1, None)
                                    value_107 = value_106.get()
                                    _roots.operands[-1].append(value_107)
                                    value_108 = local_t2p_l5742_3f504e3ccd_36.get()
                                    _roots.operands[-1].append(value_108)
                                    value_109 = _roots.keep(value_107.capacity)
                                    try:
                                        value_107.cells.append(_Cell(value_108))
                                        value_110 = _roots.keep(len(value_107.cells))
                                        value_107.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                                        if value_107.capacity != value_109:
                                            value_107.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_111 = local_t2p_l5740_f5dbb64aad_15
                                value_112 = value_111 + 1.0
                                local_t2p_l5740_f5dbb64aad_15 = value_112
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_113 = local_t2p_l5734_93e510f37d_0.get()
                _roots.operands[-1].append(value_113)
                value_114 = _Cell(value_113)
                _roots.operands[-1].append(value_114)
                value_115 = local_t2p_l5739_51adb641c6_14.get()
                _roots.operands[-1].append(value_115)
                value_116 = _Cell(value_115)
                _roots.operands[-1].append(value_116)
                value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_114, value_116)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_fa4cf24912 = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_fa4cf24912(state, local_t2p_l5744_ecfc73103d_0, local_t2p_l5745_4b2f2a94e5_1):
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_fa4cf24912"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_fa4cf24912, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5781308b4b8, unit_d79bc5f7d0bd, unit_e5097580a892, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_fa4cf24912:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_web.runtime.units.runtime_source import browser_timers_d7ba4cf44c as unit_c5781308b4b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_fa4cf24912 = True
    with state._heap.frame(state, (local_t2p_l5744_ecfc73103d_0, local_t2p_l5745_4b2f2a94e5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_3)
                        value_4 = _roots.keep(Type_t2p_rt_browser_window_ts_BrowserCurrentE_d0868fdd69(value_3))
                        local_t2p_l5746_6706de4d75_4 = _roots.bind(_Cell(value_4))
                    value_6 = _roots.keep(local_t2p_l5746_6706de4d75_4)
                    value_7 = _roots.keep(value_6)
                local_t2p_l5747_1f31c7af2b_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l5747_1f31c7af2b_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_3_b00ad736a6(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_3_b00ad736a6, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_3_b00ad736a6), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                local_t2p_l5748_df63b3a8d4_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_19, value_21)
                _roots.operands[-1].append(value_22)
                local_t2p_l5749_4780941a9f_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = local_t2p_l5749_4780941a9f_22.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(34, [])
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_27, value_29)
                _roots.operands[-1].append(value_30)
                local_t2p_l5750_110173c404_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l5750_110173c404_30.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_35, value_37)
                _roots.operands[-1].append(value_38)
                local_t2p_l5751_6b94027237_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                value_40 = local_t2p_l5751_6b94027237_38.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                def value_44():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_window_ts_unbound_2231____c1a3d71254(state, _Cell(argument0))
                    def clone():
                        return value_44()
                    return _Function(fn_t2p_rt_browser_window_ts_unbound_2231____c1a3d71254, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_unbound_2231____c1a3d71254), (state, ))
                value_45 = _roots.keep(value_44())
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5._empty_0
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(33, [value_46, value_48])
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_43, value_50)
                _roots.operands[-1].append(value_51)
                local_t2p_l5752_1ada5e527c_51 = _roots.bind(_Cell(value_51))
            try:
                value_53 = None
                try:
                    value_55 = local_t2p_l5752_1ada5e527c_51.get()
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                if value_53 is not None:
                    raise value_53
                value_54._cell(9).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_58 = local_t2p_l5752_1ada5e527c_51.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_59)
                _roots.operands[-1].append(value_60)
                local_t2p_l5753_a01cfa927a_60 = _roots.bind(_Cell(value_60))
            with _roots.heap.statement_context:
                value_62 = local_t2p_l5753_a01cfa927a_60.get()
                _roots.operands[-1].append(value_62)
                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l5744_ecfc73103d_0.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = unit_c5781308b4b8.fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760(state, value_64, value_66)
                _roots.operands[-1].append(value_67)
                local_t2p_l5754_56a8886f13_67 = _roots.bind(_Cell(value_67))
            with _roots.heap.statement_context:
                value_69 = _Cell("EventTarget")
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(0.0)
                _roots.operands[-1].append(value_70)
                def value_71():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_930ec6199e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_71()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_930ec6199e, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_930ec6199e), (state, ))
                value_72 = _roots.keep(value_71())
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                def value_74():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b5d3f5685f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_74()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b5d3f5685f, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b5d3f5685f), (state, ))
                value_75 = _roots.keep(value_74())
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell("function EventTarget() { [native code] }")
                _roots.operands[-1].append(value_77)
                value_78 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_69, value_70, value_73, value_76, value_77)
                _roots.operands[-1].append(value_78)
                local_t2p_l5755_4b8cb55860_78 = _roots.bind(_Cell(value_78))
            with _roots.heap.statement_context:
                value_80 = _Cell("Window")
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(0.0)
                _roots.operands[-1].append(value_81)
                def value_82():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_9bcb4aacac(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_82()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_9bcb4aacac, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_9bcb4aacac), (state, ))
                value_83 = _roots.keep(value_82())
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                def value_85():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_c77432132d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_85()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_c77432132d, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_c77432132d), (state, ))
                value_86 = _roots.keep(value_85())
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell("function Window() { [native code] }")
                _roots.operands[-1].append(value_88)
                value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_80, value_81, value_84, value_87, value_88)
                _roots.operands[-1].append(value_89)
                local_t2p_l5756_2089249adb_89 = _roots.bind(_Cell(value_89))
            with _roots.heap.statement_context:
                value_91 = local_t2p_l5756_2089249adb_89.get()
                _roots.operands[-1].append(value_91)
                value_92 = _storage._read_tag_37f69ecb266d05(value_91, _roots.operands[-1])
                value_93 = value_92 != 6
                value_94 = value_93
                if not value_93:
                    value_95 = local_t2p_l5755_4b8cb55860_78.get()
                    _roots.operands[-1].append(value_95)
                    value_96 = _storage._read_tag_37f69ecb266d05(value_95, _roots.operands[-1])
                    value_97 = value_96 != 6
                    value_94 = value_97
                if value_94:
                    with _roots.heap.statement_context:
                        value_98 = _Cell("t2p: browser constructor metadata needs its callable storage")
                        _roots.operands[-1].append(value_98)
                        value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_98)
                        _roots.operands[-1].append(value_99)
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_100 = local_t2p_l5753_a01cfa927a_60.get()
                                value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                value_102 = local_t2p_l5756_2089249adb_89.get()
                                value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                                value_104 = local_t2p_l5755_4b8cb55860_78.get()
                                value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                                value_106 = local_t2p_l5754_56a8886f13_67.get()
                                value_107 = local_t2p_l5748_df63b3a8d4_14.get()
                                value_108 = Type_t2p_rt_browser_window_ts_JsBrowserWindow_5a3d36cb46(value_101, value_103, value_105, value_107, value_106)
                                local_t2p_l5757_283305575d_108 = _roots.bind(_Cell(value_108))
                            finally:
                                _roots.heap.poll()
                            value_110 = _roots.keep(local_t2p_l5757_283305575d_108)
                            value_111 = _roots.keep(value_110)
                        _roots.operands[0].append(value_111)
                        return value_111
                else:
                    pass
            try:
                value_112 = None
                try:
                    value_114 = local_t2p_l5756_2089249adb_89.get()
                    if value_114.tag != 6:
                        raise PortableFault(1, None)
                    value_115 = value_114._read(0)
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115.get()
                    value_113 = value_116
                except PortableFault as value_117:
                    value_112 = value_117
                    value_113 = None
                value_118 = local_t2p_l5755_4b8cb55860_78.get()
                value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                if value_112 is not None:
                    raise value_112
                value_113._cell(0).value = _storage._store_37f69ecb266d05(value_113._cell(0).value, value_119)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_120 = local_t2p_l5756_2089249adb_89.get()
                _roots.operands[-1].append(value_120)
                if value_120.tag != 6:
                    raise PortableFault(1, None)
                value_121 = value_120._read(0)
                _roots.operands[-1].append(value_121)
                value_122 = _Cell(value_121)
                _roots.operands[-1].append(value_122)
                value_123 = _Cell("prototype")
                _roots.operands[-1].append(value_123)
                value_124 = local_t2p_l5751_6b94027237_38.get()
                _roots.operands[-1].append(value_124)
                value_125 = _Cell(value_124)
                _roots.operands[-1].append(value_125)
                value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_125)
                _roots.operands[-1].append(value_126)
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = _Cell(False)
                _roots.operands[-1].append(value_128)
                value_129 = _Cell(False)
                _roots.operands[-1].append(value_129)
                value_130 = _Cell(False)
                _roots.operands[-1].append(value_130)
                value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_122, value_123, value_127, value_128, value_129, value_130)
            with _roots.heap.statement_context:
                value_132 = local_t2p_l5755_4b8cb55860_78.get()
                _roots.operands[-1].append(value_132)
                if value_132.tag != 6:
                    raise PortableFault(1, None)
                value_133 = value_132._read(0)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = _Cell("prototype")
                _roots.operands[-1].append(value_135)
                value_136 = local_t2p_l5749_4780941a9f_22.get()
                _roots.operands[-1].append(value_136)
                value_137 = _Cell(value_136)
                _roots.operands[-1].append(value_137)
                value_138 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_137)
                _roots.operands[-1].append(value_138)
                value_139 = _Cell(value_138)
                _roots.operands[-1].append(value_139)
                value_140 = _Cell(False)
                _roots.operands[-1].append(value_140)
                value_141 = _Cell(False)
                _roots.operands[-1].append(value_141)
                value_142 = _Cell(False)
                _roots.operands[-1].append(value_142)
                value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_134, value_135, value_139, value_140, value_141, value_142)
            with _roots.heap.statement_context:
                value_144 = local_t2p_l5751_6b94027237_38.get()
                _roots.operands[-1].append(value_144)
                value_145 = _Cell(value_144)
                _roots.operands[-1].append(value_145)
                value_146 = _Cell("constructor")
                _roots.operands[-1].append(value_146)
                value_147 = local_t2p_l5756_2089249adb_89.get()
                _roots.operands[-1].append(value_147)
                value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                _roots.operands[-1].append(value_148)
                value_149 = _Cell(value_148)
                _roots.operands[-1].append(value_149)
                value_150 = _Cell(False)
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(True)
                _roots.operands[-1].append(value_151)
                value_152 = _Cell(True)
                _roots.operands[-1].append(value_152)
                value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_145, value_146, value_149, value_150, value_151, value_152)
            with _roots.heap.statement_context:
                value_154 = local_t2p_l5749_4780941a9f_22.get()
                _roots.operands[-1].append(value_154)
                value_155 = _Cell(value_154)
                _roots.operands[-1].append(value_155)
                value_156 = _Cell("constructor")
                _roots.operands[-1].append(value_156)
                value_157 = local_t2p_l5755_4b8cb55860_78.get()
                _roots.operands[-1].append(value_157)
                value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                _roots.operands[-1].append(value_158)
                value_159 = _Cell(value_158)
                _roots.operands[-1].append(value_159)
                value_160 = _Cell(False)
                _roots.operands[-1].append(value_160)
                value_161 = _Cell(True)
                _roots.operands[-1].append(value_161)
                value_162 = _Cell(True)
                _roots.operands[-1].append(value_162)
                value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_155, value_156, value_159, value_160, value_161, value_162)
            with _roots.heap.statement_context:
                value_164 = local_t2p_l5749_4780941a9f_22.get()
                _roots.operands[-1].append(value_164)
                value_165 = _Cell(value_164)
                _roots.operands[-1].append(value_165)
                value_166 = _Cell("EventTarget.prototype")
                _roots.operands[-1].append(value_166)
                value_167 = fn_t2p_rt_browser_window_ts_originalPropert_9929d74545(state, value_165, value_166)
            with _roots.heap.statement_context:
                value_168 = local_t2p_l5750_110173c404_30.get()
                _roots.operands[-1].append(value_168)
                value_169 = _Cell(value_168)
                _roots.operands[-1].append(value_169)
                value_170 = _Cell("WindowProperties")
                _roots.operands[-1].append(value_170)
                value_171 = fn_t2p_rt_browser_window_ts_originalPropert_9929d74545(state, value_169, value_170)
            with _roots.heap.statement_context:
                value_172 = local_t2p_l5751_6b94027237_38.get()
                _roots.operands[-1].append(value_172)
                value_173 = _Cell(value_172)
                _roots.operands[-1].append(value_173)
                value_174 = _Cell("Window.prototype")
                _roots.operands[-1].append(value_174)
                value_175 = fn_t2p_rt_browser_window_ts_originalPropert_9929d74545(state, value_173, value_174)
            with _roots.heap.statement_context:
                value_176 = local_t2p_l5756_2089249adb_89.get()
                _roots.operands[-1].append(value_176)
                if value_176.tag != 6:
                    raise PortableFault(1, None)
                value_177 = value_176._read(0)
                _roots.operands[-1].append(value_177)
                value_178 = _Cell(value_177)
                _roots.operands[-1].append(value_178)
                value_179 = _Cell("Window.constructor")
                _roots.operands[-1].append(value_179)
                value_180 = fn_t2p_rt_browser_window_ts_originalPropert_9929d74545(state, value_178, value_179)
            with _roots.heap.statement_context:
                value_181 = local_t2p_l5755_4b8cb55860_78.get()
                _roots.operands[-1].append(value_181)
                if value_181.tag != 6:
                    raise PortableFault(1, None)
                value_182 = value_181._read(0)
                _roots.operands[-1].append(value_182)
                value_183 = _Cell(value_182)
                _roots.operands[-1].append(value_183)
                value_184 = _Cell("EventTarget.constructor")
                _roots.operands[-1].append(value_184)
                value_185 = fn_t2p_rt_browser_window_ts_originalPropert_9929d74545(state, value_183, value_184)
            with _roots.heap.statement_context:
                value_186 = local_t2p_l5744_ecfc73103d_0.get()
                _roots.operands[-1].append(value_186)
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = local_t2p_l5745_4b2f2a94e5_1.get()
                _roots.operands[-1].append(value_188)
                value_189 = _Cell(value_188)
                _roots.operands[-1].append(value_189)
                value_190 = local_t2p_l5753_a01cfa927a_60.get()
                _roots.operands[-1].append(value_190)
                value_191 = _storage._copy_37f69ecb266d05(value_190, False)
                _roots.operands[-1].append(value_191)
                value_192 = _Cell(value_191)
                _roots.operands[-1].append(value_192)
                value_193 = local_t2p_l5754_56a8886f13_67.get()
                _roots.operands[-1].append(value_193)
                value_194 = _Cell(value_193)
                _roots.operands[-1].append(value_194)
                value_195 = local_t2p_l5755_4b8cb55860_78.get()
                _roots.operands[-1].append(value_195)
                value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                _roots.operands[-1].append(value_196)
                value_197 = _Cell(value_196)
                _roots.operands[-1].append(value_197)
                value_198 = local_t2p_l5756_2089249adb_89.get()
                _roots.operands[-1].append(value_198)
                value_199 = _storage._copy_37f69ecb266d05(value_198, False)
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(value_199)
                _roots.operands[-1].append(value_200)
                def value_201(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_5_12f1c48871(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_202 = capture0.get()
                        value_203 = value_202.clone() if value_202 is not None else None
                        value_204 = _Cell(value_203)
                        value_205 = capture1.get()
                        value_206 = value_205.clone() if value_205 is not None else None
                        value_207 = _Cell(value_206)
                        value_208 = capture2.get()
                        value_209 = _storage._copy_37f69ecb266d05(value_208, True)
                        value_210 = _Cell(value_209)
                        value_211 = capture3.get()
                        value_212 = _Cell(value_211)
                        value_213 = capture4.get()
                        value_214 = _storage._copy_37f69ecb266d05(value_213, True)
                        value_215 = _Cell(value_214)
                        value_216 = capture5.get()
                        value_217 = _storage._copy_37f69ecb266d05(value_216, True)
                        value_218 = _Cell(value_217)
                        return value_201(value_204, value_207, value_210, value_212, value_215, value_218)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_12f1c48871, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_12f1c48871), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_219 = _roots.keep(value_201(value_187, value_189, value_192, value_194, value_197, value_200))
                local_t2p_l5758_85d6f60ce0_219 = _roots.bind(_Cell(value_219))
            with _roots.heap.statement_context:
                value_221 = local_t2p_l5752_1ada5e527c_51.get()
                _roots.operands[-1].append(value_221)
                value_222 = _Cell(value_221)
                _roots.operands[-1].append(value_222)
                value_223 = local_t2p_l5758_85d6f60ce0_219.get()
                _roots.operands[-1].append(value_223)
                value_224 = _Cell(value_223)
                _roots.operands[-1].append(value_224)
                def value_225(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_7_44e66bb943(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_226 = capture0.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture1.get()
                        value_229 = value_228.clone() if value_228 is not None else None
                        value_230 = _Cell(value_229)
                        return value_225(value_227, value_230)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_44e66bb943, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_44e66bb943), (state, capture0, capture1,))
                value_231 = _roots.keep(value_225(value_222, value_224))
                local_t2p_l5759_c58c56e003_231 = _roots.bind(_Cell(value_231))
            try:
                value_233 = None
                try:
                    value_235 = local_t2p_l5752_1ada5e527c_51.get()
                    if value_235 is None:
                        raise PortableFault(1, None)
                    value_236 = value_235.get()
                    value_234 = value_236
                except PortableFault as value_237:
                    value_233 = value_237
                    value_234 = None
                value_238 = local_t2p_l5759_c58c56e003_231.get()
                value_239 = _Cell(value_238)
                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5._empty_0
                value_241 = _Cell(value_240)
                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(33, [value_239, value_241])
                if value_233 is not None:
                    raise value_233
                value_234._cell(5).value = _storage._store_798546d244897c(value_234._cell(5).value, value_242)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                def value_243():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_7_9d7146d337(state, _Cell(argument0))
                    def clone():
                        return value_243()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_9d7146d337, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_9d7146d337), (state, ))
                value_244 = _roots.keep(value_243())
                local_t2p_l5760_d12f671403_244 = _roots.bind(_Cell(value_244))
            with _roots.heap.statement_context:
                value_246 = local_t2p_l5753_a01cfa927a_60.get()
                _roots.operands[-1].append(value_246)
                value_247 = _storage._copy_37f69ecb266d05(value_246, False)
                _roots.operands[-1].append(value_247)
                value_248 = _Cell(value_247)
                _roots.operands[-1].append(value_248)
                def value_249(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_7_3630e5d2f6(state, capture0, _Cell(argument1))
                    def clone():
                        value_250 = capture0.get()
                        value_251 = _storage._copy_37f69ecb266d05(value_250, True)
                        value_252 = _Cell(value_251)
                        return value_249(value_252)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_3630e5d2f6, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_3630e5d2f6), (state, capture0,))
                value_253 = _roots.keep(value_249(value_248))
                local_t2p_l5761_d92220fc2a_253 = _roots.bind(_Cell(value_253))
            with _roots.heap.statement_context:
                value_255 = _Cell("Window.global")
                _roots.operands[-1].append(value_255)
                value_256 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_255)
                _roots.operands[-1].append(value_256)
                local_t2p_l5762_d479b51dc4_256 = _roots.bind(_Cell(value_256))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5763_69e50b1bc0_257 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_259 = local_t2p_l5763_69e50b1bc0_257
                            value_260 = local_t2p_l5762_d479b51dc4_256.get()
                            if value_260 is None:
                                raise PortableFault(1, None)
                            value_261 = value_260.get()
                            value_262 = len(value_261.cells)
                            value_263 = int(value_262) & ((1 << 64) - 1)
                            value_264 = float(value_263)
                            value_265 = value_259 < value_264
                            value_266 = value_265
                        finally:
                            _roots.heap.poll()
                        if not value_266:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_267 = local_t2p_l5762_d479b51dc4_256.get()
                                    if value_267 is None:
                                        raise PortableFault(1, None)
                                    value_268 = value_267.get()
                                    value_269 = local_t2p_l5763_69e50b1bc0_257
                                    value_270 = value_269
                                    if math.isnan(value_270):
                                        value_270 = 0
                                    elif math.isinf(value_270):
                                        value_270 = ((1 << 64) - 1) if value_270 > 0 else 0
                                    else:
                                        value_270 = int(value_270)
                                    value_271 = int(value_270) & ((1 << 64) - 1)
                                    if value_271 < 0 or value_271 >= len(value_268.cells):
                                        raise PortableFault(1, None)
                                    value_272 = value_268.cells[value_271].get()
                                    local_t2p_l5764_316d0e78a5_272 = _roots.bind(_Cell(value_272))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_274 = local_t2p_l5764_316d0e78a5_272.get()
                                    _roots.operands[-1].append(value_274)
                                    value_275 = _Cell(value_274)
                                    _roots.operands[-1].append(value_275)
                                    value_276 = _Cell("Window.global")
                                    _roots.operands[-1].append(value_276)
                                    value_277 = fn_t2p_rt_browser_window_ts_blank_2459____dd8e09babe(state, value_275, value_276)
                                    _roots.operands[-1].append(value_277)
                                    local_t2p_l5765_b295074edf_277 = _roots.bind(_Cell(value_277))
                                with _roots.heap.statement_context:
                                    value_279 = local_t2p_l5764_316d0e78a5_272.get()
                                    _roots.operands[-1].append(value_279)
                                    if value_279 is None:
                                        raise PortableFault(1, None)
                                    value_280 = value_279.get()
                                    _roots.operands[-1].append(value_280)
                                    value_281 = (value_280._fields[0].get() if value_280._addressed & (1 << 0) else value_280._fields[0])
                                    value_282 = value_281 == "globalThis"
                                    if value_282:
                                        def value_283():
                                            nonlocal local_t2p_l5763_69e50b1bc0_257
                                            try:
                                                value_284 = None
                                                try:
                                                    value_286 = local_t2p_l5765_b295074edf_277.get()
                                                    if value_286 is None:
                                                        raise PortableFault(1, None)
                                                    value_287 = value_286.get()
                                                    value_285 = value_287
                                                except PortableFault as value_288:
                                                    value_284 = value_288
                                                    value_285 = None
                                                value_289 = local_t2p_l5753_a01cfa927a_60.get()
                                                value_290 = _storage._copy_37f69ecb266d05(value_289, False)
                                                if value_284 is not None:
                                                    raise value_284
                                                value_285._cell(1).value = _storage._store_37f69ecb266d05(value_285._cell(1).value, value_290)
                                            finally:
                                                _roots.heap.poll()
                                            try:
                                                value_291 = None
                                                try:
                                                    value_293 = local_t2p_l5765_b295074edf_277.get()
                                                    if value_293 is None:
                                                        raise PortableFault(1, None)
                                                    value_294 = value_293.get()
                                                    value_292 = value_294
                                                except PortableFault as value_295:
                                                    value_291 = value_295
                                                    value_292 = None
                                                if value_291 is not None:
                                                    raise value_291
                                                value_292._cell(8).value = ""
                                            finally:
                                                _roots.heap.poll()
                                        value_283()
                                    else:
                                        def value_296():
                                            nonlocal local_t2p_l5763_69e50b1bc0_257
                                            with _roots.heap.statement_context:
                                                value_297 = local_t2p_l5764_316d0e78a5_272.get()
                                                _roots.operands[-1].append(value_297)
                                                if value_297 is None:
                                                    raise PortableFault(1, None)
                                                value_298 = value_297.get()
                                                _roots.operands[-1].append(value_298)
                                                value_299 = (value_298._fields[5].get() if value_298._addressed & (1 << 5) else value_298._fields[5])
                                                value_300 = value_299
                                                if value_299:
                                                    value_301 = local_t2p_l5760_d12f671403_244.get()
                                                    _roots.operands[-1].append(value_301)
                                                    value_302 = local_t2p_l5764_316d0e78a5_272.get()
                                                    _roots.operands[-1].append(value_302)
                                                    if value_302 is None:
                                                        raise PortableFault(1, None)
                                                    value_303 = value_302.get()
                                                    _roots.operands[-1].append(value_303)
                                                    value_304 = (value_303._fields[0].get() if value_303._addressed & (1 << 0) else value_303._fields[0])
                                                    if value_301 is None:
                                                        raise PortableFault(1, None)
                                                    value_305 = value_301.invoke(value_304)
                                                    value_306 = value_305
                                                    if not value_305:
                                                        value_307 = local_t2p_l5764_316d0e78a5_272.get()
                                                        _roots.operands[-1].append(value_307)
                                                        if value_307 is None:
                                                            raise PortableFault(1, None)
                                                        value_308 = value_307.get()
                                                        _roots.operands[-1].append(value_308)
                                                        value_309 = (value_308._fields[0].get() if value_308._addressed & (1 << 0) else value_308._fields[0])
                                                        value_310 = value_309 == "event"
                                                        value_306 = value_310
                                                    value_300 = value_306
                                                if value_300:
                                                    with _roots.heap.statement_context:
                                                        value_311 = _roots.keep(None)
                                                        try:
                                                            value_313 = local_t2p_l5765_b295074edf_277.get()
                                                            _roots.operands[-1].append(value_313)
                                                            if value_313 is None:
                                                                raise PortableFault(1, None)
                                                            value_314 = value_313.get()
                                                            _roots.operands[-1].append(value_314)
                                                            value_312 = value_314
                                                        except PortableFault as value_315:
                                                            value_311 = value_315
                                                            value_312 = None
                                                        value_316 = local_t2p_l5764_316d0e78a5_272.get()
                                                        _roots.operands[-1].append(value_316)
                                                        if value_316 is None:
                                                            raise PortableFault(1, None)
                                                        value_317 = value_316.get()
                                                        _roots.operands[-1].append(value_317)
                                                        value_318 = (value_317._fields[8].get() if value_317._addressed & (1 << 8) else value_317._fields[8])
                                                        value_319 = _Cell(value_318)
                                                        _roots.operands[-1].append(value_319)
                                                        value_320 = local_t2p_l5764_316d0e78a5_272.get()
                                                        _roots.operands[-1].append(value_320)
                                                        if value_320 is None:
                                                            raise PortableFault(1, None)
                                                        value_321 = value_320.get()
                                                        _roots.operands[-1].append(value_321)
                                                        value_322 = (value_321._fields[9].get() if value_321._addressed & (1 << 9) else value_321._fields[9])
                                                        value_323 = _Cell(value_322)
                                                        _roots.operands[-1].append(value_323)
                                                        value_324 = local_t2p_l5764_316d0e78a5_272.get()
                                                        _roots.operands[-1].append(value_324)
                                                        if value_324 is None:
                                                            raise PortableFault(1, None)
                                                        value_325 = value_324.get()
                                                        _roots.operands[-1].append(value_325)
                                                        value_326 = (value_325._fields[10].get() if value_325._addressed & (1 << 10) else value_325._fields[10])
                                                        value_327 = _Cell(value_326)
                                                        _roots.operands[-1].append(value_327)
                                                        value_328 = _Cell(False)
                                                        _roots.operands[-1].append(value_328)
                                                        value_329 = _Cell(True)
                                                        _roots.operands[-1].append(value_329)
                                                        value_330 = local_t2p_l5747_1f31c7af2b_7.get()
                                                        _roots.operands[-1].append(value_330)
                                                        value_331 = _Cell(value_330)
                                                        _roots.operands[-1].append(value_331)
                                                        value_332 = local_t2p_l5753_a01cfa927a_60.get()
                                                        _roots.operands[-1].append(value_332)
                                                        value_333 = _storage._copy_37f69ecb266d05(value_332, False)
                                                        _roots.operands[-1].append(value_333)
                                                        value_334 = _Cell(value_333)
                                                        _roots.operands[-1].append(value_334)
                                                        value_335 = local_t2p_l5761_d92220fc2a_253.get()
                                                        _roots.operands[-1].append(value_335)
                                                        value_336 = _Cell(value_335)
                                                        _roots.operands[-1].append(value_336)
                                                        value_337 = local_t2p_l5764_316d0e78a5_272.get()
                                                        _roots.operands[-1].append(value_337)
                                                        value_338 = _Cell(value_337)
                                                        _roots.operands[-1].append(value_338)
                                                        def value_339(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5, argument6, argument7):
                                                                return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_0443ff23a1(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                                            def clone():
                                                                value_340 = capture0.get()
                                                                value_341 = _Cell(value_340)
                                                                value_342 = capture1.get()
                                                                value_343 = _storage._copy_37f69ecb266d05(value_342, True)
                                                                value_344 = _Cell(value_343)
                                                                value_345 = capture2.get()
                                                                value_346 = value_345.clone() if value_345 is not None else None
                                                                value_347 = _Cell(value_346)
                                                                value_348 = capture3.get()
                                                                value_349 = _Cell(value_348)
                                                                return value_339(value_341, value_344, value_347, value_349)
                                                            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_0443ff23a1, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_0443ff23a1), (state, capture0, capture1, capture2, capture3,))
                                                        value_350 = _roots.keep(value_339(value_331, value_334, value_336, value_338))
                                                        value_351 = _Cell(value_350)
                                                        _roots.operands[-1].append(value_351)
                                                        value_352 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_319, value_323, value_327, value_328, value_329, value_351)
                                                        _roots.operands[-1].append(value_352)
                                                        if value_311 is not None:
                                                            raise value_311
                                                        value_312._cell(2).value = _storage._store_37f69ecb266d05(value_312._cell(2).value, value_352)
                                                    with _roots.heap.statement_context:
                                                        value_353 = local_t2p_l5764_316d0e78a5_272.get()
                                                        _roots.operands[-1].append(value_353)
                                                        if value_353 is None:
                                                            raise PortableFault(1, None)
                                                        value_354 = value_353.get()
                                                        _roots.operands[-1].append(value_354)
                                                        value_355 = (value_354._fields[13].get() if value_354._addressed & (1 << 13) else value_354._fields[13])
                                                        value_356 = value_355 != ""
                                                        if value_356:
                                                            with _roots.heap.statement_context:
                                                                value_357 = _roots.keep(None)
                                                                try:
                                                                    value_359 = local_t2p_l5765_b295074edf_277.get()
                                                                    _roots.operands[-1].append(value_359)
                                                                    if value_359 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_360 = value_359.get()
                                                                    _roots.operands[-1].append(value_360)
                                                                    value_358 = value_360
                                                                except PortableFault as value_361:
                                                                    value_357 = value_361
                                                                    value_358 = None
                                                                value_362 = local_t2p_l5764_316d0e78a5_272.get()
                                                                _roots.operands[-1].append(value_362)
                                                                if value_362 is None:
                                                                    raise PortableFault(1, None)
                                                                value_363 = value_362.get()
                                                                _roots.operands[-1].append(value_363)
                                                                value_364 = (value_363._fields[11].get() if value_363._addressed & (1 << 11) else value_363._fields[11])
                                                                value_365 = _Cell(value_364)
                                                                _roots.operands[-1].append(value_365)
                                                                value_366 = local_t2p_l5764_316d0e78a5_272.get()
                                                                _roots.operands[-1].append(value_366)
                                                                if value_366 is None:
                                                                    raise PortableFault(1, None)
                                                                value_367 = value_366.get()
                                                                _roots.operands[-1].append(value_367)
                                                                value_368 = (value_367._fields[12].get() if value_367._addressed & (1 << 12) else value_367._fields[12])
                                                                value_369 = _Cell(value_368)
                                                                _roots.operands[-1].append(value_369)
                                                                value_370 = local_t2p_l5764_316d0e78a5_272.get()
                                                                _roots.operands[-1].append(value_370)
                                                                if value_370 is None:
                                                                    raise PortableFault(1, None)
                                                                value_371 = value_370.get()
                                                                _roots.operands[-1].append(value_371)
                                                                value_372 = (value_371._fields[13].get() if value_371._addressed & (1 << 13) else value_371._fields[13])
                                                                value_373 = _Cell(value_372)
                                                                _roots.operands[-1].append(value_373)
                                                                value_374 = _Cell(False)
                                                                _roots.operands[-1].append(value_374)
                                                                value_375 = _Cell(True)
                                                                _roots.operands[-1].append(value_375)
                                                                value_376 = local_t2p_l5752_1ada5e527c_51.get()
                                                                _roots.operands[-1].append(value_376)
                                                                value_377 = _Cell(value_376)
                                                                _roots.operands[-1].append(value_377)
                                                                value_378 = local_t2p_l5761_d92220fc2a_253.get()
                                                                _roots.operands[-1].append(value_378)
                                                                value_379 = _Cell(value_378)
                                                                _roots.operands[-1].append(value_379)
                                                                value_380 = local_t2p_l5764_316d0e78a5_272.get()
                                                                _roots.operands[-1].append(value_380)
                                                                value_381 = _Cell(value_380)
                                                                _roots.operands[-1].append(value_381)
                                                                def value_382(capture0, capture1, capture2):
                                                                    def invoke(argument3, argument4, argument5, argument6):
                                                                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_26d1fa510d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                    def clone():
                                                                        value_383 = capture0.get()
                                                                        value_384 = _Cell(value_383)
                                                                        value_385 = capture1.get()
                                                                        value_386 = value_385.clone() if value_385 is not None else None
                                                                        value_387 = _Cell(value_386)
                                                                        value_388 = capture2.get()
                                                                        value_389 = _Cell(value_388)
                                                                        return value_382(value_384, value_387, value_389)
                                                                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_26d1fa510d, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_26d1fa510d), (state, capture0, capture1, capture2,))
                                                                value_390 = _roots.keep(value_382(value_377, value_379, value_381))
                                                                value_391 = _Cell(value_390)
                                                                _roots.operands[-1].append(value_391)
                                                                value_392 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_365, value_369, value_373, value_374, value_375, value_391)
                                                                _roots.operands[-1].append(value_392)
                                                                if value_357 is not None:
                                                                    raise value_357
                                                                value_358._cell(3).value = _storage._store_37f69ecb266d05(value_358._cell(3).value, value_392)
                                                        else:
                                                            pass
                                                    try:
                                                        value_393 = None
                                                        try:
                                                            value_395 = local_t2p_l5765_b295074edf_277.get()
                                                            if value_395 is None:
                                                                raise PortableFault(1, None)
                                                            value_396 = value_395.get()
                                                            value_394 = value_396
                                                        except PortableFault as value_397:
                                                            value_393 = value_397
                                                            value_394 = None
                                                        if value_393 is not None:
                                                            raise value_393
                                                        value_394._cell(8).value = ""
                                                    finally:
                                                        _roots.heap.poll()
                                                else:
                                                    pass
                                        value_296()
                                with _roots.heap.statement_context:
                                    value_398 = local_t2p_l5752_1ada5e527c_51.get()
                                    _roots.operands[-1].append(value_398)
                                    if value_398 is None:
                                        raise PortableFault(1, None)
                                    value_399 = value_398.get()
                                    _roots.operands[-1].append(value_399)
                                    value_400 = (value_399._fields[3].get() if value_399._addressed & (1 << 3) else value_399._fields[3])
                                    _roots.operands[-1].append(value_400)
                                    if value_400 is None:
                                        raise PortableFault(1, None)
                                    value_401 = value_400.get()
                                    _roots.operands[-1].append(value_401)
                                    value_402 = local_t2p_l5765_b295074edf_277.get()
                                    _roots.operands[-1].append(value_402)
                                    value_403 = _roots.keep(value_401.capacity)
                                    try:
                                        value_401.cells.append(_Cell(value_402))
                                        value_404 = _roots.keep(len(value_401.cells))
                                        value_401.capacity = value_403 if value_404 <= value_403 else max(value_404, max(1, value_403 * 2))
                                        if value_401.capacity != value_403:
                                            value_401.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_405 = local_t2p_l5763_69e50b1bc0_257
                                value_406 = value_405 + 1.0
                                local_t2p_l5763_69e50b1bc0_257 = value_406
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_407 = local_t2p_l5753_a01cfa927a_60.get()
                        value_408 = _storage._copy_37f69ecb266d05(value_407, False)
                        value_409 = local_t2p_l5756_2089249adb_89.get()
                        value_410 = _storage._copy_37f69ecb266d05(value_409, False)
                        value_411 = local_t2p_l5755_4b8cb55860_78.get()
                        value_412 = _storage._copy_37f69ecb266d05(value_411, False)
                        value_413 = local_t2p_l5754_56a8886f13_67.get()
                        value_414 = local_t2p_l5748_df63b3a8d4_14.get()
                        value_415 = Type_t2p_rt_browser_window_ts_JsBrowserWindow_5a3d36cb46(value_408, value_410, value_412, value_414, value_413)
                        local_t2p_l5766_cc3715398d_415 = _roots.bind(_Cell(value_415))
                    finally:
                        _roots.heap.poll()
                    value_417 = _roots.keep(local_t2p_l5766_cc3715398d_415)
                    value_418 = _roots.keep(value_417)
                _roots.operands[0].append(value_418)
                return value_418
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_af868415b1 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_af868415b1(state, local_t2p_l5767_e4ad6c7f9b_0, local_t2p_l5768_0c1fd50408_1, local_t2p_l5769_66696daa0d_2, local_t2p_l5770_8634c7357c_3, local_t2p_l5771_1d1e51aea6_4, local_t2p_l5772_3e1735670c_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_af868415b1"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_af868415b1, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_af868415b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_af868415b1 = True
    with state._heap.frame(state, (local_t2p_l5767_e4ad6c7f9b_0, local_t2p_l5768_0c1fd50408_1, local_t2p_l5769_66696daa0d_2, local_t2p_l5770_8634c7357c_3, local_t2p_l5771_1d1e51aea6_4, local_t2p_l5772_3e1735670c_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l5771_1d1e51aea6_4.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l5771_1d1e51aea6_4.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l5771_1d1e51aea6_4.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l5768_0c1fd50408_1.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_17, value_20)
                    value_22 = _roots.keep(not (value_21))
                    value_14 = value_22
                if value_14:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_23)
                        _roots.operands[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                else:
                    pass
            try:
                value_25 = local_t2p_l5767_e4ad6c7f9b_0.get()
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_3_b00ad736a6(state, local_t2p_l5773_38ba8efb08_0, local_t2p_l5774_c90e7d247d_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_3_b00ad736a6"
    with state._heap.frame(state, (local_t2p_l5773_38ba8efb08_0, local_t2p_l5774_c90e7d247d_1,)) as _roots:
        try:
            try:
                value_3 = local_t2p_l5773_38ba8efb08_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                local_t2p_l5775_70fe203e30_6 = _roots.bind(_Cell(value_6))
            finally:
                _roots.heap.poll()
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l5773_38ba8efb08_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l5774_c90e7d247d_1.get()
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                if value_8 is not None:
                    raise value_8
                value_9._cell(0).value = _storage._store_37f69ecb266d05(value_9._cell(0).value, value_14)
            finally:
                _roots.heap.poll()
            try:
                value_15 = local_t2p_l5775_70fe203e30_6.get()
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[0].append(value_16)
                return value_16
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_930ec6199e = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_930ec6199e(state, local_t2p_l5776_744e2ca287_0, local_t2p_l5777_f9b4c0ab00_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_930ec6199e"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_930ec6199e, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_930ec6199e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_930ec6199e = True
    with state._heap.frame(state, (local_t2p_l5776_744e2ca287_0, local_t2p_l5777_f9b4c0ab00_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: browser EventTarget construction needs its original event protocol")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b5d3f5685f = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b5d3f5685f(state, local_t2p_l5778_c2f5dea991_0, local_t2p_l5779_a8eb3df5f1_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b5d3f5685f"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b5d3f5685f, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b5d3f5685f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b5d3f5685f = True
    with state._heap.frame(state, (local_t2p_l5778_c2f5dea991_0, local_t2p_l5779_a8eb3df5f1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: browser EventTarget construction needs its original event protocol")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_9bcb4aacac = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_9bcb4aacac(state, local_t2p_l5780_339b2fce7b_0, local_t2p_l5781_97d3b22cc4_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_9bcb4aacac"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_9bcb4aacac, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_9bcb4aacac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_9bcb4aacac = True
    with state._heap.frame(state, (local_t2p_l5780_339b2fce7b_0, local_t2p_l5781_97d3b22cc4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Illegal constructor")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_c77432132d = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_c77432132d(state, local_t2p_l5782_86cbfb1548_0, local_t2p_l5783_2a9f0d302c_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_c77432132d"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_c77432132d, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_c77432132d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_c77432132d = True
    with state._heap.frame(state, (local_t2p_l5782_86cbfb1548_0, local_t2p_l5783_2a9f0d302c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Failed to construct 'Window': Illegal constructor")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_d17a80f2e2 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_6_d17a80f2e2(state, local_t2p_l5784_520a529128_0, local_t2p_l5785_aaefc605e5_1, local_t2p_l5786_e24bf3fc0f_2, local_t2p_l5787_25b3bf8626_3, local_t2p_l5788_4718379eaf_4, local_t2p_l5789_a4be67c35b_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_6_d17a80f2e2"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_d17a80f2e2, unit_232313f05355, unit_8bbb157562b1, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_d17a80f2e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_d17a80f2e2 = True
    with state._heap.frame(state, (local_t2p_l5784_520a529128_0, local_t2p_l5785_aaefc605e5_1, local_t2p_l5786_e24bf3fc0f_2, local_t2p_l5787_25b3bf8626_3, local_t2p_l5788_4718379eaf_4, local_t2p_l5789_a4be67c35b_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l5788_4718379eaf_4.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l5788_4718379eaf_4.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l5788_4718379eaf_4.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l5785_aaefc605e5_1.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_17, value_20)
                    value_22 = _roots.keep(not (value_21))
                    value_14 = value_22
                if value_14:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_23)
                        _roots.operands[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l5789_a4be67c35b_5.get()
                _roots.operands[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _roots.operands[-1].append(value_26)
                value_27 = _roots.keep(len(value_26.cells))
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = value_29 == 0.0
                if value_30:
                    with _roots.heap.statement_context:
                        value_31 = _Cell("Failed to execute 'reportError' on 'Window': 1 argument required, but only 0 present.")
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_31)
                        _roots.operands[-1].append(value_32)
                        _roots.operands[0].append(value_32)
                        return value_32
                else:
                    pass
            with _roots.heap.statement_context:
                value_33 = local_t2p_l5784_520a529128_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l5789_a4be67c35b_5.get()
                _roots.operands[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _roots.operands[-1].append(value_35)
                value_36 = _roots.keep(0.0)
                if math.isnan(value_36):
                    value_36 = 0
                elif math.isinf(value_36):
                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                else:
                    value_36 = int(value_36)
                value_37 = int(value_36) & ((1 << 64) - 1)
                if value_37 < 0 or value_37 >= len(value_35.cells):
                    raise PortableFault(1, None)
                value_38 = value_35.cells[value_37].get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_40 = value_33.invoke(value_39)
            with _roots.heap.statement_context:
                value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_12f1c48871 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_5_12f1c48871(state, local_t2p_l5790_b050f8a443_0, local_t2p_l5791_91e8038690_1, local_t2p_l5792_e57c78ea02_2, local_t2p_l5793_775e1b11de_3, local_t2p_l5794_405f697ccb_4, local_t2p_l5795_479a5730b1_5, local_t2p_l5796_203a257432_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_5_12f1c48871"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_12f1c48871, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_12f1c48871:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_12f1c48871 = True
    with state._heap.frame(state, (local_t2p_l5790_b050f8a443_0, local_t2p_l5791_91e8038690_1, local_t2p_l5792_e57c78ea02_2, local_t2p_l5793_775e1b11de_3, local_t2p_l5794_405f697ccb_4, local_t2p_l5795_479a5730b1_5, local_t2p_l5796_203a257432_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l5796_203a257432_6.get()
                value_9 = value_8 == "Window"
                if value_9:
                    try:
                        value_10 = local_t2p_l5795_479a5730b1_5.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[0].append(value_11)
                        return value_11
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l5796_203a257432_6.get()
                value_13 = value_12 == "EventTarget"
                if value_13:
                    try:
                        value_14 = local_t2p_l5794_405f697ccb_4.get()
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[0].append(value_15)
                        return value_15
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l5796_203a257432_6.get()
                value_17 = value_16 == "setTimeout"
                if value_17:
                    try:
                        value_18 = local_t2p_l5793_775e1b11de_3.get()
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[0].append(value_21)
                        return value_21
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l5796_203a257432_6.get()
                value_23 = value_22 == "clearTimeout"
                if value_23:
                    try:
                        value_24 = local_t2p_l5793_775e1b11de_3.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[0].append(value_27)
                        return value_27
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l5796_203a257432_6.get()
                value_29 = value_28 == "setInterval"
                if value_29:
                    try:
                        value_30 = local_t2p_l5793_775e1b11de_3.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[0].append(value_33)
                        return value_33
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l5796_203a257432_6.get()
                value_35 = value_34 == "clearInterval"
                if value_35:
                    try:
                        value_36 = local_t2p_l5793_775e1b11de_3.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[0].append(value_39)
                        return value_39
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l5796_203a257432_6.get()
                value_41 = value_40 == "queueMicrotask"
                if value_41:
                    try:
                        value_42 = local_t2p_l5793_775e1b11de_3.get()
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        _roots.operands[0].append(value_45)
                        return value_45
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_46 = local_t2p_l5796_203a257432_6.get()
                value_47 = value_46 == "reportError"
                if value_47:
                    with _roots.heap.statement_context:
                        value_48 = _Cell("reportError")
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(1.0)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell("function reportError() { [native code] }")
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(False)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(True)
                        _roots.operands[-1].append(value_52)
                        value_53 = local_t2p_l5790_b050f8a443_0.get()
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l5792_e57c78ea02_2.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        def value_58(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_window_ts_t2p_static_fn_6_d17a80f2e2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_59 = capture0.get()
                                value_60 = value_59.clone() if value_59 is not None else None
                                value_61 = _Cell(value_60)
                                value_62 = capture1.get()
                                value_63 = _storage._copy_37f69ecb266d05(value_62, True)
                                value_64 = _Cell(value_63)
                                return value_58(value_61, value_64)
                            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_d17a80f2e2, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_d17a80f2e2), (state, capture0, capture1,))
                        value_65 = _roots.keep(value_58(value_54, value_57))
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_48, value_49, value_50, value_51, value_52, value_66)
                        _roots.operands[-1].append(value_67)
                        _roots.operands[0].append(value_67)
                        return value_67
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = local_t2p_l5791_91e8038690_1.get()
                _roots.operands[-1].append(value_68)
                value_69 = local_t2p_l5796_203a257432_6.get()
                if value_68 is None:
                    raise PortableFault(1, None)
                value_70 = value_68.invoke(value_69)
                _roots.operands[-1].append(value_70)
                _roots.operands[0].append(value_70)
                return value_70
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_44e66bb943 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_7_44e66bb943(state, local_t2p_l5797_4b43d91084_0, local_t2p_l5798_a399be8f19_1, local_t2p_l5799_286e79ed33_2) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_7_44e66bb943"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_44e66bb943, unit_232313f05355, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_44e66bb943:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_44e66bb943 = True
    with state._heap.frame(state, (local_t2p_l5797_4b43d91084_0, local_t2p_l5798_a399be8f19_1, local_t2p_l5799_286e79ed33_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5800_466bbf199c_3 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l5800_466bbf199c_3
                            value_6 = local_t2p_l5797_4b43d91084_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_5 < value_12
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l5797_4b43d91084_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l5800_466bbf199c_3
                                    value_20 = value_19
                                    if math.isnan(value_20):
                                        value_20 = 0
                                    elif math.isinf(value_20):
                                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                    else:
                                        value_20 = int(value_20)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    if value_21 < 0 or value_21 >= len(value_18.cells):
                                        raise PortableFault(1, None)
                                    value_22 = value_18.cells[value_21].get()
                                    local_t2p_l5801_9524020f3f_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l5801_9524020f3f_22.get()
                                    _roots.operands[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    _roots.operands[-1].append(value_26)
                                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                    _roots.operands[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _roots.operands[-1].append(value_28)
                                    value_29 = local_t2p_l5799_286e79ed33_2.get()
                                    _roots.operands[-1].append(value_29)
                                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                    _roots.operands[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _roots.operands[-1].append(value_31)
                                    value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_28, value_31)
                                    if value_32:
                                        def value_33():
                                            nonlocal local_t2p_l5800_466bbf199c_3
                                            with _roots.heap.statement_context:
                                                value_34 = local_t2p_l5801_9524020f3f_22.get()
                                                _roots.operands[-1].append(value_34)
                                                if value_34 is None:
                                                    raise PortableFault(1, None)
                                                value_35 = value_34.get()
                                                _roots.operands[-1].append(value_35)
                                                value_36 = (value_35._fields[8].get() if value_35._addressed & (1 << 8) else value_35._fields[8])
                                                value_37 = value_36 == ""
                                                if value_37:
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_38 = local_t2p_l5801_9524020f3f_22.get()
                                                _roots.operands[-1].append(value_38)
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                _roots.operands[-1].append(value_39)
                                                value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
                                                value_41 = value_40
                                                if not value_40:
                                                    value_42 = local_t2p_l5799_286e79ed33_2.get()
                                                    _roots.operands[-1].append(value_42)
                                                    value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                                                    value_44 = value_43 != 4
                                                    value_41 = value_44
                                                if value_41:
                                                    with _roots.heap.statement_context:
                                                        value_45 = local_t2p_l5801_9524020f3f_22.get()
                                                        _roots.operands[-1].append(value_45)
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45.get()
                                                        _roots.operands[-1].append(value_46)
                                                        value_47 = (value_46._fields[8].get() if value_46._addressed & (1 << 8) else value_46._fields[8])
                                                        value_48 = "t2p: " + value_47
                                                        value_49 = value_48 + " needs its original browser binding"
                                                        value_50 = _Cell(value_49)
                                                        _roots.operands[-1].append(value_50)
                                                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_50)
                                                        _roots.operands[-1].append(value_51)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_52 = _roots.keep(None)
                                                try:
                                                    value_54 = local_t2p_l5801_9524020f3f_22.get()
                                                    _roots.operands[-1].append(value_54)
                                                    if value_54 is None:
                                                        raise PortableFault(1, None)
                                                    value_55 = value_54.get()
                                                    _roots.operands[-1].append(value_55)
                                                    value_53 = value_55
                                                except PortableFault as value_56:
                                                    value_52 = value_56
                                                    value_53 = None
                                                value_57 = local_t2p_l5798_a399be8f19_1.get()
                                                _roots.operands[-1].append(value_57)
                                                value_58 = local_t2p_l5799_286e79ed33_2.get()
                                                _roots.operands[-1].append(value_58)
                                                if value_58.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_59 = value_58._read(0)
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_60 = value_57.invoke(value_59)
                                                _roots.operands[-1].append(value_60)
                                                if value_52 is not None:
                                                    raise value_52
                                                value_53._cell(1).value = _storage._store_37f69ecb266d05(value_53._cell(1).value, value_60)
                                            try:
                                                value_61 = None
                                                try:
                                                    value_63 = local_t2p_l5801_9524020f3f_22.get()
                                                    if value_63 is None:
                                                        raise PortableFault(1, None)
                                                    value_64 = value_63.get()
                                                    value_62 = value_64
                                                except PortableFault as value_65:
                                                    value_61 = value_65
                                                    value_62 = None
                                                if value_61 is not None:
                                                    raise value_61
                                                value_62._cell(8).value = ""
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_33()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_66 = local_t2p_l5800_466bbf199c_3
                                value_67 = value_66 + 1.0
                                local_t2p_l5800_466bbf199c_3 = value_67
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_7_9d7146d337(state, local_t2p_l5802_1f9decd73a_0) -> bool:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_7_9d7146d337"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l5802_1f9decd73a_0.get()
            value_3 = value_2 == "window"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l5802_1f9decd73a_0.get()
                value_6 = value_5 == "self"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l5802_1f9decd73a_0.get()
                value_9 = value_8 == "frames"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l5802_1f9decd73a_0.get()
                value_12 = value_11 == "parent"
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l5802_1f9decd73a_0.get()
                value_15 = value_14 == "top"
                value_13 = value_15
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5802_1f9decd73a_0, _leaf_result))

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_3630e5d2f6 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_7_3630e5d2f6(state, local_t2p_l5803_eac7d35919_0, local_t2p_l5804_3857835c3d_1) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_7_3630e5d2f6"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_3630e5d2f6, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_3630e5d2f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_3630e5d2f6 = True
    with state._heap.frame(state, (local_t2p_l5803_eac7d35919_0, local_t2p_l5804_3857835c3d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5804_3857835c3d_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l5804_3857835c3d_1.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 != 1
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l5804_3857835c3d_1.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = local_t2p_l5803_eac7d35919_0.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_13, value_16)
                    value_18 = _roots.keep(not (value_17))
                    value_10 = value_18
                if value_10:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_19)
                        _roots.operands[-1].append(value_20)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_0443ff23a1(state, local_t2p_l5805_b9e554ca6b_0, local_t2p_l5806_4e4567fe82_1, local_t2p_l5807_70b5e5f237_2, local_t2p_l5808_d091d1a10d_3, local_t2p_l5809_523c2c4fd5_4, local_t2p_l5810_546a61dca2_5, local_t2p_l5811_34921ff64f_6, local_t2p_l5812_a796d30556_7):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_0443ff23a1"
    with state._heap.frame(state, (local_t2p_l5805_b9e554ca6b_0, local_t2p_l5806_4e4567fe82_1, local_t2p_l5807_70b5e5f237_2, local_t2p_l5808_d091d1a10d_3, local_t2p_l5809_523c2c4fd5_4, local_t2p_l5810_546a61dca2_5, local_t2p_l5811_34921ff64f_6, local_t2p_l5812_a796d30556_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l5807_70b5e5f237_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l5811_34921ff64f_6.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_12 = value_9.invoke(value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l5808_d091d1a10d_3.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                value_16 = value_15 == "event"
                if value_16:
                    value_18 = local_t2p_l5805_b9e554ca6b_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                    _roots.operands[-1].append(value_20)
                    value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                    _roots.operands[-1].append(value_21)
                    value_17 = value_21
                else:
                    value_22 = local_t2p_l5806_4e4567fe82_1.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                    _roots.operands[-1].append(value_23)
                    value_17 = value_23
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_26d1fa510d = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_26d1fa510d(state, local_t2p_l5813_25bb6f5895_0, local_t2p_l5814_7e99da37cc_1, local_t2p_l5815_a80a176eb3_2, local_t2p_l5816_0c46a33c96_3, local_t2p_l5817_969fbe9b53_4, local_t2p_l5818_3c972083ac_5, local_t2p_l5819_e1c38f280e_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_26d1fa510d"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_26d1fa510d, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_26d1fa510d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_26d1fa510d = True
    with state._heap.frame(state, (local_t2p_l5813_25bb6f5895_0, local_t2p_l5814_7e99da37cc_1, local_t2p_l5815_a80a176eb3_2, local_t2p_l5816_0c46a33c96_3, local_t2p_l5817_969fbe9b53_4, local_t2p_l5818_3c972083ac_5, local_t2p_l5819_e1c38f280e_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l5814_7e99da37cc_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l5818_3c972083ac_5.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_11 = value_8.invoke(value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l5813_25bb6f5895_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l5815_a80a176eb3_2.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l5819_e1c38f280e_6.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(0.0)
                _roots.operands[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_21, value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(True)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(True)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(True)
                _roots.operands[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_13, value_19, value_24, value_25, value_26, value_27)
            with _roots.heap.statement_context:
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
