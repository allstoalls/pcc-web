# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_window_ts_BrowserCurrentE_3f429bd34e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663737363936653634366637373566373437335f7334323732366637373733363537323433373537323732363536653734343537363635366537343566333933363332"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

class Type_t2p_rt_browser_window_ts_JsBrowserWindow_1c20f1bc15(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663737363936653634366637373566373437335f7334613733343237323666373737333635373235373639366536343666373735323635363636353732363536653633363535663331333033313337"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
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

    @property
    def _slot_viewportWidth_1090cc80d0(self):
        return self._cell(5)

    @property
    def _slot_viewportHeight_b51a3a26af(self):
        return self._cell(6)

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5 = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5(state, local_t2p_l8451_45c8672b5a_0, local_t2p_l8452_91a314dcf4_1) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5, unit_978244ecfe9e, unit_ac2a4879f67a, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5 = True
    with state._heap.frame(state, (local_t2p_l8451_45c8672b5a_0, local_t2p_l8452_91a314dcf4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l8451_45c8672b5a_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                local_t2p_l8453_42fec50b52_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8453_42fec50b52_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l8452_91a314dcf4_1.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 != 7
                    value_11 = value_14
                value_15 = value_11
                if not value_11:
                    value_16 = local_t2p_l8452_91a314dcf4_1.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                    _stmt_stack[-1].append(value_19)
                    value_20 = _storage._read_tag_bd2038ed2e069f(value_19, _roots.operands[-1])
                    value_21 = value_20 != 37
                    value_15 = value_21
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("t2p: browser document binding requires original branded objects")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_22)
                        _stmt_stack[-1].append(value_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("Window.global")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l8454_7d51282dda_25 = _roots.bind(_Cell(value_25))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8455_a7990e5c36_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_28 = local_t2p_l8455_a7990e5c36_26
                            value_29 = local_t2p_l8453_42fec50b52_6.get()
                            if value_29.tag != 7:
                                raise PortableFault(1, None)
                            value_30 = value_29._read(0)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_28 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_39 = local_t2p_l8453_42fec50b52_6.get()
                                    if value_39.tag != 7:
                                        raise PortableFault(1, None)
                                    value_40 = value_39._read(0)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    value_44 = local_t2p_l8455_a7990e5c36_26
                                    value_45 = value_44
                                    if math.isnan(value_45):
                                        value_45 = 0
                                    elif math.isinf(value_45):
                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                    else:
                                        value_45 = int(value_45)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    if value_46 < 0 or value_46 >= len(value_43.cells):
                                        raise PortableFault(1, None)
                                    value_47 = value_43.cells[value_46].get()
                                    local_t2p_l8456_901ff1dab0_47 = _roots.bind(_Cell(value_47))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l8456_901ff1dab0_47.get()
                                    _stmt_stack[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _storage._read_tag_722c8d56560652(value_51, _roots.operands[-1])
                                    value_53 = value_52 == 4
                                    value_54 = value_53
                                    if value_53:
                                        value_55 = local_t2p_l8456_901ff1dab0_47.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                        _stmt_stack[-1].append(value_57)
                                        if value_57.tag != 4:
                                            raise PortableFault(1, None)
                                        value_58 = value_57._read(0)
                                        value_59 = value_58 == "document"
                                        value_54 = value_59
                                    if value_54:
                                        def value_60():
                                            nonlocal local_t2p_l8455_a7990e5c36_26
                                            with _roots.heap.statement_context:
                                                value_61 = local_t2p_l8456_901ff1dab0_47.get()
                                                _stmt_stack[-1].append(value_61)
                                                if value_61 is None:
                                                    raise PortableFault(1, None)
                                                value_62 = value_61.get()
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = (value_62._fields[8].get() if value_62._addressed & (1 << 8) else value_62._fields[8])
                                                value_64 = value_63 == ""
                                                value_65 = value_64
                                                if not value_64:
                                                    value_66 = local_t2p_l8456_901ff1dab0_47.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    if value_66 is None:
                                                        raise PortableFault(1, None)
                                                    value_67 = value_66.get()
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = (value_67._fields[4].get() if value_67._addressed & (1 << 4) else value_67._fields[4])
                                                    value_69 = not (value_68)
                                                    value_65 = value_69
                                                if value_65:
                                                    with _roots.heap.statement_context:
                                                        value_70 = _Cell("t2p: browser document binding is already initialized")
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l8457_e8473b9fd2_71 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_73 = local_t2p_l8457_e8473b9fd2_71
                                                            value_74 = local_t2p_l8454_7d51282dda_25.get()
                                                            if value_74 is None:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74.get()
                                                            value_76 = len(value_75.cells)
                                                            value_77 = int(value_76) & ((1 << 64) - 1)
                                                            value_78 = float(value_77)
                                                            value_79 = value_73 < value_78
                                                            value_80 = value_79
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_80:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_81 = local_t2p_l8454_7d51282dda_25.get()
                                                                _stmt_stack[-1].append(value_81)
                                                                if value_81 is None:
                                                                    raise PortableFault(1, None)
                                                                value_82 = value_81.get()
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = local_t2p_l8457_e8473b9fd2_71
                                                                value_84 = value_83
                                                                if math.isnan(value_84):
                                                                    value_84 = 0
                                                                elif math.isinf(value_84):
                                                                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                                                                else:
                                                                    value_84 = int(value_84)
                                                                value_85 = int(value_84) & ((1 << 64) - 1)
                                                                if value_85 < 0 or value_85 >= len(value_82.cells):
                                                                    raise PortableFault(1, None)
                                                                value_86 = value_82.cells[value_85].get()
                                                                _stmt_stack[-1].append(value_86)
                                                                if value_86 is None:
                                                                    raise PortableFault(1, None)
                                                                value_87 = value_86.get()
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                                                                value_89 = value_88 == "document"
                                                                if value_89:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_90 = local_t2p_l8454_7d51282dda_25.get()
                                                                            if value_90 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_91 = value_90.get()
                                                                            value_92 = local_t2p_l8457_e8473b9fd2_71
                                                                            value_93 = value_92
                                                                            if math.isnan(value_93):
                                                                                value_93 = 0
                                                                            elif math.isinf(value_93):
                                                                                value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                                                            else:
                                                                                value_93 = int(value_93)
                                                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                                                            if value_94 < 0 or value_94 >= len(value_91.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_95 = value_91.cells[value_94].get()
                                                                            local_t2p_l8458_e2ea164a08_95 = value_95
                                                                            _roots.scopes[-1].append(local_t2p_l8458_e2ea164a08_95)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_97 = None
                                                                            try:
                                                                                value_99 = local_t2p_l8456_901ff1dab0_47.get()
                                                                                _stmt_stack[-1].append(value_99)
                                                                                if value_99 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_100 = value_99.get()
                                                                                _stmt_stack[-1].append(value_100)
                                                                                value_98 = value_100
                                                                            except PortableFault as value_101:
                                                                                value_97 = value_101
                                                                                value_98 = None
                                                                            value_102 = local_t2p_l8458_e2ea164a08_95
                                                                            if value_102 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_103 = value_102.get()
                                                                            _stmt_stack[-1].append(value_103)
                                                                            value_104 = (value_103._fields[8].get() if value_103._addressed & (1 << 8) else value_103._fields[8])
                                                                            value_105 = _Cell(value_104)
                                                                            _stmt_stack[-1].append(value_105)
                                                                            value_106 = local_t2p_l8458_e2ea164a08_95
                                                                            if value_106 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_107 = value_106.get()
                                                                            _stmt_stack[-1].append(value_107)
                                                                            value_108 = (value_107._fields[9].get() if value_107._addressed & (1 << 9) else value_107._fields[9])
                                                                            value_109 = _Cell(value_108)
                                                                            _stmt_stack[-1].append(value_109)
                                                                            value_110 = local_t2p_l8458_e2ea164a08_95
                                                                            if value_110 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_111 = value_110.get()
                                                                            _stmt_stack[-1].append(value_111)
                                                                            value_112 = (value_111._fields[10].get() if value_111._addressed & (1 << 10) else value_111._fields[10])
                                                                            value_113 = _Cell(value_112)
                                                                            _stmt_stack[-1].append(value_113)
                                                                            value_114 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_115)
                                                                            value_116 = local_t2p_l8452_91a314dcf4_1.get()
                                                                            _stmt_stack[-1].append(value_116)
                                                                            value_117 = _storage._copy_722c8d56560652(value_116, False)
                                                                            _stmt_stack[-1].append(value_117)
                                                                            value_118 = _Cell(value_117)
                                                                            _stmt_stack[-1].append(value_118)
                                                                            value_119 = local_t2p_l8453_42fec50b52_6.get()
                                                                            _stmt_stack[-1].append(value_119)
                                                                            value_120 = _storage._copy_722c8d56560652(value_119, False)
                                                                            _stmt_stack[-1].append(value_120)
                                                                            value_121 = _Cell(value_120)
                                                                            _stmt_stack[-1].append(value_121)
                                                                            def value_122(capture0, capture1):
                                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                                    return fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                def clone():
                                                                                    value_123 = capture0.get()
                                                                                    value_124 = _storage._copy_722c8d56560652(value_123, True)
                                                                                    value_125 = _Cell(value_124)
                                                                                    value_126 = capture1.get()
                                                                                    value_127 = _storage._copy_722c8d56560652(value_126, True)
                                                                                    value_128 = _Cell(value_127)
                                                                                    return value_122(value_125, value_128)
                                                                                return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7), (state, capture0, capture1,))
                                                                            value_129 = _roots.keep(value_122(value_118, value_121))
                                                                            value_130 = _Cell(value_129)
                                                                            _stmt_stack[-1].append(value_130)
                                                                            value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_105, value_109, value_113, value_114, value_115, value_130)
                                                                            _stmt_stack[-1].append(value_131)
                                                                            if value_97 is not None:
                                                                                raise value_97
                                                                            value_98._cell(2).value = _storage._store_722c8d56560652(value_98._cell(2).value, value_131)
                                                                        try:
                                                                            value_132 = None
                                                                            try:
                                                                                value_134 = local_t2p_l8456_901ff1dab0_47.get()
                                                                                if value_134 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_135 = value_134.get()
                                                                                value_133 = value_135
                                                                            except PortableFault as value_136:
                                                                                value_132 = value_136
                                                                                value_133 = None
                                                                            if value_132 is not None:
                                                                                raise value_132
                                                                            value_133._cell(8).value = ""
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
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
                                                                value_137 = local_t2p_l8457_e8473b9fd2_71
                                                                value_138 = value_137 + 1.0
                                                                local_t2p_l8457_e8473b9fd2_71 = value_138
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_60()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_139 = local_t2p_l8455_a7990e5c36_26
                                value_140 = value_139 + 1.0
                                local_t2p_l8455_a7990e5c36_26 = value_140
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_141 = _Cell("t2p: original Window document descriptor is missing")
                _stmt_stack[-1].append(value_141)
                value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_141)
                _stmt_stack[-1].append(value_142)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed = False
def fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed(state, local_t2p_l8459_ceeb49a925_0) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed"
    global _linked_fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed = True
    with state._heap.frame(state, (local_t2p_l8459_ceeb49a925_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: browser Window storage is still being constructed")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0 = False
def fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0(state, local_t2p_l8460_b427d13e9f_0):
    "Generated function: fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0"
    global _linked_fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0 = True
    with state._heap.frame(state, (local_t2p_l8460_b427d13e9f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8460_b427d13e9f_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                if value_4:
                    value_6 = local_t2p_l8460_b427d13e9f_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_9)
                    _stmt_stack[-1].append(value_10)
                    value_5 = value_10
                else:
                    value_11 = local_t2p_l8460_b427d13e9f_0.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_5 = value_15
                _roots.operands[0].append(value_5)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19 = False
def fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19(state, local_t2p_l8461_82caf51bc6_0, local_t2p_l8462_3905701545_1):
    "Generated function: fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19"
    global _linked_fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19 = True
    with state._heap.frame(state, (local_t2p_l8461_82caf51bc6_0, local_t2p_l8462_3905701545_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l8461_82caf51bc6_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l8461_82caf51bc6_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
                        _stmt_stack[-1].append(value_8)
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l8461_82caf51bc6_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                        value_15 = local_t2p_l8461_82caf51bc6_0.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                        value_18 = local_t2p_l8461_82caf51bc6_0.get()
                        _stmt_stack[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                        value_21 = local_t2p_l8461_82caf51bc6_0.get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                        value_24 = local_t2p_l8461_82caf51bc6_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
                        if value_26:
                            value_27 = ""
                        else:
                            value_28 = local_t2p_l8462_3905701545_1.get()
                            value_29 = value_28 + "."
                            value_30 = local_t2p_l8461_82caf51bc6_0.get()
                            _stmt_stack[-1].append(value_30)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                            value_33 = value_29 + value_32
                            value_27 = value_33
                        value_34 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_5, value_9, value_10, value_11, value_14, value_17, value_20, value_23, value_27))
                        local_t2p_l8463_f0ba8cf4a7_34 = _roots.bind(_Cell(value_34))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l8463_f0ba8cf4a7_34)
                    value_37 = value_36
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_originalPropert_5583d56562 = False
def fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, local_t2p_l8464_9a1400bfe6_0, local_t2p_l8465_9d304a61db_1) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_originalPropert_5583d56562"
    global _linked_fn_t2p_rt_browser_window_ts_originalPropert_5583d56562, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_originalPropert_5583d56562:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_originalPropert_5583d56562 = True
    with state._heap.frame(state, (local_t2p_l8464_9a1400bfe6_0, local_t2p_l8465_9d304a61db_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8465_9d304a61db_1.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l8466_29581f528f_5 = value_5
                _roots.scopes[-1].append(local_t2p_l8466_29581f528f_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l8464_9a1400bfe6_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                local_t2p_l8467_49f9b9d822_9 = _roots.bind(_Cell(value_9))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l8468_efab922d5f_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l8468_efab922d5f_11)
                    value_14 = value_13
                local_t2p_l8469_91dca0e2dd_14 = value_14
                _roots.scopes[-1].append(local_t2p_l8469_91dca0e2dd_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8470_4aee142214_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l8470_4aee142214_15
                            value_18 = local_t2p_l8466_29581f528f_5
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = local_t2p_l8466_29581f528f_5
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l8470_4aee142214_15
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
                                    local_t2p_l8471_658c7ebe61_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l8471_658c7ebe61_30.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l8465_9d304a61db_1.get()
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19(state, value_33, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l8472_2c9f4f64ba_36 = _roots.bind(_Cell(value_36))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l8473_4c57588af4_37 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_39 = local_t2p_l8473_4c57588af4_37
                                                value_40 = local_t2p_l8467_49f9b9d822_9.get()
                                                if value_40 is None:
                                                    raise PortableFault(1, None)
                                                value_41 = value_40.get()
                                                value_42 = len(value_41.cells)
                                                value_43 = int(value_42) & ((1 << 64) - 1)
                                                value_44 = float(value_43)
                                                value_45 = value_39 < value_44
                                                value_46 = value_45
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_46:
                                                break
                                            try:
                                                def value_47():
                                                    nonlocal local_t2p_l8470_4aee142214_15, local_t2p_l8473_4c57588af4_37
                                                    with _roots.heap.statement_context:
                                                        value_48 = local_t2p_l8467_49f9b9d822_9.get()
                                                        _stmt_stack[-1].append(value_48)
                                                        if value_48 is None:
                                                            raise PortableFault(1, None)
                                                        value_49 = value_48.get()
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = local_t2p_l8473_4c57588af4_37
                                                        value_51 = value_50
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
                                                        _stmt_stack[-1].append(value_53)
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = _Cell(value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = local_t2p_l8472_2c9f4f64ba_36.get()
                                                        _stmt_stack[-1].append(value_58)
                                                        if value_58 is None:
                                                            raise PortableFault(1, None)
                                                        value_59 = value_58.get()
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _storage._copy_722c8d56560652(value_60, False)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell(value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_57, value_62)
                                                        if value_63:
                                                            try:
                                                                value_64 = local_t2p_l8467_49f9b9d822_9.get()
                                                                if value_64 is None:
                                                                    raise PortableFault(1, None)
                                                                value_65 = value_64.get()
                                                                value_66 = local_t2p_l8473_4c57588af4_37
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
                                                                local_t2p_l8472_2c9f4f64ba_36.value = value_69
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_70 = local_t2p_l8472_2c9f4f64ba_36.get()
                                                                _stmt_stack[-1].append(value_70)
                                                                if value_70 is None:
                                                                    raise PortableFault(1, None)
                                                                value_71 = value_70.get()
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = (value_71._fields[4].get() if value_71._addressed & (1 << 4) else value_71._fields[4])
                                                                value_73 = local_t2p_l8471_658c7ebe61_30.get()
                                                                _stmt_stack[-1].append(value_73)
                                                                if value_73 is None:
                                                                    raise PortableFault(1, None)
                                                                value_74 = value_73.get()
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = (value_74._fields[5].get() if value_74._addressed & (1 << 5) else value_74._fields[5])
                                                                value_76 = value_72 != value_75
                                                                if value_76:
                                                                    with _roots.heap.statement_context:
                                                                        value_77 = _Cell("t2p: browser Window descriptor kind changed")
                                                                        _stmt_stack[-1].append(value_77)
                                                                        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_77)
                                                                        _stmt_stack[-1].append(value_78)
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return(None)
                                                                else:
                                                                    pass
                                                            try:
                                                                value_79 = None
                                                                try:
                                                                    value_81 = local_t2p_l8472_2c9f4f64ba_36.get()
                                                                    if value_81 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_82 = value_81.get()
                                                                    value_80 = value_82
                                                                except PortableFault as value_83:
                                                                    value_79 = value_83
                                                                    value_80 = None
                                                                value_84 = local_t2p_l8471_658c7ebe61_30.get()
                                                                if value_84 is None:
                                                                    raise PortableFault(1, None)
                                                                value_85 = value_84.get()
                                                                value_86 = (value_85._fields[2].get() if value_85._addressed & (1 << 2) else value_85._fields[2])
                                                                if value_79 is not None:
                                                                    raise value_79
                                                                value_80._cell(5).value = value_86
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            try:
                                                                value_87 = None
                                                                try:
                                                                    value_89 = local_t2p_l8472_2c9f4f64ba_36.get()
                                                                    if value_89 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_90 = value_89.get()
                                                                    value_88 = value_90
                                                                except PortableFault as value_91:
                                                                    value_87 = value_91
                                                                    value_88 = None
                                                                value_92 = local_t2p_l8471_658c7ebe61_30.get()
                                                                if value_92 is None:
                                                                    raise PortableFault(1, None)
                                                                value_93 = value_92.get()
                                                                value_94 = (value_93._fields[3].get() if value_93._addressed & (1 << 3) else value_93._fields[3])
                                                                if value_87 is not None:
                                                                    raise value_87
                                                                value_88._cell(6).value = value_94
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            try:
                                                                value_95 = None
                                                                try:
                                                                    value_97 = local_t2p_l8472_2c9f4f64ba_36.get()
                                                                    if value_97 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_98 = value_97.get()
                                                                    value_96 = value_98
                                                                except PortableFault as value_99:
                                                                    value_95 = value_99
                                                                    value_96 = None
                                                                value_100 = local_t2p_l8471_658c7ebe61_30.get()
                                                                if value_100 is None:
                                                                    raise PortableFault(1, None)
                                                                value_101 = value_100.get()
                                                                value_102 = (value_101._fields[4].get() if value_101._addressed & (1 << 4) else value_101._fields[4])
                                                                if value_95 is not None:
                                                                    raise value_95
                                                                value_96._cell(7).value = value_102
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            pass
                                                value_47()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_103():
                                                    nonlocal local_t2p_l8470_4aee142214_15, local_t2p_l8473_4c57588af4_37
                                                    try:
                                                        value_104 = local_t2p_l8473_4c57588af4_37
                                                        value_105 = value_104 + 1.0
                                                        local_t2p_l8473_4c57588af4_37 = value_105
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_103()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l8469_91dca0e2dd_14
                                    if value_106 is None:
                                        raise PortableFault(1, None)
                                    value_107 = value_106.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l8472_2c9f4f64ba_36.get()
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = value_107.capacity
                                    try:
                                        value_107.cells.append(_Cell(value_108))
                                        value_110 = len(value_107.cells)
                                        value_107.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                                        if value_107.capacity != value_109:
                                            value_107.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_111 = local_t2p_l8470_4aee142214_15
                                value_112 = value_111 + 1.0
                                local_t2p_l8470_4aee142214_15 = value_112
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l8464_9a1400bfe6_0.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l8469_91dca0e2dd_14
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_114, value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d(state, local_t2p_l8474_6870e16d1b_0, local_t2p_l8475_b3c04cb184_1):
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5781308b4b8, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e5097580a892, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_web.runtime.units.runtime_source import browser_timers_d7ba4cf44c as unit_c5781308b4b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d = True
    with state._heap.frame(state, (local_t2p_l8474_6870e16d1b_0, local_t2p_l8475_b3c04cb184_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _roots.keep(Type_t2p_rt_browser_window_ts_BrowserCurrentE_3f429bd34e(value_3))
                        local_t2p_l8476_657c73fe76_4 = _roots.bind(_Cell(value_4))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l8476_657c73fe76_4)
                    value_7 = value_6
                local_t2p_l8477_5a453b852b_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8477_5a453b852b_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                local_t2p_l8478_ea71bd7024_14 = value_14
                _roots.scopes[-1].append(local_t2p_l8478_ea71bd7024_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l8479_6e6445ce55_22 = value_22
                _roots.scopes[-1].append(local_t2p_l8479_6e6445ce55_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l8479_6e6445ce55_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(36, ())
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_27, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l8480_233b54863c_30 = value_30
                _roots.scopes[-1].append(local_t2p_l8480_233b54863c_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l8480_233b54863c_30
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l8481_887e8b869a_38 = value_38
                _roots.scopes[-1].append(local_t2p_l8481_887e8b869a_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l8481_887e8b869a_38
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed(state, _Cell(argument0))
                    def clone():
                        return value_44()
                    return _Function(fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed), (state, ))
                value_45 = _roots.keep(value_44())
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [value_46, value_48])
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_43, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l8482_11a6c53a9d_51 = _roots.bind(_Cell(value_51))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_53 = None
                try:
                    value_55 = local_t2p_l8482_11a6c53a9d_51.get()
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                if value_53 is not None:
                    raise value_53
                value_54._cell(10).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l8482_11a6c53a9d_51.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l8483_46c639416f_60 = _roots.bind(_Cell(value_60))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l8483_46c639416f_60.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l8474_6870e16d1b_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_c5781308b4b8.fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760(state, value_64, value_66)
                _stmt_stack[-1].append(value_67)
                local_t2p_l8484_8f9e1104d1_67 = value_67
                _roots.scopes[-1].append(local_t2p_l8484_8f9e1104d1_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(0.0)
                _stmt_stack[-1].append(value_70)
                def value_71():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_71()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178), (state, ))
                value_72 = _roots.keep(value_71())
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                def value_74():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_74()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d), (state, ))
                value_75 = _roots.keep(value_74())
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("function EventTarget() { [native code] }")
                _stmt_stack[-1].append(value_77)
                value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_69, value_70, value_73, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l8485_293ddac7e4_78 = value_78
                _roots.scopes[-1].append(local_t2p_l8485_293ddac7e4_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = _Cell("Window")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(0.0)
                _stmt_stack[-1].append(value_81)
                def value_82():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_82()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b), (state, ))
                value_83 = _roots.keep(value_82())
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                def value_85():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_85()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce), (state, ))
                value_86 = _roots.keep(value_85())
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("function Window() { [native code] }")
                _stmt_stack[-1].append(value_88)
                value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_80, value_81, value_84, value_87, value_88)
                _stmt_stack[-1].append(value_89)
                local_t2p_l8486_032807d4e6_89 = value_89
                _roots.scopes[-1].append(local_t2p_l8486_032807d4e6_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l8486_032807d4e6_89
                value_92 = _storage._read_tag_722c8d56560652(value_91, _roots.operands[-1])
                value_93 = value_92 != 7
                value_94 = value_93
                if not value_93:
                    value_95 = local_t2p_l8485_293ddac7e4_78
                    value_96 = _storage._read_tag_722c8d56560652(value_95, _roots.operands[-1])
                    value_97 = value_96 != 7
                    value_94 = value_97
                if value_94:
                    _stmt_stack.append([])
                    try:
                        value_98 = _Cell("t2p: browser constructor metadata needs its callable storage")
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_98)
                        _stmt_stack[-1].append(value_99)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_100 = local_t2p_l8483_46c639416f_60.get()
                                value_101 = _storage._copy_722c8d56560652(value_100, False)
                                value_102 = local_t2p_l8486_032807d4e6_89
                                value_103 = _storage._copy_722c8d56560652(value_102, False)
                                value_104 = local_t2p_l8485_293ddac7e4_78
                                value_105 = _storage._copy_722c8d56560652(value_104, False)
                                value_106 = local_t2p_l8484_8f9e1104d1_67
                                value_107 = local_t2p_l8478_ea71bd7024_14
                                value_108 = Type_t2p_rt_browser_window_ts_JsBrowserWindow_1c20f1bc15(value_101, value_103, value_105, value_107, value_106, 0.0, 0.0)
                                local_t2p_l8487_7edc8f583b_108 = _roots.bind(_Cell(value_108))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_110 = _roots.keep(local_t2p_l8487_7edc8f583b_108)
                            value_111 = value_110
                        _roots.operands[0].append(value_111)
                        return value_111
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_112 = None
                try:
                    value_114 = local_t2p_l8486_032807d4e6_89
                    if value_114.tag != 7:
                        raise PortableFault(1, None)
                    value_115 = value_114._read(0)
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115.get()
                    value_113 = value_116
                except PortableFault as value_117:
                    value_112 = value_117
                    value_113 = None
                value_118 = local_t2p_l8485_293ddac7e4_78
                value_119 = _storage._copy_722c8d56560652(value_118, False)
                if value_112 is not None:
                    raise value_112
                value_113._cell(0).value = _storage._store_722c8d56560652(value_113._cell(0).value, value_119)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l8486_032807d4e6_89
                if value_120.tag != 7:
                    raise PortableFault(1, None)
                value_121 = value_120._read(0)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("prototype")
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l8481_887e8b869a_38
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(False)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(False)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(False)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_122, value_123, value_127, value_128, value_129, value_130)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_132 = local_t2p_l8485_293ddac7e4_78
                if value_132.tag != 7:
                    raise PortableFault(1, None)
                value_133 = value_132._read(0)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("prototype")
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l8479_6e6445ce55_22
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(False)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(False)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(False)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_134, value_135, value_139, value_140, value_141, value_142)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_144 = local_t2p_l8481_887e8b869a_38
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("constructor")
                _stmt_stack[-1].append(value_146)
                value_147 = local_t2p_l8486_032807d4e6_89
                value_148 = _storage._copy_722c8d56560652(value_147, False)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(False)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(True)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(True)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_145, value_146, value_149, value_150, value_151, value_152)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_154 = local_t2p_l8479_6e6445ce55_22
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("constructor")
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l8485_293ddac7e4_78
                value_158 = _storage._copy_722c8d56560652(value_157, False)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(False)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(True)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(True)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_155, value_156, value_159, value_160, value_161, value_162)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_164 = local_t2p_l8479_6e6445ce55_22
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("EventTarget.prototype")
                _stmt_stack[-1].append(value_166)
                value_167 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_165, value_166)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l8480_233b54863c_30
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("WindowProperties")
                _stmt_stack[-1].append(value_170)
                value_171 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_169, value_170)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_172 = local_t2p_l8481_887e8b869a_38
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("Window.prototype")
                _stmt_stack[-1].append(value_174)
                value_175 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_173, value_174)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_176 = local_t2p_l8486_032807d4e6_89
                if value_176.tag != 7:
                    raise PortableFault(1, None)
                value_177 = value_176._read(0)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("Window.constructor")
                _stmt_stack[-1].append(value_179)
                value_180 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_178, value_179)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_181 = local_t2p_l8485_293ddac7e4_78
                if value_181.tag != 7:
                    raise PortableFault(1, None)
                value_182 = value_181._read(0)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("EventTarget.constructor")
                _stmt_stack[-1].append(value_184)
                value_185 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_183, value_184)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_186 = local_t2p_l8474_6870e16d1b_0.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = local_t2p_l8475_b3c04cb184_1.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = local_t2p_l8483_46c639416f_60.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _storage._copy_722c8d56560652(value_190, False)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = local_t2p_l8484_8f9e1104d1_67
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = local_t2p_l8485_293ddac7e4_78
                value_196 = _storage._copy_722c8d56560652(value_195, False)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = local_t2p_l8486_032807d4e6_89
                value_199 = _storage._copy_722c8d56560652(value_198, False)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                def value_201(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_202 = capture0.get()
                        value_203 = value_202.clone() if value_202 is not None else None
                        value_204 = _Cell(value_203)
                        value_205 = capture1.get()
                        value_206 = value_205.clone() if value_205 is not None else None
                        value_207 = _Cell(value_206)
                        value_208 = capture2.get()
                        value_209 = _storage._copy_722c8d56560652(value_208, True)
                        value_210 = _Cell(value_209)
                        value_211 = capture3.get()
                        value_212 = _Cell(value_211)
                        value_213 = capture4.get()
                        value_214 = _storage._copy_722c8d56560652(value_213, True)
                        value_215 = _Cell(value_214)
                        value_216 = capture5.get()
                        value_217 = _storage._copy_722c8d56560652(value_216, True)
                        value_218 = _Cell(value_217)
                        return value_201(value_204, value_207, value_210, value_212, value_215, value_218)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_219 = _roots.keep(value_201(value_187, value_189, value_192, value_194, value_197, value_200))
                local_t2p_l8488_8a4a4ba4fe_219 = value_219
                _roots.scopes[-1].append(local_t2p_l8488_8a4a4ba4fe_219)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_221 = local_t2p_l8482_11a6c53a9d_51.get()
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = local_t2p_l8488_8a4a4ba4fe_219
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                def value_225(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_226 = capture0.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture1.get()
                        value_229 = value_228.clone() if value_228 is not None else None
                        value_230 = _Cell(value_229)
                        return value_225(value_227, value_230)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c), (state, capture0, capture1,))
                value_231 = _roots.keep(value_225(value_222, value_224))
                local_t2p_l8489_0d55963ede_231 = value_231
                _roots.scopes[-1].append(local_t2p_l8489_0d55963ede_231)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_233 = None
                try:
                    value_235 = local_t2p_l8482_11a6c53a9d_51.get()
                    if value_235 is None:
                        raise PortableFault(1, None)
                    value_236 = value_235.get()
                    value_234 = value_236
                except PortableFault as value_237:
                    value_233 = value_237
                    value_234 = None
                value_238 = local_t2p_l8489_0d55963ede_231
                value_239 = _Cell(value_238)
                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
                value_241 = _Cell(value_240)
                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [value_239, value_241])
                if value_233 is not None:
                    raise value_233
                value_234._cell(6).value = _storage._store_bd2038ed2e069f(value_234._cell(6).value, value_242)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                def value_243():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56(state, _Cell(argument0))
                    def clone():
                        return value_243()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56), (state, ))
                value_244 = _roots.keep(value_243())
                local_t2p_l8490_b78b9d8c3f_244 = _roots.bind(_Cell(value_244))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_246 = local_t2p_l8483_46c639416f_60.get()
                _stmt_stack[-1].append(value_246)
                value_247 = _storage._copy_722c8d56560652(value_246, False)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                def value_249(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0(state, capture0, _Cell(argument1))
                    def clone():
                        value_250 = capture0.get()
                        value_251 = _storage._copy_722c8d56560652(value_250, True)
                        value_252 = _Cell(value_251)
                        return value_249(value_252)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0), (state, capture0,))
                value_253 = _roots.keep(value_249(value_248))
                local_t2p_l8491_9f5979bfe2_253 = _roots.bind(_Cell(value_253))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_255 = _Cell("Window.global")
                _stmt_stack[-1].append(value_255)
                value_256 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_255)
                _stmt_stack[-1].append(value_256)
                local_t2p_l8492_25b2c9d7ee_256 = value_256
                _roots.scopes[-1].append(local_t2p_l8492_25b2c9d7ee_256)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8493_792749389b_257 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_259 = local_t2p_l8493_792749389b_257
                            value_260 = local_t2p_l8492_25b2c9d7ee_256
                            if value_260 is None:
                                raise PortableFault(1, None)
                            value_261 = value_260.get()
                            value_262 = len(value_261.cells)
                            value_263 = int(value_262) & ((1 << 64) - 1)
                            value_264 = float(value_263)
                            value_265 = value_259 < value_264
                            value_266 = value_265
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_266:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_267 = local_t2p_l8492_25b2c9d7ee_256
                                    if value_267 is None:
                                        raise PortableFault(1, None)
                                    value_268 = value_267.get()
                                    value_269 = local_t2p_l8493_792749389b_257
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
                                    local_t2p_l8494_1c2dde83e2_272 = _roots.bind(_Cell(value_272))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_274 = local_t2p_l8494_1c2dde83e2_272.get()
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = _Cell(value_274)
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = _Cell("Window.global")
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19(state, value_275, value_276)
                                    _stmt_stack[-1].append(value_277)
                                    local_t2p_l8495_4a49b95622_277 = _roots.bind(_Cell(value_277))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_279 = local_t2p_l8494_1c2dde83e2_272.get()
                                    _stmt_stack[-1].append(value_279)
                                    if value_279 is None:
                                        raise PortableFault(1, None)
                                    value_280 = value_279.get()
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = (value_280._fields[0].get() if value_280._addressed & (1 << 0) else value_280._fields[0])
                                    value_282 = value_281 == "globalThis"
                                    if value_282:
                                        def value_283():
                                            nonlocal local_t2p_l8493_792749389b_257
                                            try:
                                                value_284 = None
                                                try:
                                                    value_286 = local_t2p_l8495_4a49b95622_277.get()
                                                    if value_286 is None:
                                                        raise PortableFault(1, None)
                                                    value_287 = value_286.get()
                                                    value_285 = value_287
                                                except PortableFault as value_288:
                                                    value_284 = value_288
                                                    value_285 = None
                                                value_289 = local_t2p_l8483_46c639416f_60.get()
                                                value_290 = _storage._copy_722c8d56560652(value_289, False)
                                                if value_284 is not None:
                                                    raise value_284
                                                value_285._cell(1).value = _storage._store_722c8d56560652(value_285._cell(1).value, value_290)
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_291 = None
                                                try:
                                                    value_293 = local_t2p_l8495_4a49b95622_277.get()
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
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_283()
                                    else:
                                        def value_296():
                                            nonlocal local_t2p_l8493_792749389b_257
                                            with _roots.heap.statement_context:
                                                value_297 = local_t2p_l8494_1c2dde83e2_272.get()
                                                _stmt_stack[-1].append(value_297)
                                                if value_297 is None:
                                                    raise PortableFault(1, None)
                                                value_298 = value_297.get()
                                                _stmt_stack[-1].append(value_298)
                                                value_299 = (value_298._fields[5].get() if value_298._addressed & (1 << 5) else value_298._fields[5])
                                                value_300 = value_299
                                                if value_299:
                                                    value_301 = local_t2p_l8490_b78b9d8c3f_244.get()
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = local_t2p_l8494_1c2dde83e2_272.get()
                                                    _stmt_stack[-1].append(value_302)
                                                    if value_302 is None:
                                                        raise PortableFault(1, None)
                                                    value_303 = value_302.get()
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = (value_303._fields[0].get() if value_303._addressed & (1 << 0) else value_303._fields[0])
                                                    if value_301 is None:
                                                        raise PortableFault(1, None)
                                                    value_305 = value_301.invoke(value_304)
                                                    value_306 = value_305
                                                    if not value_305:
                                                        value_307 = local_t2p_l8494_1c2dde83e2_272.get()
                                                        _stmt_stack[-1].append(value_307)
                                                        if value_307 is None:
                                                            raise PortableFault(1, None)
                                                        value_308 = value_307.get()
                                                        _stmt_stack[-1].append(value_308)
                                                        value_309 = (value_308._fields[0].get() if value_308._addressed & (1 << 0) else value_308._fields[0])
                                                        value_310 = value_309 == "event"
                                                        value_306 = value_310
                                                    value_300 = value_306
                                                if value_300:
                                                    with _roots.heap.statement_context:
                                                        value_311 = None
                                                        try:
                                                            value_313 = local_t2p_l8495_4a49b95622_277.get()
                                                            _stmt_stack[-1].append(value_313)
                                                            if value_313 is None:
                                                                raise PortableFault(1, None)
                                                            value_314 = value_313.get()
                                                            _stmt_stack[-1].append(value_314)
                                                            value_312 = value_314
                                                        except PortableFault as value_315:
                                                            value_311 = value_315
                                                            value_312 = None
                                                        value_316 = local_t2p_l8494_1c2dde83e2_272.get()
                                                        _stmt_stack[-1].append(value_316)
                                                        if value_316 is None:
                                                            raise PortableFault(1, None)
                                                        value_317 = value_316.get()
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = (value_317._fields[8].get() if value_317._addressed & (1 << 8) else value_317._fields[8])
                                                        value_319 = _Cell(value_318)
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = local_t2p_l8494_1c2dde83e2_272.get()
                                                        _stmt_stack[-1].append(value_320)
                                                        if value_320 is None:
                                                            raise PortableFault(1, None)
                                                        value_321 = value_320.get()
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = (value_321._fields[9].get() if value_321._addressed & (1 << 9) else value_321._fields[9])
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = local_t2p_l8494_1c2dde83e2_272.get()
                                                        _stmt_stack[-1].append(value_324)
                                                        if value_324 is None:
                                                            raise PortableFault(1, None)
                                                        value_325 = value_324.get()
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = (value_325._fields[10].get() if value_325._addressed & (1 << 10) else value_325._fields[10])
                                                        value_327 = _Cell(value_326)
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = _Cell(False)
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = _Cell(True)
                                                        _stmt_stack[-1].append(value_329)
                                                        value_330 = local_t2p_l8477_5a453b852b_7.get()
                                                        _stmt_stack[-1].append(value_330)
                                                        value_331 = _Cell(value_330)
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = local_t2p_l8483_46c639416f_60.get()
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _storage._copy_722c8d56560652(value_332, False)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = _Cell(value_333)
                                                        _stmt_stack[-1].append(value_334)
                                                        value_335 = local_t2p_l8491_9f5979bfe2_253.get()
                                                        _stmt_stack[-1].append(value_335)
                                                        value_336 = _Cell(value_335)
                                                        _stmt_stack[-1].append(value_336)
                                                        value_337 = local_t2p_l8494_1c2dde83e2_272.get()
                                                        _stmt_stack[-1].append(value_337)
                                                        value_338 = _Cell(value_337)
                                                        _stmt_stack[-1].append(value_338)
                                                        def value_339(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5, argument6, argument7):
                                                                return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                                            def clone():
                                                                value_340 = capture0.get()
                                                                value_341 = _Cell(value_340)
                                                                value_342 = capture1.get()
                                                                value_343 = _storage._copy_722c8d56560652(value_342, True)
                                                                value_344 = _Cell(value_343)
                                                                value_345 = capture2.get()
                                                                value_346 = value_345.clone() if value_345 is not None else None
                                                                value_347 = _Cell(value_346)
                                                                value_348 = capture3.get()
                                                                value_349 = _Cell(value_348)
                                                                return value_339(value_341, value_344, value_347, value_349)
                                                            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca), (state, capture0, capture1, capture2, capture3,))
                                                        value_350 = _roots.keep(value_339(value_331, value_334, value_336, value_338))
                                                        value_351 = _Cell(value_350)
                                                        _stmt_stack[-1].append(value_351)
                                                        value_352 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_319, value_323, value_327, value_328, value_329, value_351)
                                                        _stmt_stack[-1].append(value_352)
                                                        if value_311 is not None:
                                                            raise value_311
                                                        value_312._cell(2).value = _storage._store_722c8d56560652(value_312._cell(2).value, value_352)
                                                    with _roots.heap.statement_context:
                                                        value_353 = local_t2p_l8494_1c2dde83e2_272.get()
                                                        _stmt_stack[-1].append(value_353)
                                                        if value_353 is None:
                                                            raise PortableFault(1, None)
                                                        value_354 = value_353.get()
                                                        _stmt_stack[-1].append(value_354)
                                                        value_355 = (value_354._fields[13].get() if value_354._addressed & (1 << 13) else value_354._fields[13])
                                                        value_356 = value_355 != ""
                                                        if value_356:
                                                            with _roots.heap.statement_context:
                                                                value_357 = None
                                                                try:
                                                                    value_359 = local_t2p_l8495_4a49b95622_277.get()
                                                                    _stmt_stack[-1].append(value_359)
                                                                    if value_359 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_360 = value_359.get()
                                                                    _stmt_stack[-1].append(value_360)
                                                                    value_358 = value_360
                                                                except PortableFault as value_361:
                                                                    value_357 = value_361
                                                                    value_358 = None
                                                                value_362 = local_t2p_l8494_1c2dde83e2_272.get()
                                                                _stmt_stack[-1].append(value_362)
                                                                if value_362 is None:
                                                                    raise PortableFault(1, None)
                                                                value_363 = value_362.get()
                                                                _stmt_stack[-1].append(value_363)
                                                                value_364 = (value_363._fields[11].get() if value_363._addressed & (1 << 11) else value_363._fields[11])
                                                                value_365 = _Cell(value_364)
                                                                _stmt_stack[-1].append(value_365)
                                                                value_366 = local_t2p_l8494_1c2dde83e2_272.get()
                                                                _stmt_stack[-1].append(value_366)
                                                                if value_366 is None:
                                                                    raise PortableFault(1, None)
                                                                value_367 = value_366.get()
                                                                _stmt_stack[-1].append(value_367)
                                                                value_368 = (value_367._fields[12].get() if value_367._addressed & (1 << 12) else value_367._fields[12])
                                                                value_369 = _Cell(value_368)
                                                                _stmt_stack[-1].append(value_369)
                                                                value_370 = local_t2p_l8494_1c2dde83e2_272.get()
                                                                _stmt_stack[-1].append(value_370)
                                                                if value_370 is None:
                                                                    raise PortableFault(1, None)
                                                                value_371 = value_370.get()
                                                                _stmt_stack[-1].append(value_371)
                                                                value_372 = (value_371._fields[13].get() if value_371._addressed & (1 << 13) else value_371._fields[13])
                                                                value_373 = _Cell(value_372)
                                                                _stmt_stack[-1].append(value_373)
                                                                value_374 = _Cell(False)
                                                                _stmt_stack[-1].append(value_374)
                                                                value_375 = _Cell(True)
                                                                _stmt_stack[-1].append(value_375)
                                                                value_376 = local_t2p_l8482_11a6c53a9d_51.get()
                                                                _stmt_stack[-1].append(value_376)
                                                                value_377 = _Cell(value_376)
                                                                _stmt_stack[-1].append(value_377)
                                                                value_378 = local_t2p_l8491_9f5979bfe2_253.get()
                                                                _stmt_stack[-1].append(value_378)
                                                                value_379 = _Cell(value_378)
                                                                _stmt_stack[-1].append(value_379)
                                                                value_380 = local_t2p_l8494_1c2dde83e2_272.get()
                                                                _stmt_stack[-1].append(value_380)
                                                                value_381 = _Cell(value_380)
                                                                _stmt_stack[-1].append(value_381)
                                                                def value_382(capture0, capture1, capture2):
                                                                    def invoke(argument3, argument4, argument5, argument6):
                                                                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                    def clone():
                                                                        value_383 = capture0.get()
                                                                        value_384 = _Cell(value_383)
                                                                        value_385 = capture1.get()
                                                                        value_386 = value_385.clone() if value_385 is not None else None
                                                                        value_387 = _Cell(value_386)
                                                                        value_388 = capture2.get()
                                                                        value_389 = _Cell(value_388)
                                                                        return value_382(value_384, value_387, value_389)
                                                                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8), (state, capture0, capture1, capture2,))
                                                                value_390 = _roots.keep(value_382(value_377, value_379, value_381))
                                                                value_391 = _Cell(value_390)
                                                                _stmt_stack[-1].append(value_391)
                                                                value_392 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_365, value_369, value_373, value_374, value_375, value_391)
                                                                _stmt_stack[-1].append(value_392)
                                                                if value_357 is not None:
                                                                    raise value_357
                                                                value_358._cell(3).value = _storage._store_722c8d56560652(value_358._cell(3).value, value_392)
                                                        else:
                                                            pass
                                                    try:
                                                        value_393 = None
                                                        try:
                                                            value_395 = local_t2p_l8495_4a49b95622_277.get()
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
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_296()
                                _stmt_stack.append([])
                                try:
                                    value_398 = local_t2p_l8482_11a6c53a9d_51.get()
                                    _stmt_stack[-1].append(value_398)
                                    if value_398 is None:
                                        raise PortableFault(1, None)
                                    value_399 = value_398.get()
                                    _stmt_stack[-1].append(value_399)
                                    value_400 = (value_399._fields[3].get() if value_399._addressed & (1 << 3) else value_399._fields[3])
                                    _stmt_stack[-1].append(value_400)
                                    if value_400 is None:
                                        raise PortableFault(1, None)
                                    value_401 = value_400.get()
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = local_t2p_l8495_4a49b95622_277.get()
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = value_401.capacity
                                    try:
                                        value_401.cells.append(_Cell(value_402))
                                        value_404 = len(value_401.cells)
                                        value_401.capacity = value_403 if value_404 <= value_403 else max(value_404, max(1, value_403 * 2))
                                        if value_401.capacity != value_403:
                                            value_401.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_405 = local_t2p_l8493_792749389b_257
                                value_406 = value_405 + 1.0
                                local_t2p_l8493_792749389b_257 = value_406
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_407 = local_t2p_l8483_46c639416f_60.get()
                        value_408 = _storage._copy_722c8d56560652(value_407, False)
                        value_409 = local_t2p_l8486_032807d4e6_89
                        value_410 = _storage._copy_722c8d56560652(value_409, False)
                        value_411 = local_t2p_l8485_293ddac7e4_78
                        value_412 = _storage._copy_722c8d56560652(value_411, False)
                        value_413 = local_t2p_l8484_8f9e1104d1_67
                        value_414 = local_t2p_l8478_ea71bd7024_14
                        value_415 = Type_t2p_rt_browser_window_ts_JsBrowserWindow_1c20f1bc15(value_408, value_410, value_412, value_414, value_413, 0.0, 0.0)
                        local_t2p_l8496_e4fd7108a5_415 = _roots.bind(_Cell(value_415))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_417 = _roots.keep(local_t2p_l8496_e4fd7108a5_415)
                    value_418 = value_417
                _roots.operands[0].append(value_418)
                return value_418
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd(state, local_t2p_l8497_69fd2baae8_0, local_t2p_l8498_069ae8e0df_1, local_t2p_l8499_6d9992c0ce_2) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd = True
    with state._heap.frame(state, (local_t2p_l8497_69fd2baae8_0, local_t2p_l8498_069ae8e0df_1, local_t2p_l8499_6d9992c0ce_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l8500_c64e0e8d25_12 = value_12
                _roots.scopes[-1].append(local_t2p_l8500_c64e0e8d25_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l8500_c64e0e8d25_12
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 != 7
                if value_16:
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l8499_6d9992c0ce_2.get()
                value_18 = "https://" + value_17
                local_t2p_l8501_dfa9de33a1_18 = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l8501_dfa9de33a1_18
                value_21 = value_20 + "/"
                local_t2p_l8502_f77a6a8610_21 = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_23 = [_Cell(item) for item in ("origin", "protocol", "host", "hostname", "port", "pathname", "search", "hash", "href",)]
                        value_24 = _Vector(value_23, 9)
                        local_t2p_l8503_1e5151020b_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l8503_1e5151020b_24)
                    value_27 = value_26
                local_t2p_l8504_e3f12fe961_27 = value_27
                _roots.scopes[-1].append(local_t2p_l8504_e3f12fe961_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_29 = local_t2p_l8501_dfa9de33a1_18
                        value_30 = _Cell(value_29)
                        value_31 = _Cell("https:")
                        value_32 = local_t2p_l8499_6d9992c0ce_2.get()
                        value_33 = _Cell(value_32)
                        value_34 = local_t2p_l8499_6d9992c0ce_2.get()
                        value_35 = _Cell(value_34)
                        value_36 = _Cell("")
                        value_37 = _Cell("/")
                        value_38 = _Cell("")
                        value_39 = _Cell("")
                        value_40 = local_t2p_l8502_f77a6a8610_21
                        value_41 = _Cell(value_40)
                        value_42 = _Vector([value_30, value_31, value_33, value_35, value_36, value_37, value_38, value_39, value_41], 9)
                        local_t2p_l8505_c0f3a140a8_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l8505_c0f3a140a8_42)
                    value_45 = value_44
                local_t2p_l8506_c640f37467_45 = value_45
                _roots.scopes[-1].append(local_t2p_l8506_c640f37467_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                def value_47():
                    def invoke():
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678(state)
                    def clone():
                        return value_47()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678), (state, ))
                value_48 = _roots.keep(value_47())
                local_t2p_l8507_8dad477b2d_48 = value_48
                _roots.scopes[-1].append(local_t2p_l8507_8dad477b2d_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l8508_e874088eb5_49 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_51 = local_t2p_l8508_e874088eb5_49
                            value_52 = local_t2p_l8504_e3f12fe961_27
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            value_54 = len(value_53.cells)
                            value_55 = int(value_54) & ((1 << 64) - 1)
                            value_56 = float(value_55)
                            value_57 = value_51 < value_56
                            value_58 = value_57
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_58:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_59 = local_t2p_l8504_e3f12fe961_27
                                    if value_59 is None:
                                        raise PortableFault(1, None)
                                    value_60 = value_59.get()
                                    value_61 = local_t2p_l8508_e874088eb5_49
                                    value_62 = value_61
                                    if math.isnan(value_62):
                                        value_62 = 0
                                    elif math.isinf(value_62):
                                        value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                    else:
                                        value_62 = int(value_62)
                                    value_63 = int(value_62) & ((1 << 64) - 1)
                                    if value_63 < 0 or value_63 >= len(value_60.cells):
                                        raise PortableFault(1, None)
                                    value_64 = value_60.cells[value_63].get()
                                    local_t2p_l8509_63115b81af_64 = value_64
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_66 = local_t2p_l8506_c640f37467_45
                                    if value_66 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_66.get()
                                    value_68 = local_t2p_l8508_e874088eb5_49
                                    value_69 = value_68
                                    if math.isnan(value_69):
                                        value_69 = 0
                                    elif math.isinf(value_69):
                                        value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                    else:
                                        value_69 = int(value_69)
                                    value_70 = int(value_69) & ((1 << 64) - 1)
                                    if value_70 < 0 or value_70 >= len(value_67.cells):
                                        raise PortableFault(1, None)
                                    value_71 = value_67.cells[value_70].get()
                                    local_t2p_l8510_85b798d5ea_71 = value_71
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l8509_63115b81af_64
                                    value_74 = "get " + value_73
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = local_t2p_l8509_63115b81af_64
                                    value_78 = "function get " + value_77
                                    value_79 = value_78 + "() { [native code] }"
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(False)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(True)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l8500_c64e0e8d25_12
                                    value_84 = _storage._copy_722c8d56560652(value_83, False)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = local_t2p_l8510_85b798d5ea_71
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    def value_88(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_89 = capture0.get()
                                            value_90 = _storage._copy_722c8d56560652(value_89, True)
                                            value_91 = _Cell(value_90)
                                            value_92 = capture1.get()
                                            value_93 = _Cell(value_92)
                                            return value_88(value_91, value_93)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018), (state, capture0, capture1,))
                                    value_94 = _roots.keep(value_88(value_85, value_87))
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_75, value_76, value_80, value_81, value_82, value_95)
                                    _stmt_stack[-1].append(value_96)
                                    local_t2p_l8511_8ad6b59d84_96 = value_96
                                    _roots.scopes[-1].append(local_t2p_l8511_8ad6b59d84_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l8509_63115b81af_64
                                    value_99 = value_98 == "origin"
                                    if value_99:
                                        value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_101)
                                        value_100 = value_101
                                    else:
                                        value_102 = local_t2p_l8509_63115b81af_64
                                        value_103 = "set " + value_102
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = local_t2p_l8509_63115b81af_64
                                        value_107 = "function set " + value_106
                                        value_108 = value_107 + "() { [native code] }"
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(False)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(True)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = local_t2p_l8507_8dad477b2d_48
                                        value_113 = _Cell(value_112)
                                        _stmt_stack[-1].append(value_113)
                                        def value_114(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_115 = capture0.get()
                                                value_116 = value_115.clone() if value_115 is not None else None
                                                value_117 = _Cell(value_116)
                                                return value_114(value_117)
                                            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0), (state, capture0,))
                                        value_118 = _roots.keep(value_114(value_113))
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_104, value_105, value_109, value_110, value_111, value_119)
                                        _stmt_stack[-1].append(value_120)
                                        value_100 = value_120
                                    local_t2p_l8512_57186ca334_120 = value_100
                                    _roots.scopes[-1].append(local_t2p_l8512_57186ca334_120)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l8500_c64e0e8d25_12
                                    if value_122.tag != 7:
                                        raise PortableFault(1, None)
                                    value_123 = value_122._read(0)
                                    _stmt_stack[-1].append(value_123)
                                    if value_123 is None:
                                        raise PortableFault(1, None)
                                    value_124 = value_123.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = (value_124._fields[3].get() if value_124._addressed & (1 << 3) else value_124._fields[3])
                                    _stmt_stack[-1].append(value_125)
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    _stmt_stack[-1].append(value_126)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_127 = local_t2p_l8509_63115b81af_64
                                            value_128 = _Cell(value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                            _stmt_stack[-1].append(value_130)
                                            value_131 = local_t2p_l8511_8ad6b59d84_96
                                            value_132 = _storage._copy_722c8d56560652(value_131, False)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = local_t2p_l8512_57186ca334_120
                                            value_134 = _storage._copy_722c8d56560652(value_133, False)
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_129, value_130, value_132, value_134, True, True, False, False, ""))
                                            local_t2p_l8513_26d811b98c_135 = _roots.bind(_Cell(value_135))
                                        value_137 = _roots.keep(local_t2p_l8513_26d811b98c_135)
                                        value_138 = value_137
                                    value_139 = value_126.capacity
                                    try:
                                        value_126.cells.append(_Cell(value_138))
                                        value_140 = len(value_126.cells)
                                        value_126.capacity = value_139 if value_140 <= value_139 else max(value_140, max(1, value_139 * 2))
                                        if value_126.capacity != value_139:
                                            value_126.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_141 = local_t2p_l8508_e874088eb5_49
                                value_142 = value_141 + 1.0
                                local_t2p_l8508_e874088eb5_49 = value_142
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_143 = local_t2p_l8500_c64e0e8d25_12
                if value_143.tag != 7:
                    raise PortableFault(1, None)
                value_144 = value_143._read(0)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("toString")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("toString")
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(0.0)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell("function toString() { [native code] }")
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(False)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(True)
                _stmt_stack[-1].append(value_151)
                value_152 = local_t2p_l8500_c64e0e8d25_12
                value_153 = _storage._copy_722c8d56560652(value_152, False)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = local_t2p_l8502_f77a6a8610_21
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                def value_157(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_158 = capture0.get()
                        value_159 = _storage._copy_722c8d56560652(value_158, True)
                        value_160 = _Cell(value_159)
                        value_161 = capture1.get()
                        value_162 = _Cell(value_161)
                        return value_157(value_160, value_162)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8), (state, capture0, capture1,))
                value_163 = _roots.keep(value_157(value_154, value_156))
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_147, value_148, value_149, value_150, value_151, value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(True)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(False)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(False)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_145, value_146, value_166, value_167, value_168, value_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = local_t2p_l8500_c64e0e8d25_12
                value_172 = _storage._copy_722c8d56560652(value_171, False)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = local_t2p_l8507_8dad477b2d_48
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                def value_176(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_177 = capture0.get()
                        value_178 = _storage._copy_722c8d56560652(value_177, True)
                        value_179 = _Cell(value_178)
                        value_180 = capture1.get()
                        value_181 = value_180.clone() if value_180 is not None else None
                        value_182 = _Cell(value_181)
                        return value_176(value_179, value_182)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4), (state, capture0, capture1,))
                value_183 = _roots.keep(value_176(value_173, value_175))
                local_t2p_l8514_e98cad5c3a_183 = value_183
                _roots.scopes[-1].append(local_t2p_l8514_e98cad5c3a_183)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_185 = local_t2p_l8514_e98cad5c3a_183
                value_186 = local_t2p_l8497_69fd2baae8_0.get()
                _stmt_stack[-1].append(value_186)
                if value_186 is None:
                    raise PortableFault(1, None)
                value_187 = value_186.get()
                _stmt_stack[-1].append(value_187)
                value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                _stmt_stack[-1].append(value_188)
                value_189 = _storage._copy_722c8d56560652(value_188, False)
                _stmt_stack[-1].append(value_189)
                if value_185 is None:
                    raise PortableFault(1, None)
                value_190 = value_185.invoke(value_189, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_191 = local_t2p_l8514_e98cad5c3a_183
                value_192 = local_t2p_l8498_069ae8e0df_1.get()
                _stmt_stack[-1].append(value_192)
                value_193 = _storage._copy_722c8d56560652(value_192, False)
                _stmt_stack[-1].append(value_193)
                if value_191 is None:
                    raise PortableFault(1, None)
                value_194 = value_191.invoke(value_193, False)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119 = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119(state, local_t2p_l8515_295a7febc7_0) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119, unit_3e8550d7330a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119 = True
    with state._heap.frame(state, (local_t2p_l8515_295a7febc7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l8515_295a7febc7_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                local_t2p_l8516_f76a11b875_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8516_f76a11b875_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: viewport needs a window")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l8515_295a7febc7_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                value_17 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_949597646e(state)
                if value_12 is not None:
                    raise value_12
                value_13._cell(5).value = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = None
                try:
                    value_20 = local_t2p_l8515_295a7febc7_0.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                value_23 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_f498351c50(state)
                if value_18 is not None:
                    raise value_18
                value_19._cell(6).value = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("Window.global")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l8517_8d919aa13b_25 = _roots.bind(_Cell(value_25))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8518_de75b18ee6_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_28 = local_t2p_l8518_de75b18ee6_26
                            value_29 = local_t2p_l8516_f76a11b875_5.get()
                            if value_29.tag != 7:
                                raise PortableFault(1, None)
                            value_30 = value_29._read(0)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_28 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_39 = local_t2p_l8516_f76a11b875_5.get()
                                    if value_39.tag != 7:
                                        raise PortableFault(1, None)
                                    value_40 = value_39._read(0)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    value_44 = local_t2p_l8518_de75b18ee6_26
                                    value_45 = value_44
                                    if math.isnan(value_45):
                                        value_45 = 0
                                    elif math.isinf(value_45):
                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                    else:
                                        value_45 = int(value_45)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    if value_46 < 0 or value_46 >= len(value_43.cells):
                                        raise PortableFault(1, None)
                                    value_47 = value_43.cells[value_46].get()
                                    local_t2p_l8519_1755817b11_47 = _roots.bind(_Cell(value_47))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l8519_1755817b11_47.get()
                                    _stmt_stack[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _storage._read_tag_722c8d56560652(value_51, _roots.operands[-1])
                                    value_53 = value_52 != 4
                                    if value_53:
                                        def value_54():
                                            nonlocal local_t2p_l8518_de75b18ee6_26
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_54()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_55 = local_t2p_l8519_1755817b11_47.get()
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                    if value_57.tag != 4:
                                        raise PortableFault(1, None)
                                    value_58 = value_57._read(0)
                                    local_t2p_l8520_639fde0238_58 = value_58
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l8520_639fde0238_58
                                    value_61 = value_60 != "innerWidth"
                                    value_62 = value_61
                                    if value_61:
                                        value_63 = local_t2p_l8520_639fde0238_58
                                        value_64 = value_63 != "innerHeight"
                                        value_62 = value_64
                                    value_65 = value_62
                                    if value_62:
                                        value_66 = local_t2p_l8520_639fde0238_58
                                        value_67 = value_66 != "devicePixelRatio"
                                        value_65 = value_67
                                    if value_65:
                                        def value_68():
                                            nonlocal local_t2p_l8518_de75b18ee6_26, local_t2p_l8520_639fde0238_58
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_68()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l8521_b842bf64ef_68 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_70 = local_t2p_l8521_b842bf64ef_68
                                                value_71 = local_t2p_l8517_8d919aa13b_25.get()
                                                if value_71 is None:
                                                    raise PortableFault(1, None)
                                                value_72 = value_71.get()
                                                value_73 = len(value_72.cells)
                                                value_74 = int(value_73) & ((1 << 64) - 1)
                                                value_75 = float(value_74)
                                                value_76 = value_70 < value_75
                                                value_77 = value_76
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_77:
                                                break
                                            try:
                                                def value_78():
                                                    nonlocal local_t2p_l8518_de75b18ee6_26, local_t2p_l8520_639fde0238_58, local_t2p_l8521_b842bf64ef_68
                                                    with _roots.heap.statement_context:
                                                        value_79 = local_t2p_l8517_8d919aa13b_25.get()
                                                        _stmt_stack[-1].append(value_79)
                                                        if value_79 is None:
                                                            raise PortableFault(1, None)
                                                        value_80 = value_79.get()
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = local_t2p_l8521_b842bf64ef_68
                                                        value_82 = value_81
                                                        if math.isnan(value_82):
                                                            value_82 = 0
                                                        elif math.isinf(value_82):
                                                            value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                                        else:
                                                            value_82 = int(value_82)
                                                        value_83 = int(value_82) & ((1 << 64) - 1)
                                                        if value_83 < 0 or value_83 >= len(value_80.cells):
                                                            raise PortableFault(1, None)
                                                        value_84 = value_80.cells[value_83].get()
                                                        _stmt_stack[-1].append(value_84)
                                                        if value_84 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_84.get()
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                                                        value_87 = local_t2p_l8520_639fde0238_58
                                                        value_88 = value_86 == value_87
                                                        if value_88:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_89 = local_t2p_l8517_8d919aa13b_25.get()
                                                                    if value_89 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_90 = value_89.get()
                                                                    value_91 = local_t2p_l8521_b842bf64ef_68
                                                                    value_92 = value_91
                                                                    if math.isnan(value_92):
                                                                        value_92 = 0
                                                                    elif math.isinf(value_92):
                                                                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                                                    else:
                                                                        value_92 = int(value_92)
                                                                    value_93 = int(value_92) & ((1 << 64) - 1)
                                                                    if value_93 < 0 or value_93 >= len(value_90.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_94 = value_90.cells[value_93].get()
                                                                    local_t2p_l8522_6bbd202470_94 = value_94
                                                                    _roots.scopes[-1].append(local_t2p_l8522_6bbd202470_94)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_96 = None
                                                                    try:
                                                                        value_98 = local_t2p_l8519_1755817b11_47.get()
                                                                        _stmt_stack[-1].append(value_98)
                                                                        if value_98 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_99 = value_98.get()
                                                                        _stmt_stack[-1].append(value_99)
                                                                        value_97 = value_99
                                                                    except PortableFault as value_100:
                                                                        value_96 = value_100
                                                                        value_97 = None
                                                                    value_101 = local_t2p_l8522_6bbd202470_94
                                                                    if value_101 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_102 = value_101.get()
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = (value_102._fields[8].get() if value_102._addressed & (1 << 8) else value_102._fields[8])
                                                                    value_104 = _Cell(value_103)
                                                                    _stmt_stack[-1].append(value_104)
                                                                    value_105 = local_t2p_l8522_6bbd202470_94
                                                                    if value_105 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_106 = value_105.get()
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = (value_106._fields[9].get() if value_106._addressed & (1 << 9) else value_106._fields[9])
                                                                    value_108 = _Cell(value_107)
                                                                    _stmt_stack[-1].append(value_108)
                                                                    value_109 = local_t2p_l8522_6bbd202470_94
                                                                    if value_109 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_110 = value_109.get()
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = (value_110._fields[10].get() if value_110._addressed & (1 << 10) else value_110._fields[10])
                                                                    value_112 = _Cell(value_111)
                                                                    _stmt_stack[-1].append(value_112)
                                                                    value_113 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_113)
                                                                    value_114 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = local_t2p_l8515_295a7febc7_0.get()
                                                                    _stmt_stack[-1].append(value_115)
                                                                    value_116 = _Cell(value_115)
                                                                    _stmt_stack[-1].append(value_116)
                                                                    value_117 = local_t2p_l8516_f76a11b875_5.get()
                                                                    _stmt_stack[-1].append(value_117)
                                                                    value_118 = _storage._copy_722c8d56560652(value_117, False)
                                                                    _stmt_stack[-1].append(value_118)
                                                                    value_119 = _Cell(value_118)
                                                                    _stmt_stack[-1].append(value_119)
                                                                    value_120 = local_t2p_l8520_639fde0238_58
                                                                    value_121 = _Cell(value_120)
                                                                    _stmt_stack[-1].append(value_121)
                                                                    def value_122(capture0, capture1, capture2):
                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                        def clone():
                                                                            value_123 = capture0.get()
                                                                            value_124 = _Cell(value_123)
                                                                            value_125 = capture1.get()
                                                                            value_126 = _storage._copy_722c8d56560652(value_125, True)
                                                                            value_127 = _Cell(value_126)
                                                                            value_128 = capture2.get()
                                                                            value_129 = _Cell(value_128)
                                                                            return value_122(value_124, value_127, value_129)
                                                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed), (state, capture0, capture1, capture2,))
                                                                    value_130 = _roots.keep(value_122(value_116, value_119, value_121))
                                                                    value_131 = _Cell(value_130)
                                                                    _stmt_stack[-1].append(value_131)
                                                                    value_132 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_104, value_108, value_112, value_113, value_114, value_131)
                                                                    _stmt_stack[-1].append(value_132)
                                                                    if value_96 is not None:
                                                                        raise value_96
                                                                    value_97._cell(2).value = _storage._store_722c8d56560652(value_97._cell(2).value, value_132)
                                                                with _roots.heap.statement_context:
                                                                    value_133 = None
                                                                    try:
                                                                        value_135 = local_t2p_l8519_1755817b11_47.get()
                                                                        _stmt_stack[-1].append(value_135)
                                                                        if value_135 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_136 = value_135.get()
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_134 = value_136
                                                                    except PortableFault as value_137:
                                                                        value_133 = value_137
                                                                        value_134 = None
                                                                    value_138 = local_t2p_l8522_6bbd202470_94
                                                                    if value_138 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_139 = value_138.get()
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = (value_139._fields[11].get() if value_139._addressed & (1 << 11) else value_139._fields[11])
                                                                    value_141 = _Cell(value_140)
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = local_t2p_l8522_6bbd202470_94
                                                                    if value_142 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_143 = value_142.get()
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_144 = (value_143._fields[12].get() if value_143._addressed & (1 << 12) else value_143._fields[12])
                                                                    value_145 = _Cell(value_144)
                                                                    _stmt_stack[-1].append(value_145)
                                                                    value_146 = local_t2p_l8522_6bbd202470_94
                                                                    if value_146 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_147 = value_146.get()
                                                                    _stmt_stack[-1].append(value_147)
                                                                    value_148 = (value_147._fields[13].get() if value_147._addressed & (1 << 13) else value_147._fields[13])
                                                                    value_149 = _Cell(value_148)
                                                                    _stmt_stack[-1].append(value_149)
                                                                    value_150 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_150)
                                                                    value_151 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_151)
                                                                    value_152 = local_t2p_l8516_f76a11b875_5.get()
                                                                    _stmt_stack[-1].append(value_152)
                                                                    value_153 = _storage._copy_722c8d56560652(value_152, False)
                                                                    _stmt_stack[-1].append(value_153)
                                                                    value_154 = _Cell(value_153)
                                                                    _stmt_stack[-1].append(value_154)
                                                                    value_155 = local_t2p_l8520_639fde0238_58
                                                                    value_156 = _Cell(value_155)
                                                                    _stmt_stack[-1].append(value_156)
                                                                    def value_157(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_158 = capture0.get()
                                                                            value_159 = _storage._copy_722c8d56560652(value_158, True)
                                                                            value_160 = _Cell(value_159)
                                                                            value_161 = capture1.get()
                                                                            value_162 = _Cell(value_161)
                                                                            return value_157(value_160, value_162)
                                                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37), (state, capture0, capture1,))
                                                                    value_163 = _roots.keep(value_157(value_154, value_156))
                                                                    value_164 = _Cell(value_163)
                                                                    _stmt_stack[-1].append(value_164)
                                                                    value_165 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_141, value_145, value_149, value_150, value_151, value_164)
                                                                    _stmt_stack[-1].append(value_165)
                                                                    if value_133 is not None:
                                                                        raise value_133
                                                                    value_134._cell(3).value = _storage._store_722c8d56560652(value_134._cell(3).value, value_165)
                                                                try:
                                                                    value_166 = None
                                                                    try:
                                                                        value_168 = local_t2p_l8519_1755817b11_47.get()
                                                                        if value_168 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_169 = value_168.get()
                                                                        value_167 = value_169
                                                                    except PortableFault as value_170:
                                                                        value_166 = value_170
                                                                        value_167 = None
                                                                    if value_166 is not None:
                                                                        raise value_166
                                                                    value_167._cell(8).value = ""
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                        else:
                                                            pass
                                                value_78()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_171():
                                                    nonlocal local_t2p_l8518_de75b18ee6_26, local_t2p_l8520_639fde0238_58, local_t2p_l8521_b842bf64ef_68
                                                    try:
                                                        value_172 = local_t2p_l8521_b842bf64ef_68
                                                        value_173 = value_172 + 1.0
                                                        local_t2p_l8521_b842bf64ef_68 = value_173
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_171()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_174 = local_t2p_l8518_de75b18ee6_26
                                value_175 = value_174 + 1.0
                                local_t2p_l8518_de75b18ee6_26 = value_175
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a(state, local_t2p_l8523_dfc41cbc03_0, local_t2p_l8524_34d2833a1b_1, local_t2p_l8525_cb8b8b7b20_2) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a, unit_51fda80c043a, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a = True
    with state._heap.frame(state, (local_t2p_l8523_dfc41cbc03_0, local_t2p_l8524_34d2833a1b_1, local_t2p_l8525_cb8b8b7b20_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l8523_dfc41cbc03_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                local_t2p_l8526_d1b257e8cf_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8524_34d2833a1b_1.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_12, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("VisualViewport.prototype")
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Cell("onresize")
                        value_19 = _Cell("onscroll")
                        value_20 = _Cell("onscrollend")
                        value_21 = _Vector([value_18, value_19, value_20], 3)
                        local_t2p_l8527_a31d3d5c56_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l8527_a31d3d5c56_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_16, value_17, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l8528_e1ec2b8bc4_26 = value_26
                _roots.scopes[-1].append(local_t2p_l8528_e1ec2b8bc4_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l8528_e1ec2b8bc4_26
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("VisualViewport")
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = _Vector([], 0)
                        local_t2p_l8529_592c5d5770_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l8529_592c5d5770_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_30, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l8530_fdd5bf1bba_37 = value_37
                _roots.scopes[-1].append(local_t2p_l8530_fdd5bf1bba_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = _Cell("VisualViewport")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_41()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_44()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22), (state, ))
                value_45 = _roots.keep(value_44())
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("function VisualViewport() { [native code] }")
                _stmt_stack[-1].append(value_47)
                value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_39, value_40, value_43, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l8531_d4bf2c92f6_48 = _roots.bind(_Cell(value_48))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l8526_d1b257e8cf_7.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._read_tag_722c8d56560652(value_50, _roots.operands[-1])
                value_52 = value_51 != 7
                value_53 = value_52
                if not value_52:
                    value_54 = local_t2p_l8531_d4bf2c92f6_48.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                    value_56 = value_55 != 7
                    value_53 = value_56
                value_57 = value_53
                if not value_53:
                    value_58 = local_t2p_l8528_e1ec2b8bc4_26
                    value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                    value_60 = value_59 != 7
                    value_57 = value_60
                value_61 = value_57
                if not value_57:
                    value_62 = local_t2p_l8530_fdd5bf1bba_37
                    value_63 = _storage._read_tag_722c8d56560652(value_62, _roots.operands[-1])
                    value_64 = value_63 != 7
                    value_61 = value_64
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_65 = _Cell("t2p: visual viewport requires its document realm")
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_65)
                        _stmt_stack[-1].append(value_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l8532_cb25bd3552_68 = value_68
                _roots.scopes[-1].append(local_t2p_l8532_cb25bd3552_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l8528_e1ec2b8bc4_26
                value_71 = _storage._copy_722c8d56560652(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    try:
                        value_73 = local_t2p_l8532_cb25bd3552_68
                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                        value_75 = _Cell(value_74)
                        value_76 = _Vector([value_75], 1)
                        local_t2p_l8533_398584875b_76 = _roots.bind(_Cell(value_76))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = _roots.keep(local_t2p_l8533_398584875b_76)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_72, value_80)
                _stmt_stack[-1].append(value_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l8530_fdd5bf1bba_37
                value_83 = _storage._copy_722c8d56560652(value_82, False)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                with _roots.heap.scope_context:
                    try:
                        value_85 = local_t2p_l8532_cb25bd3552_68
                        value_86 = _storage._copy_722c8d56560652(value_85, False)
                        value_87 = _Cell(value_86)
                        value_88 = _Vector([value_87], 1)
                        local_t2p_l8534_4e021badc9_88 = _roots.bind(_Cell(value_88))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = _roots.keep(local_t2p_l8534_4e021badc9_88)
                    value_91 = value_90
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_84, value_92)
                _stmt_stack[-1].append(value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l8528_e1ec2b8bc4_26
                if value_94.tag != 7:
                    raise PortableFault(1, None)
                value_95 = value_94._read(0)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l8532_cb25bd3552_68
                value_98 = _storage._copy_722c8d56560652(value_97, False)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("VisualViewport")
                _stmt_stack[-1].append(value_100)
                value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(False)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(False)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(True)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_96, value_99, value_102, value_103, value_104, value_105)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_107 = local_t2p_l8528_e1ec2b8bc4_26
                if value_107.tag != 7:
                    raise PortableFault(1, None)
                value_108 = value_107._read(0)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell("constructor")
                _stmt_stack[-1].append(value_110)
                value_111 = local_t2p_l8531_d4bf2c92f6_48.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _storage._copy_722c8d56560652(value_111, False)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(False)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(True)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(True)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_109, value_110, value_113, value_114, value_115, value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l8531_d4bf2c92f6_48.get()
                _stmt_stack[-1].append(value_118)
                if value_118.tag != 7:
                    raise PortableFault(1, None)
                value_119 = value_118._read(0)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("prototype")
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l8528_e1ec2b8bc4_26
                value_123 = _storage._copy_722c8d56560652(value_122, False)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(False)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(False)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(False)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_120, value_121, value_124, value_125, value_126, value_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_129 = None
                try:
                    value_131 = local_t2p_l8530_fdd5bf1bba_37
                    if value_131.tag != 7:
                        raise PortableFault(1, None)
                    value_132 = value_131._read(0)
                    if value_132 is None:
                        raise PortableFault(1, None)
                    value_133 = value_132.get()
                    value_130 = value_133
                except PortableFault as value_134:
                    value_129 = value_134
                    value_130 = None
                if value_129 is not None:
                    raise value_129
                value_130._cell(10).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = local_t2p_l8524_34d2833a1b_1.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l8530_fdd5bf1bba_37
                value_138 = _storage._copy_722c8d56560652(value_137, False)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_136, value_139)
                _stmt_stack[-1].append(value_140)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_141 = local_t2p_l8525_cb8b8b7b20_2.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _storage._copy_722c8d56560652(value_141, False)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                def value_144(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6(state, capture0, _Cell(argument1))
                    def clone():
                        value_145 = capture0.get()
                        value_146 = _storage._copy_722c8d56560652(value_145, True)
                        value_147 = _Cell(value_146)
                        return value_144(value_147)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6), (state, capture0,))
                value_148 = _roots.keep(value_144(value_143))
                local_t2p_l8535_d87360946a_148 = value_148
                _roots.scopes[-1].append(local_t2p_l8535_d87360946a_148)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_150 = [_Cell(item) for item in ("width", "height", "pageLeft", "pageTop", "offsetLeft", "offsetTop", "scale",)]
                        value_151 = _Vector(value_150, 7)
                        local_t2p_l8536_934b69e37e_151 = _roots.bind(_Cell(value_151))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_153 = _roots.keep(local_t2p_l8536_934b69e37e_151)
                    value_154 = value_153
                local_t2p_l8537_3d3a7acf51_154 = value_154
                _roots.scopes[-1].append(local_t2p_l8537_3d3a7acf51_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l8538_37de640bc0_155 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_157 = local_t2p_l8538_37de640bc0_155
                            value_158 = local_t2p_l8537_3d3a7acf51_154
                            if value_158 is None:
                                raise PortableFault(1, None)
                            value_159 = value_158.get()
                            value_160 = len(value_159.cells)
                            value_161 = int(value_160) & ((1 << 64) - 1)
                            value_162 = float(value_161)
                            value_163 = value_157 < value_162
                            value_164 = value_163
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_164:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_165 = local_t2p_l8537_3d3a7acf51_154
                                    if value_165 is None:
                                        raise PortableFault(1, None)
                                    value_166 = value_165.get()
                                    value_167 = local_t2p_l8538_37de640bc0_155
                                    value_168 = value_167
                                    if math.isnan(value_168):
                                        value_168 = 0
                                    elif math.isinf(value_168):
                                        value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                                    else:
                                        value_168 = int(value_168)
                                    value_169 = int(value_168) & ((1 << 64) - 1)
                                    if value_169 < 0 or value_169 >= len(value_166.cells):
                                        raise PortableFault(1, None)
                                    value_170 = value_166.cells[value_169].get()
                                    local_t2p_l8539_9b22c7a542_170 = value_170
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_172 = local_t2p_l8539_9b22c7a542_170
                                    value_173 = "get " + value_172
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = local_t2p_l8539_9b22c7a542_170
                                    value_177 = "function get " + value_176
                                    value_178 = value_177 + "() { [native code] }"
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(False)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(True)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = local_t2p_l8523_dfc41cbc03_0.get()
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = local_t2p_l8530_fdd5bf1bba_37
                                    value_185 = _storage._copy_722c8d56560652(value_184, False)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = local_t2p_l8535_d87360946a_148
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = local_t2p_l8539_9b22c7a542_170
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    def value_191(capture0, capture1, capture2, capture3):
                                        def invoke(argument4, argument5, argument6, argument7):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                        def clone():
                                            value_192 = capture0.get()
                                            value_193 = _Cell(value_192)
                                            value_194 = capture1.get()
                                            value_195 = _storage._copy_722c8d56560652(value_194, True)
                                            value_196 = _Cell(value_195)
                                            value_197 = capture2.get()
                                            value_198 = value_197.clone() if value_197 is not None else None
                                            value_199 = _Cell(value_198)
                                            value_200 = capture3.get()
                                            value_201 = _Cell(value_200)
                                            return value_191(value_193, value_196, value_199, value_201)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3), (state, capture0, capture1, capture2, capture3,))
                                    value_202 = _roots.keep(value_191(value_183, value_186, value_188, value_190))
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_174, value_175, value_179, value_180, value_181, value_203)
                                    _stmt_stack[-1].append(value_204)
                                    local_t2p_l8540_1ca609cbf3_204 = value_204
                                    _roots.scopes[-1].append(local_t2p_l8540_1ca609cbf3_204)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_206 = local_t2p_l8528_e1ec2b8bc4_26
                                    if value_206.tag != 7:
                                        raise PortableFault(1, None)
                                    value_207 = value_206._read(0)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = local_t2p_l8539_9b22c7a542_170
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = local_t2p_l8540_1ca609cbf3_204
                                    value_212 = _storage._copy_722c8d56560652(value_211, False)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(True)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_208, value_210, value_213, value_215, value_216)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_218 = local_t2p_l8538_37de640bc0_155
                                value_219 = value_218 + 1.0
                                local_t2p_l8538_37de640bc0_155 = value_219
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8541_8ae9e60167_219 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_221 = local_t2p_l8541_8ae9e60167_219
                            value_222 = local_t2p_l8526_d1b257e8cf_7.get()
                            if value_222.tag != 7:
                                raise PortableFault(1, None)
                            value_223 = value_222._read(0)
                            if value_223 is None:
                                raise PortableFault(1, None)
                            value_224 = value_223.get()
                            value_225 = (value_224._fields[3].get() if value_224._addressed & (1 << 3) else value_224._fields[3])
                            if value_225 is None:
                                raise PortableFault(1, None)
                            value_226 = value_225.get()
                            value_227 = len(value_226.cells)
                            value_228 = int(value_227) & ((1 << 64) - 1)
                            value_229 = float(value_228)
                            value_230 = value_221 < value_229
                            value_231 = value_230
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_231:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_232 = local_t2p_l8526_d1b257e8cf_7.get()
                                    if value_232.tag != 7:
                                        raise PortableFault(1, None)
                                    value_233 = value_232._read(0)
                                    if value_233 is None:
                                        raise PortableFault(1, None)
                                    value_234 = value_233.get()
                                    value_235 = (value_234._fields[3].get() if value_234._addressed & (1 << 3) else value_234._fields[3])
                                    if value_235 is None:
                                        raise PortableFault(1, None)
                                    value_236 = value_235.get()
                                    value_237 = local_t2p_l8541_8ae9e60167_219
                                    value_238 = value_237
                                    if math.isnan(value_238):
                                        value_238 = 0
                                    elif math.isinf(value_238):
                                        value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
                                    else:
                                        value_238 = int(value_238)
                                    value_239 = int(value_238) & ((1 << 64) - 1)
                                    if value_239 < 0 or value_239 >= len(value_236.cells):
                                        raise PortableFault(1, None)
                                    value_240 = value_236.cells[value_239].get()
                                    local_t2p_l8542_54f35f6e6c_240 = _roots.bind(_Cell(value_240))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_242 = local_t2p_l8542_54f35f6e6c_240.get()
                                    _stmt_stack[-1].append(value_242)
                                    if value_242 is None:
                                        raise PortableFault(1, None)
                                    value_243 = value_242.get()
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = (value_243._fields[0].get() if value_243._addressed & (1 << 0) else value_243._fields[0])
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _storage._read_tag_722c8d56560652(value_244, _roots.operands[-1])
                                    value_246 = value_245 != 4
                                    if value_246:
                                        def value_247():
                                            nonlocal local_t2p_l8541_8ae9e60167_219
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_247()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_248 = local_t2p_l8542_54f35f6e6c_240.get()
                                    if value_248 is None:
                                        raise PortableFault(1, None)
                                    value_249 = value_248.get()
                                    value_250 = (value_249._fields[0].get() if value_249._addressed & (1 << 0) else value_249._fields[0])
                                    if value_250.tag != 4:
                                        raise PortableFault(1, None)
                                    value_251 = value_250._read(0)
                                    local_t2p_l8543_2d45bc8b64_251 = value_251
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_253 = local_t2p_l8543_2d45bc8b64_251
                                    value_254 = value_253 == "VisualViewport"
                                    if value_254:
                                        def value_255():
                                            nonlocal local_t2p_l8541_8ae9e60167_219, local_t2p_l8543_2d45bc8b64_251
                                            try:
                                                value_256 = None
                                                try:
                                                    value_258 = local_t2p_l8542_54f35f6e6c_240.get()
                                                    if value_258 is None:
                                                        raise PortableFault(1, None)
                                                    value_259 = value_258.get()
                                                    value_257 = value_259
                                                except PortableFault as value_260:
                                                    value_256 = value_260
                                                    value_257 = None
                                                value_261 = local_t2p_l8531_d4bf2c92f6_48.get()
                                                value_262 = _storage._copy_722c8d56560652(value_261, False)
                                                if value_256 is not None:
                                                    raise value_256
                                                value_257._cell(1).value = _storage._store_722c8d56560652(value_257._cell(1).value, value_262)
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_263 = None
                                                try:
                                                    value_265 = local_t2p_l8542_54f35f6e6c_240.get()
                                                    if value_265 is None:
                                                        raise PortableFault(1, None)
                                                    value_266 = value_265.get()
                                                    value_264 = value_266
                                                except PortableFault as value_267:
                                                    value_263 = value_267
                                                    value_264 = None
                                                if value_263 is not None:
                                                    raise value_263
                                                value_264._cell(8).value = ""
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_255()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_268 = local_t2p_l8543_2d45bc8b64_251
                                    value_269 = value_268 == "scroll"
                                    value_270 = value_269
                                    if not value_269:
                                        value_271 = local_t2p_l8543_2d45bc8b64_251
                                        value_272 = value_271 == "scrollBy"
                                        value_270 = value_272
                                    value_273 = value_270
                                    if not value_270:
                                        value_274 = local_t2p_l8543_2d45bc8b64_251
                                        value_275 = value_274 == "scrollTo"
                                        value_273 = value_275
                                    if value_273:
                                        def value_276():
                                            nonlocal local_t2p_l8541_8ae9e60167_219, local_t2p_l8543_2d45bc8b64_251
                                            with _roots.heap.statement_context:
                                                value_277 = None
                                                try:
                                                    value_279 = local_t2p_l8542_54f35f6e6c_240.get()
                                                    _stmt_stack[-1].append(value_279)
                                                    if value_279 is None:
                                                        raise PortableFault(1, None)
                                                    value_280 = value_279.get()
                                                    _stmt_stack[-1].append(value_280)
                                                    value_278 = value_280
                                                except PortableFault as value_281:
                                                    value_277 = value_281
                                                    value_278 = None
                                                value_282 = local_t2p_l8543_2d45bc8b64_251
                                                value_283 = _Cell(value_282)
                                                _stmt_stack[-1].append(value_283)
                                                value_284 = _Cell(0.0)
                                                _stmt_stack[-1].append(value_284)
                                                value_285 = local_t2p_l8543_2d45bc8b64_251
                                                value_286 = "function " + value_285
                                                value_287 = value_286 + "() { [native code] }"
                                                value_288 = _Cell(value_287)
                                                _stmt_stack[-1].append(value_288)
                                                value_289 = _Cell(False)
                                                _stmt_stack[-1].append(value_289)
                                                value_290 = _Cell(True)
                                                _stmt_stack[-1].append(value_290)
                                                value_291 = local_t2p_l8525_cb8b8b7b20_2.get()
                                                _stmt_stack[-1].append(value_291)
                                                value_292 = _storage._copy_722c8d56560652(value_291, False)
                                                _stmt_stack[-1].append(value_292)
                                                value_293 = _Cell(value_292)
                                                _stmt_stack[-1].append(value_293)
                                                value_294 = local_t2p_l8526_d1b257e8cf_7.get()
                                                _stmt_stack[-1].append(value_294)
                                                value_295 = _storage._copy_722c8d56560652(value_294, False)
                                                _stmt_stack[-1].append(value_295)
                                                value_296 = _Cell(value_295)
                                                _stmt_stack[-1].append(value_296)
                                                value_297 = local_t2p_l8543_2d45bc8b64_251
                                                value_298 = _Cell(value_297)
                                                _stmt_stack[-1].append(value_298)
                                                def value_299(capture0, capture1, capture2):
                                                    def invoke(argument3, argument4, argument5, argument6):
                                                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                    def clone():
                                                        value_300 = capture0.get()
                                                        value_301 = _storage._copy_722c8d56560652(value_300, True)
                                                        value_302 = _Cell(value_301)
                                                        value_303 = capture1.get()
                                                        value_304 = _storage._copy_722c8d56560652(value_303, True)
                                                        value_305 = _Cell(value_304)
                                                        value_306 = capture2.get()
                                                        value_307 = _Cell(value_306)
                                                        return value_299(value_302, value_305, value_307)
                                                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f), (state, capture0, capture1, capture2,))
                                                value_308 = _roots.keep(value_299(value_293, value_296, value_298))
                                                value_309 = _Cell(value_308)
                                                _stmt_stack[-1].append(value_309)
                                                value_310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_283, value_284, value_288, value_289, value_290, value_309)
                                                _stmt_stack[-1].append(value_310)
                                                if value_277 is not None:
                                                    raise value_277
                                                value_278._cell(1).value = _storage._store_722c8d56560652(value_278._cell(1).value, value_310)
                                            try:
                                                value_311 = None
                                                try:
                                                    value_313 = local_t2p_l8542_54f35f6e6c_240.get()
                                                    if value_313 is None:
                                                        raise PortableFault(1, None)
                                                    value_314 = value_313.get()
                                                    value_312 = value_314
                                                except PortableFault as value_315:
                                                    value_311 = value_315
                                                    value_312 = None
                                                if value_311 is not None:
                                                    raise value_311
                                                value_312._cell(8).value = ""
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_276()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_316 = local_t2p_l8543_2d45bc8b64_251
                                    value_317 = value_316 != "visualViewport"
                                    value_318 = value_317
                                    if value_317:
                                        value_319 = local_t2p_l8543_2d45bc8b64_251
                                        value_320 = value_319 != "scrollX"
                                        value_318 = value_320
                                    value_321 = value_318
                                    if value_318:
                                        value_322 = local_t2p_l8543_2d45bc8b64_251
                                        value_323 = value_322 != "scrollY"
                                        value_321 = value_323
                                    value_324 = value_321
                                    if value_321:
                                        value_325 = local_t2p_l8543_2d45bc8b64_251
                                        value_326 = value_325 != "pageXOffset"
                                        value_324 = value_326
                                    value_327 = value_324
                                    if value_324:
                                        value_328 = local_t2p_l8543_2d45bc8b64_251
                                        value_329 = value_328 != "pageYOffset"
                                        value_327 = value_329
                                    if value_327:
                                        def value_330():
                                            nonlocal local_t2p_l8541_8ae9e60167_219, local_t2p_l8543_2d45bc8b64_251
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_330()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_331 = None
                                    try:
                                        value_333 = local_t2p_l8542_54f35f6e6c_240.get()
                                        _stmt_stack[-1].append(value_333)
                                        if value_333 is None:
                                            raise PortableFault(1, None)
                                        value_334 = value_333.get()
                                        _stmt_stack[-1].append(value_334)
                                        value_332 = value_334
                                    except PortableFault as value_335:
                                        value_331 = value_335
                                        value_332 = None
                                    value_336 = local_t2p_l8543_2d45bc8b64_251
                                    value_337 = "get " + value_336
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = local_t2p_l8543_2d45bc8b64_251
                                    value_341 = "function get " + value_340
                                    value_342 = value_341 + "() { [native code] }"
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = _Cell(False)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = _Cell(True)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = local_t2p_l8526_d1b257e8cf_7.get()
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = _storage._copy_722c8d56560652(value_346, False)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = _Cell(value_347)
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = local_t2p_l8530_fdd5bf1bba_37
                                    value_350 = _storage._copy_722c8d56560652(value_349, False)
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = _Cell(value_350)
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = local_t2p_l8535_d87360946a_148
                                    value_353 = _Cell(value_352)
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = local_t2p_l8543_2d45bc8b64_251
                                    value_355 = _Cell(value_354)
                                    _stmt_stack[-1].append(value_355)
                                    def value_356(capture0, capture1, capture2, capture3):
                                        def invoke(argument4, argument5, argument6, argument7):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                        def clone():
                                            value_357 = capture0.get()
                                            value_358 = _storage._copy_722c8d56560652(value_357, True)
                                            value_359 = _Cell(value_358)
                                            value_360 = capture1.get()
                                            value_361 = _storage._copy_722c8d56560652(value_360, True)
                                            value_362 = _Cell(value_361)
                                            value_363 = capture2.get()
                                            value_364 = value_363.clone() if value_363 is not None else None
                                            value_365 = _Cell(value_364)
                                            value_366 = capture3.get()
                                            value_367 = _Cell(value_366)
                                            return value_356(value_359, value_362, value_365, value_367)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847), (state, capture0, capture1, capture2, capture3,))
                                    value_368 = _roots.keep(value_356(value_348, value_351, value_353, value_355))
                                    value_369 = _Cell(value_368)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_338, value_339, value_343, value_344, value_345, value_369)
                                    _stmt_stack[-1].append(value_370)
                                    if value_331 is not None:
                                        raise value_331
                                    value_332._cell(2).value = _storage._store_722c8d56560652(value_332._cell(2).value, value_370)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_371 = None
                                    try:
                                        value_373 = local_t2p_l8542_54f35f6e6c_240.get()
                                        _stmt_stack[-1].append(value_373)
                                        if value_373 is None:
                                            raise PortableFault(1, None)
                                        value_374 = value_373.get()
                                        _stmt_stack[-1].append(value_374)
                                        value_372 = value_374
                                    except PortableFault as value_375:
                                        value_371 = value_375
                                        value_372 = None
                                    value_376 = local_t2p_l8543_2d45bc8b64_251
                                    value_377 = "set " + value_376
                                    value_378 = _Cell(value_377)
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = local_t2p_l8543_2d45bc8b64_251
                                    value_381 = "function set " + value_380
                                    value_382 = value_381 + "() { [native code] }"
                                    value_383 = _Cell(value_382)
                                    _stmt_stack[-1].append(value_383)
                                    value_384 = _Cell(False)
                                    _stmt_stack[-1].append(value_384)
                                    value_385 = _Cell(True)
                                    _stmt_stack[-1].append(value_385)
                                    value_386 = local_t2p_l8526_d1b257e8cf_7.get()
                                    _stmt_stack[-1].append(value_386)
                                    value_387 = _storage._copy_722c8d56560652(value_386, False)
                                    _stmt_stack[-1].append(value_387)
                                    value_388 = _Cell(value_387)
                                    _stmt_stack[-1].append(value_388)
                                    value_389 = local_t2p_l8543_2d45bc8b64_251
                                    value_390 = _Cell(value_389)
                                    _stmt_stack[-1].append(value_390)
                                    def value_391(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_392 = capture0.get()
                                            value_393 = _storage._copy_722c8d56560652(value_392, True)
                                            value_394 = _Cell(value_393)
                                            value_395 = capture1.get()
                                            value_396 = _Cell(value_395)
                                            return value_391(value_394, value_396)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21), (state, capture0, capture1,))
                                    value_397 = _roots.keep(value_391(value_388, value_390))
                                    value_398 = _Cell(value_397)
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_378, value_379, value_383, value_384, value_385, value_398)
                                    _stmt_stack[-1].append(value_399)
                                    if value_371 is not None:
                                        raise value_371
                                    value_372._cell(3).value = _storage._store_722c8d56560652(value_372._cell(3).value, value_399)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_400 = None
                                    try:
                                        value_402 = local_t2p_l8542_54f35f6e6c_240.get()
                                        if value_402 is None:
                                            raise PortableFault(1, None)
                                        value_403 = value_402.get()
                                        value_401 = value_403
                                    except PortableFault as value_404:
                                        value_400 = value_404
                                        value_401 = None
                                    if value_400 is not None:
                                        raise value_400
                                    value_401._cell(8).value = ""
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_405 = local_t2p_l8541_8ae9e60167_219
                                value_406 = value_405 + 1.0
                                local_t2p_l8541_8ae9e60167_219 = value_406
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7(state, local_t2p_l8544_87c517df1c_0, local_t2p_l8545_201e447824_1, local_t2p_l8546_d21a5049cb_2, local_t2p_l8547_e62251bdf6_3, local_t2p_l8548_43a19f3b16_4, local_t2p_l8549_8c91d664a1_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7 = True
    with state._heap.frame(state, (local_t2p_l8544_87c517df1c_0, local_t2p_l8545_201e447824_1, local_t2p_l8546_d21a5049cb_2, local_t2p_l8547_e62251bdf6_3, local_t2p_l8548_43a19f3b16_4, local_t2p_l8549_8c91d664a1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8548_43a19f3b16_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l8548_43a19f3b16_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l8548_43a19f3b16_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l8545_201e447824_1.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_20)
                    value_22 = not (value_21)
                    value_14 = value_22
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l8544_87c517df1c_0.get()
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0(state, local_t2p_l8550_fe1d1046a9_0, local_t2p_l8551_0522cdc1a6_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0"
    with state._heap.frame(state, (local_t2p_l8550_fe1d1046a9_0, local_t2p_l8551_0522cdc1a6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l8550_fe1d1046a9_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                local_t2p_l8552_0076a31652_6 = value_6
                _roots.scopes[-1].append(local_t2p_l8552_0076a31652_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l8550_fe1d1046a9_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l8551_0522cdc1a6_1.get()
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                if value_8 is not None:
                    raise value_8
                value_9._cell(0).value = _storage._store_722c8d56560652(value_9._cell(0).value, value_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l8552_0076a31652_6
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _roots.operands[0].append(value_16)
                return value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178(state, local_t2p_l8553_78b7cd115b_0, local_t2p_l8554_dd6d9089eb_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178 = True
    with state._heap.frame(state, (local_t2p_l8553_78b7cd115b_0, local_t2p_l8554_dd6d9089eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: browser EventTarget construction needs its original event protocol")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d(state, local_t2p_l8555_9d5322d3ae_0, local_t2p_l8556_adf33a457f_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d = True
    with state._heap.frame(state, (local_t2p_l8555_9d5322d3ae_0, local_t2p_l8556_adf33a457f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: browser EventTarget construction needs its original event protocol")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b(state, local_t2p_l8557_af953ecad7_0, local_t2p_l8558_f8c64aa524_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b = True
    with state._heap.frame(state, (local_t2p_l8557_af953ecad7_0, local_t2p_l8558_f8c64aa524_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce(state, local_t2p_l8559_78b26d2e27_0, local_t2p_l8560_9c0e0261b8_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce = True
    with state._heap.frame(state, (local_t2p_l8559_78b26d2e27_0, local_t2p_l8560_9c0e0261b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Window': Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b(state, local_t2p_l8561_2c643cedb0_0, local_t2p_l8562_3f5d0bc098_1, local_t2p_l8563_6b0636e79c_2, local_t2p_l8564_768d94ad2c_3, local_t2p_l8565_02a009a932_4, local_t2p_l8566_1c1d94160a_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b = True
    with state._heap.frame(state, (local_t2p_l8561_2c643cedb0_0, local_t2p_l8562_3f5d0bc098_1, local_t2p_l8563_6b0636e79c_2, local_t2p_l8564_768d94ad2c_3, local_t2p_l8565_02a009a932_4, local_t2p_l8566_1c1d94160a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8565_02a009a932_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l8565_02a009a932_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l8565_02a009a932_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l8562_3f5d0bc098_1.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_20)
                    value_22 = not (value_21)
                    value_14 = value_22
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l8566_1c1d94160a_5.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = value_29 == 0.0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = _Cell("Failed to execute 'reportError' on 'Window': 1 argument required, but only 0 present.")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        _roots.operands[0].append(value_32)
                        return value_32
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l8561_2c643cedb0_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l8566_1c1d94160a_5.get()
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = 0.0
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
                _stmt_stack[-1].append(value_38)
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_40 = value_33.invoke(value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984(state, local_t2p_l8567_1acd070a8d_0, local_t2p_l8568_5ea1dd7375_1, local_t2p_l8569_06b65a6fb8_2, local_t2p_l8570_d899d3d216_3, local_t2p_l8571_0ab84e22be_4, local_t2p_l8572_12fd8b0181_5, local_t2p_l8573_9f113afee8_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984 = True
    with state._heap.frame(state, (local_t2p_l8567_1acd070a8d_0, local_t2p_l8568_5ea1dd7375_1, local_t2p_l8569_06b65a6fb8_2, local_t2p_l8570_d899d3d216_3, local_t2p_l8571_0ab84e22be_4, local_t2p_l8572_12fd8b0181_5, local_t2p_l8573_9f113afee8_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8573_9f113afee8_6.get()
                value_9 = value_8 == "Window"
                if value_9:
                    try:
                        value_10 = local_t2p_l8572_12fd8b0181_5.get()
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _roots.operands[0].append(value_11)
                        return value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l8573_9f113afee8_6.get()
                value_13 = value_12 == "EventTarget"
                if value_13:
                    try:
                        value_14 = local_t2p_l8571_0ab84e22be_4.get()
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _roots.operands[0].append(value_15)
                        return value_15
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l8573_9f113afee8_6.get()
                value_17 = value_16 == "setTimeout"
                if value_17:
                    try:
                        value_18 = local_t2p_l8570_d899d3d216_3.get()
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _roots.operands[0].append(value_21)
                        return value_21
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l8573_9f113afee8_6.get()
                value_23 = value_22 == "clearTimeout"
                if value_23:
                    try:
                        value_24 = local_t2p_l8570_d899d3d216_3.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _roots.operands[0].append(value_27)
                        return value_27
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l8573_9f113afee8_6.get()
                value_29 = value_28 == "setInterval"
                if value_29:
                    try:
                        value_30 = local_t2p_l8570_d899d3d216_3.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _roots.operands[0].append(value_33)
                        return value_33
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l8573_9f113afee8_6.get()
                value_35 = value_34 == "clearInterval"
                if value_35:
                    try:
                        value_36 = local_t2p_l8570_d899d3d216_3.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _roots.operands[0].append(value_39)
                        return value_39
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l8573_9f113afee8_6.get()
                value_41 = value_40 == "queueMicrotask"
                if value_41:
                    try:
                        value_42 = local_t2p_l8570_d899d3d216_3.get()
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                        _roots.operands[0].append(value_45)
                        return value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l8573_9f113afee8_6.get()
                value_47 = value_46 == "reportError"
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = _Cell("reportError")
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(1.0)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("function reportError() { [native code] }")
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(True)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l8567_1acd070a8d_0.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l8569_06b65a6fb8_2.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        def value_58(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_59 = capture0.get()
                                value_60 = value_59.clone() if value_59 is not None else None
                                value_61 = _Cell(value_60)
                                value_62 = capture1.get()
                                value_63 = _storage._copy_722c8d56560652(value_62, True)
                                value_64 = _Cell(value_63)
                                return value_58(value_61, value_64)
                            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b), (state, capture0, capture1,))
                        value_65 = _roots.keep(value_58(value_54, value_57))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_48, value_49, value_50, value_51, value_52, value_66)
                        _stmt_stack[-1].append(value_67)
                        _roots.operands[0].append(value_67)
                        return value_67
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l8568_5ea1dd7375_1.get()
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l8573_9f113afee8_6.get()
                if value_68 is None:
                    raise PortableFault(1, None)
                value_70 = value_68.invoke(value_69)
                _stmt_stack[-1].append(value_70)
                _roots.operands[0].append(value_70)
                return value_70
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c(state, local_t2p_l8574_b7e8d0b0f3_0, local_t2p_l8575_6549bf6a3b_1, local_t2p_l8576_2e15d309eb_2) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c = True
    with state._heap.frame(state, (local_t2p_l8574_b7e8d0b0f3_0, local_t2p_l8575_6549bf6a3b_1, local_t2p_l8576_2e15d309eb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8577_86896d1c9b_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l8577_86896d1c9b_3
                            value_6 = local_t2p_l8574_b7e8d0b0f3_0.get()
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
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l8574_b7e8d0b0f3_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l8577_86896d1c9b_3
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
                                    local_t2p_l8578_1d4b41ec78_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l8578_1d4b41ec78_22.get()
                                    _stmt_stack[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l8576_2e15d309eb_2.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_28, value_31)
                                    if value_32:
                                        def value_33():
                                            nonlocal local_t2p_l8577_86896d1c9b_3
                                            with _roots.heap.statement_context:
                                                value_34 = local_t2p_l8578_1d4b41ec78_22.get()
                                                _stmt_stack[-1].append(value_34)
                                                if value_34 is None:
                                                    raise PortableFault(1, None)
                                                value_35 = value_34.get()
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = (value_35._fields[8].get() if value_35._addressed & (1 << 8) else value_35._fields[8])
                                                value_37 = value_36 == ""
                                                if value_37:
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_38 = local_t2p_l8578_1d4b41ec78_22.get()
                                                _stmt_stack[-1].append(value_38)
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
                                                value_41 = value_40
                                                if not value_40:
                                                    value_42 = local_t2p_l8576_2e15d309eb_2.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = _storage._read_tag_722c8d56560652(value_42, _roots.operands[-1])
                                                    value_44 = value_43 != 4
                                                    value_41 = value_44
                                                if value_41:
                                                    with _roots.heap.statement_context:
                                                        value_45 = local_t2p_l8578_1d4b41ec78_22.get()
                                                        _stmt_stack[-1].append(value_45)
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45.get()
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = (value_46._fields[8].get() if value_46._addressed & (1 << 8) else value_46._fields[8])
                                                        value_48 = "t2p: " + value_47
                                                        value_49 = value_48 + " needs its original browser binding"
                                                        value_50 = _Cell(value_49)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_52 = None
                                                try:
                                                    value_54 = local_t2p_l8578_1d4b41ec78_22.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    if value_54 is None:
                                                        raise PortableFault(1, None)
                                                    value_55 = value_54.get()
                                                    _stmt_stack[-1].append(value_55)
                                                    value_53 = value_55
                                                except PortableFault as value_56:
                                                    value_52 = value_56
                                                    value_53 = None
                                                value_57 = local_t2p_l8575_6549bf6a3b_1.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = local_t2p_l8576_2e15d309eb_2.get()
                                                _stmt_stack[-1].append(value_58)
                                                if value_58.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_59 = value_58._read(0)
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_60 = value_57.invoke(value_59)
                                                _stmt_stack[-1].append(value_60)
                                                if value_52 is not None:
                                                    raise value_52
                                                value_53._cell(1).value = _storage._store_722c8d56560652(value_53._cell(1).value, value_60)
                                            try:
                                                value_61 = None
                                                try:
                                                    value_63 = local_t2p_l8578_1d4b41ec78_22.get()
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
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(None)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_33()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_66 = local_t2p_l8577_86896d1c9b_3
                                value_67 = value_66 + 1.0
                                local_t2p_l8577_86896d1c9b_3 = value_67
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56(state, local_t2p_l8579_de76df8132_0) -> bool:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l8579_de76df8132_0.get()
            value_3 = value_2 == "window"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l8579_de76df8132_0.get()
                value_6 = value_5 == "self"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l8579_de76df8132_0.get()
                value_9 = value_8 == "frames"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l8579_de76df8132_0.get()
                value_12 = value_11 == "parent"
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l8579_de76df8132_0.get()
                value_15 = value_14 == "top"
                value_13 = value_15
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l8579_de76df8132_0, _leaf_result))

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0(state, local_t2p_l8580_659ca0e88f_0, local_t2p_l8581_604b42e346_1) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0 = True
    with state._heap.frame(state, (local_t2p_l8580_659ca0e88f_0, local_t2p_l8581_604b42e346_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8581_604b42e346_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l8581_604b42e346_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 != 1
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l8581_604b42e346_1.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l8580_659ca0e88f_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_13, value_16)
                    value_18 = not (value_17)
                    value_10 = value_18
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
                        _stmt_stack[-1].append(value_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca(state, local_t2p_l8582_5842b41c45_0, local_t2p_l8583_999922dea6_1, local_t2p_l8584_a19a86a1b9_2, local_t2p_l8585_d37e97d9f9_3, local_t2p_l8586_a7e12d099b_4, local_t2p_l8587_17c6ce4f2d_5, local_t2p_l8588_590c5f3718_6, local_t2p_l8589_efd4db9ce9_7):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca"
    with state._heap.frame(state, (local_t2p_l8582_5842b41c45_0, local_t2p_l8583_999922dea6_1, local_t2p_l8584_a19a86a1b9_2, local_t2p_l8585_d37e97d9f9_3, local_t2p_l8586_a7e12d099b_4, local_t2p_l8587_17c6ce4f2d_5, local_t2p_l8588_590c5f3718_6, local_t2p_l8589_efd4db9ce9_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8584_a19a86a1b9_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8588_590c5f3718_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_12 = value_9.invoke(value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l8585_d37e97d9f9_3.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                value_16 = value_15 == "event"
                if value_16:
                    value_18 = local_t2p_l8582_5842b41c45_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._copy_722c8d56560652(value_20, False)
                    _stmt_stack[-1].append(value_21)
                    value_17 = value_21
                else:
                    value_22 = local_t2p_l8583_999922dea6_1.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                    _stmt_stack[-1].append(value_23)
                    value_17 = value_23
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8(state, local_t2p_l8590_671a70363e_0, local_t2p_l8591_0a9367f38b_1, local_t2p_l8592_c9829fc51c_2, local_t2p_l8593_722dd50c6f_3, local_t2p_l8594_f3fa0df035_4, local_t2p_l8595_4b52bb4793_5, local_t2p_l8596_cd1d3b9712_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8 = True
    with state._heap.frame(state, (local_t2p_l8590_671a70363e_0, local_t2p_l8591_0a9367f38b_1, local_t2p_l8592_c9829fc51c_2, local_t2p_l8593_722dd50c6f_3, local_t2p_l8594_f3fa0df035_4, local_t2p_l8595_4b52bb4793_5, local_t2p_l8596_cd1d3b9712_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8591_0a9367f38b_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l8595_4b52bb4793_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_11 = value_8.invoke(value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l8590_671a70363e_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8592_c9829fc51c_2.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8596_cd1d3b9712_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_13, value_19, value_24, value_25, value_26, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678(state):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: navigation needs a live document owner")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018(state, local_t2p_l8597_7beea31613_0, local_t2p_l8598_50942bc0ab_1, local_t2p_l8599_0e7c350dc1_2, local_t2p_l8600_2705775799_3, local_t2p_l8601_aeaba8c553_4, local_t2p_l8602_b812d9f4b6_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018 = True
    with state._heap.frame(state, (local_t2p_l8597_7beea31613_0, local_t2p_l8598_50942bc0ab_1, local_t2p_l8599_0e7c350dc1_2, local_t2p_l8600_2705775799_3, local_t2p_l8601_aeaba8c553_4, local_t2p_l8602_b812d9f4b6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8601_aeaba8c553_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8597_7beea31613_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_9, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l8598_50942bc0ab_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0(state, local_t2p_l8603_07b42b8967_0, local_t2p_l8604_bbbbe4e6c2_1, local_t2p_l8605_598ca5754c_2, local_t2p_l8606_2a0622d9ae_3, local_t2p_l8607_e7146f531e_4):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0"
    with state._heap.frame(state, (local_t2p_l8603_07b42b8967_0, local_t2p_l8604_bbbbe4e6c2_1, local_t2p_l8605_598ca5754c_2, local_t2p_l8606_2a0622d9ae_3, local_t2p_l8607_e7146f531e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8603_07b42b8967_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8(state, local_t2p_l8608_acc1a7761a_0, local_t2p_l8609_310ccc9566_1, local_t2p_l8610_b7893e5c1a_2, local_t2p_l8611_50aa1e1add_3, local_t2p_l8612_ab593e226e_4, local_t2p_l8613_3664b9b871_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8 = True
    with state._heap.frame(state, (local_t2p_l8608_acc1a7761a_0, local_t2p_l8609_310ccc9566_1, local_t2p_l8610_b7893e5c1a_2, local_t2p_l8611_50aa1e1add_3, local_t2p_l8612_ab593e226e_4, local_t2p_l8613_3664b9b871_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8612_ab593e226e_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8608_acc1a7761a_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_9, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l8609_310ccc9566_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298(state, local_t2p_l8614_857ab81bfc_0, local_t2p_l8615_e94ec1e256_1, local_t2p_l8616_967b04207c_2, local_t2p_l8617_345af1563e_3, local_t2p_l8618_478cf65178_4, local_t2p_l8619_9f47fcd369_5, local_t2p_l8620_e5fba595f6_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298 = True
    with state._heap.frame(state, (local_t2p_l8614_857ab81bfc_0, local_t2p_l8615_e94ec1e256_1, local_t2p_l8616_967b04207c_2, local_t2p_l8617_345af1563e_3, local_t2p_l8618_478cf65178_4, local_t2p_l8619_9f47fcd369_5, local_t2p_l8620_e5fba595f6_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8619_9f47fcd369_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8615_e94ec1e256_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_10, value_13)
                value_15 = not (value_14)
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l8616_967b04207c_2.get()
                    value_18 = value_17
                    if value_17:
                        value_19 = local_t2p_l8619_9f47fcd369_5.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                        value_21 = value_20 == 0
                        value_22 = value_21
                        if not value_21:
                            value_23 = local_t2p_l8619_9f47fcd369_5.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                            value_25 = value_24 == 1
                            value_22 = value_25
                        value_18 = value_22
                    value_26 = not (value_18)
                    value_16 = value_26
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_29 = local_t2p_l8614_857ab81bfc_0.get()
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _roots.operands[0].append(value_30)
                return value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869(state, local_t2p_l8621_2894b8b29b_0, local_t2p_l8622_e596aa31d5_1, local_t2p_l8623_461e579cb8_2, local_t2p_l8624_abf264628c_3, local_t2p_l8625_1325f282c7_4):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869"
    with state._heap.frame(state, (local_t2p_l8621_2894b8b29b_0, local_t2p_l8622_e596aa31d5_1, local_t2p_l8623_461e579cb8_2, local_t2p_l8624_abf264628c_3, local_t2p_l8625_1325f282c7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8621_2894b8b29b_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4(state, local_t2p_l8626_126d94edf4_0, local_t2p_l8627_f07cd078aa_1, local_t2p_l8628_831951d6e7_2, local_t2p_l8629_eabf8d41a2_3) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4 = True
    with state._heap.frame(state, (local_t2p_l8626_126d94edf4_0, local_t2p_l8627_f07cd078aa_1, local_t2p_l8628_831951d6e7_2, local_t2p_l8629_eabf8d41a2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8628_831951d6e7_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 != 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: location owner is missing")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
                        _stmt_stack[-1].append(value_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l8630_57ee572d5d_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l8630_57ee572d5d_9
                            value_12 = local_t2p_l8628_831951d6e7_2.get()
                            if value_12.tag != 7:
                                raise PortableFault(1, None)
                            value_13 = value_12._read(0)
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_11 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_22 = local_t2p_l8628_831951d6e7_2.get()
                                    if value_22.tag != 7:
                                        raise PortableFault(1, None)
                                    value_23 = value_22._read(0)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l8630_57ee572d5d_9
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
                                    local_t2p_l8631_9199f19d48_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l8631_9199f19d48_30)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l8631_9199f19d48_30
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                                    value_36 = value_35 != 4
                                    value_37 = value_36
                                    if not value_36:
                                        value_38 = local_t2p_l8631_9199f19d48_30
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                                        _stmt_stack[-1].append(value_40)
                                        if value_40.tag != 4:
                                            raise PortableFault(1, None)
                                        value_41 = value_40._read(0)
                                        value_42 = value_41 != "location"
                                        value_37 = value_42
                                    if value_37:
                                        def value_43():
                                            nonlocal local_t2p_l8630_57ee572d5d_9
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_43()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l8631_9199f19d48_30
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                                    value_47 = not (value_46)
                                    value_48 = value_47
                                    if not value_47:
                                        value_49 = local_t2p_l8631_9199f19d48_30
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = (value_50._fields[7].get() if value_50._addressed & (1 << 7) else value_50._fields[7])
                                        value_48 = value_51
                                    value_52 = value_48
                                    if not value_48:
                                        value_53 = local_t2p_l8631_9199f19d48_30
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = (value_54._fields[8].get() if value_54._addressed & (1 << 8) else value_54._fields[8])
                                        value_56 = value_55 == ""
                                        value_52 = value_56
                                    if value_52:
                                        def value_57():
                                            nonlocal local_t2p_l8630_57ee572d5d_9
                                            with _roots.heap.statement_context:
                                                value_58 = _Cell("t2p: expected an unbound location accessor")
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_58)
                                                _stmt_stack[-1].append(value_59)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_57()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = None
                                    try:
                                        value_62 = local_t2p_l8631_9199f19d48_30
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_61 = value_63
                                    except PortableFault as value_64:
                                        value_60 = value_64
                                        value_61 = None
                                    value_65 = _Cell("get location")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell("function get location() { [native code] }")
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(False)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(True)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l8626_126d94edf4_0.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _storage._copy_722c8d56560652(value_70, False)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l8628_831951d6e7_2.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _storage._copy_722c8d56560652(value_73, False)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = local_t2p_l8629_eabf8d41a2_3.get()
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    def value_78(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_79 = capture0.get()
                                            value_80 = _storage._copy_722c8d56560652(value_79, True)
                                            value_81 = _Cell(value_80)
                                            value_82 = capture1.get()
                                            value_83 = _storage._copy_722c8d56560652(value_82, True)
                                            value_84 = _Cell(value_83)
                                            value_85 = capture2.get()
                                            value_86 = _Cell(value_85)
                                            return value_78(value_81, value_84, value_86)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298), (state, capture0, capture1, capture2,))
                                    value_87 = _roots.keep(value_78(value_72, value_75, value_77))
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_65, value_66, value_67, value_68, value_69, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    if value_60 is not None:
                                        raise value_60
                                    value_61._cell(2).value = _storage._store_722c8d56560652(value_61._cell(2).value, value_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_90 = None
                                    try:
                                        value_92 = local_t2p_l8631_9199f19d48_30
                                        if value_92 is None:
                                            raise PortableFault(1, None)
                                        value_93 = value_92.get()
                                        _stmt_stack[-1].append(value_93)
                                        value_91 = value_93
                                    except PortableFault as value_94:
                                        value_90 = value_94
                                        value_91 = None
                                    value_95 = _Cell("set location")
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("function set location() { [native code] }")
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(False)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(True)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l8627_f07cd078aa_1.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    def value_102(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_103 = capture0.get()
                                            value_104 = value_103.clone() if value_103 is not None else None
                                            value_105 = _Cell(value_104)
                                            return value_102(value_105)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869), (state, capture0,))
                                    value_106 = _roots.keep(value_102(value_101))
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_95, value_96, value_97, value_98, value_99, value_107)
                                    _stmt_stack[-1].append(value_108)
                                    if value_90 is not None:
                                        raise value_90
                                    value_91._cell(3).value = _storage._store_722c8d56560652(value_91._cell(3).value, value_108)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_109 = None
                                    try:
                                        value_111 = local_t2p_l8631_9199f19d48_30
                                        if value_111 is None:
                                            raise PortableFault(1, None)
                                        value_112 = value_111.get()
                                        value_110 = value_112
                                    except PortableFault as value_113:
                                        value_109 = value_113
                                        value_110 = None
                                    if value_109 is not None:
                                        raise value_109
                                    value_110._cell(8).value = ""
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    return None
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_114 = local_t2p_l8630_57ee572d5d_9
                                value_115 = value_114 + 1.0
                                local_t2p_l8630_57ee572d5d_9 = value_115
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_116 = _Cell("t2p: location accessor was not observed")
                _stmt_stack[-1].append(value_116)
                value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_116)
                _stmt_stack[-1].append(value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed(state, local_t2p_l8632_0d63e6efae_0, local_t2p_l8633_e67dc1a339_1, local_t2p_l8634_28db50ddbc_2, local_t2p_l8635_1052460f9e_3, local_t2p_l8636_ed6313f59d_4, local_t2p_l8637_e0481b56c5_5, local_t2p_l8638_858a3d1822_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed, unit_3e8550d7330a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed = True
    with state._heap.frame(state, (local_t2p_l8632_0d63e6efae_0, local_t2p_l8633_e67dc1a339_1, local_t2p_l8634_28db50ddbc_2, local_t2p_l8635_1052460f9e_3, local_t2p_l8636_ed6313f59d_4, local_t2p_l8637_e0481b56c5_5, local_t2p_l8638_858a3d1822_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8637_e0481b56c5_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l8637_e0481b56c5_5.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 != 1
                    value_11 = value_14
                value_15 = value_11
                if value_11:
                    value_16 = local_t2p_l8637_e0481b56c5_5.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = local_t2p_l8633_e67dc1a339_1.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_18, value_21)
                    value_23 = not (value_22)
                    value_15 = value_23
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l8634_28db50ddbc_2.get()
                value_27 = value_26 == "innerWidth"
                if value_27:
                    value_29 = local_t2p_l8632_0d63e6efae_0.get()
                    _stmt_stack[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = (value_30._fields[5].get() if value_30._addressed & (1 << 5) else value_30._fields[5])
                    value_28 = value_31
                else:
                    value_32 = local_t2p_l8634_28db50ddbc_2.get()
                    value_33 = value_32 == "innerHeight"
                    if value_33:
                        value_35 = local_t2p_l8632_0d63e6efae_0.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                        value_34 = value_37
                    else:
                        value_38 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_5222125790(state)
                        value_34 = value_38
                    value_28 = value_34
                value_39 = _Cell(value_28)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_39)
                _stmt_stack[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37(state, local_t2p_l8639_fba00abb98_0, local_t2p_l8640_334f518d0a_1, local_t2p_l8641_5aa673a22b_2, local_t2p_l8642_b3d4558efc_3, local_t2p_l8643_983826829c_4, local_t2p_l8644_59ef5e9af8_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37 = True
    with state._heap.frame(state, (local_t2p_l8639_fba00abb98_0, local_t2p_l8640_334f518d0a_1, local_t2p_l8641_5aa673a22b_2, local_t2p_l8642_b3d4558efc_3, local_t2p_l8643_983826829c_4, local_t2p_l8644_59ef5e9af8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8643_983826829c_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 7
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l8643_983826829c_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l8639_fba00abb98_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_13, value_16)
                    value_18 = not (value_17)
                    value_10 = value_18
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l8643_983826829c_4.get()
                _stmt_stack[-1].append(value_21)
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = value_21._read(0)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8640_334f518d0a_1.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8644_59ef5e9af8_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_23, value_25, value_30, value_31, value_32, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21(state, local_t2p_l8645_f47afd44ce_0, local_t2p_l8646_4dee4d9c8a_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21 = True
    with state._heap.frame(state, (local_t2p_l8645_f47afd44ce_0, local_t2p_l8646_4dee4d9c8a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22(state, local_t2p_l8647_b030f772c8_0, local_t2p_l8648_d5bf7e70ef_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22 = True
    with state._heap.frame(state, (local_t2p_l8647_b030f772c8_0, local_t2p_l8648_d5bf7e70ef_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'VisualViewport': Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6(state, local_t2p_l8649_123ceeed6f_0, local_t2p_l8650_7821e915fb_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6 = True
    with state._heap.frame(state, (local_t2p_l8649_123ceeed6f_0, local_t2p_l8650_7821e915fb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8649_123ceeed6f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("documentElement")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l8651_fd53707ff4_7 = value_7
                _roots.scopes[-1].append(local_t2p_l8651_fd53707ff4_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8651_fd53707ff4_7
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 7
                if value_11:
                    value_13 = local_t2p_l8651_fd53707ff4_7
                    value_14 = _storage._copy_722c8d56560652(value_13, False)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l8650_7821e915fb_1.get()
                    if value_16:
                        value_17 = "scrollLeft"
                    else:
                        value_17 = "scrollTop"
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_18)
                    _stmt_stack[-1].append(value_19)
                    value_12 = value_19
                else:
                    value_20 = _Cell(0.0)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_12 = value_21
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3(state, local_t2p_l8652_1dfcf40b99_0, local_t2p_l8653_bd47333bbb_1, local_t2p_l8654_4c9f9c3daa_2, local_t2p_l8655_903e4facf3_3, local_t2p_l8656_fe50193ee3_4, local_t2p_l8657_249182362f_5, local_t2p_l8658_d5f597545a_6, local_t2p_l8659_994cbd7beb_7):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3 = True
    with state._heap.frame(state, (local_t2p_l8652_1dfcf40b99_0, local_t2p_l8653_bd47333bbb_1, local_t2p_l8654_4c9f9c3daa_2, local_t2p_l8655_903e4facf3_3, local_t2p_l8656_fe50193ee3_4, local_t2p_l8657_249182362f_5, local_t2p_l8658_d5f597545a_6, local_t2p_l8659_994cbd7beb_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8653_bd47333bbb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8658_d5f597545a_6.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_11, value_14)
                value_16 = not (value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8655_903e4facf3_3.get()
                value_20 = value_19 == "pageLeft"
                value_21 = value_20
                if not value_20:
                    value_22 = local_t2p_l8655_903e4facf3_3.get()
                    value_23 = value_22 == "pageTop"
                    value_21 = value_23
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l8654_4c9f9c3daa_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l8655_903e4facf3_3.get()
                        value_26 = value_25 == "pageLeft"
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_27 = value_24.invoke(value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l8655_903e4facf3_3.get()
                value_29 = value_28 == "width"
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l8655_903e4facf3_3.get()
                    value_32 = value_31 == "height"
                    value_30 = value_32
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l8655_903e4facf3_3.get()
                        value_34 = value_33 == "width"
                        if value_34:
                            value_36 = local_t2p_l8652_1dfcf40b99_0.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                            value_35 = value_38
                        else:
                            value_39 = local_t2p_l8652_1dfcf40b99_0.get()
                            _stmt_stack[-1].append(value_39)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = (value_40._fields[6].get() if value_40._addressed & (1 << 6) else value_40._fields[6])
                            value_35 = value_41
                        value_42 = _Cell(value_35)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        _roots.operands[0].append(value_43)
                        return value_43
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l8655_903e4facf3_3.get()
                value_45 = value_44 == "scale"
                if value_45:
                    value_46 = 1.0
                else:
                    value_46 = 0.0
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f(state, local_t2p_l8660_8153ae4bed_0, local_t2p_l8661_3e2fc8f931_1, local_t2p_l8662_f39d35117f_2, local_t2p_l8663_3cd5a75dac_3, local_t2p_l8664_2ce462ffec_4, local_t2p_l8665_992b089a45_5, local_t2p_l8666_c4ec30740f_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f = True
    with state._heap.frame(state, (local_t2p_l8660_8153ae4bed_0, local_t2p_l8661_3e2fc8f931_1, local_t2p_l8662_f39d35117f_2, local_t2p_l8663_3cd5a75dac_3, local_t2p_l8664_2ce462ffec_4, local_t2p_l8665_992b089a45_5, local_t2p_l8666_c4ec30740f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8665_992b089a45_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l8665_992b089a45_5.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 != 1
                    value_11 = value_14
                value_15 = value_11
                if value_11:
                    value_16 = local_t2p_l8665_992b089a45_5.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = local_t2p_l8661_3e2fc8f931_1.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_18, value_21)
                    value_23 = not (value_22)
                    value_15 = value_23
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l8660_8153ae4bed_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("documentElement")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l8662_f39d35117f_2.get()
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l8666_c4ec30740f_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_31, value_33, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847(state, local_t2p_l8667_75c8ca1e93_0, local_t2p_l8668_70080e6f52_1, local_t2p_l8669_e2fdba1e63_2, local_t2p_l8670_343f2f9550_3, local_t2p_l8671_b1551d1228_4, local_t2p_l8672_caf5f53ce7_5, local_t2p_l8673_7d37d5ee25_6, local_t2p_l8674_e7d431ee06_7):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847 = True
    with state._heap.frame(state, (local_t2p_l8667_75c8ca1e93_0, local_t2p_l8668_70080e6f52_1, local_t2p_l8669_e2fdba1e63_2, local_t2p_l8670_343f2f9550_3, local_t2p_l8671_b1551d1228_4, local_t2p_l8672_caf5f53ce7_5, local_t2p_l8673_7d37d5ee25_6, local_t2p_l8674_e7d431ee06_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8673_7d37d5ee25_6.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 != 0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l8673_7d37d5ee25_6.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                    value_15 = value_14 != 1
                    value_12 = value_15
                value_16 = value_12
                if value_12:
                    value_17 = local_t2p_l8673_7d37d5ee25_6.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l8667_75c8ca1e93_0.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._copy_722c8d56560652(value_20, False)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_19, value_22)
                    value_24 = not (value_23)
                    value_16 = value_24
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l8670_343f2f9550_3.get()
                value_28 = value_27 == "visualViewport"
                if value_28:
                    value_30 = local_t2p_l8668_70080e6f52_1.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_29 = value_31
                else:
                    value_32 = local_t2p_l8669_e2fdba1e63_2.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l8670_343f2f9550_3.get()
                    value_34 = value_33 == "scrollX"
                    value_35 = value_34
                    if not value_34:
                        value_36 = local_t2p_l8670_343f2f9550_3.get()
                        value_37 = value_36 == "pageXOffset"
                        value_35 = value_37
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_38 = value_32.invoke(value_35)
                    _stmt_stack[-1].append(value_38)
                    value_29 = value_38
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21(state, local_t2p_l8675_efd76f717c_0, local_t2p_l8676_13e8aa8a75_1, local_t2p_l8677_acdda145b6_2, local_t2p_l8678_537769290c_3, local_t2p_l8679_bbbb75c358_4, local_t2p_l8680_76a8385da9_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21 = True
    with state._heap.frame(state, (local_t2p_l8675_efd76f717c_0, local_t2p_l8676_13e8aa8a75_1, local_t2p_l8677_acdda145b6_2, local_t2p_l8678_537769290c_3, local_t2p_l8679_bbbb75c358_4, local_t2p_l8680_76a8385da9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8679_bbbb75c358_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 7
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l8679_bbbb75c358_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l8675_efd76f717c_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_13, value_16)
                    value_18 = not (value_17)
                    value_10 = value_18
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l8679_bbbb75c358_4.get()
                _stmt_stack[-1].append(value_21)
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = value_21._read(0)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8676_13e8aa8a75_1.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8680_76a8385da9_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_23, value_25, value_30, value_31, value_32, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
