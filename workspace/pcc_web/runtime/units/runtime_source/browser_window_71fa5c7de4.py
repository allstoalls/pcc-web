# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_window_ts_BrowserCurrentE_27e1eadadf(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f77696e646f775f7473_s42726f7773657243757272656e744576656e745f373236"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

class Type_t2p_rt_browser_window_ts_JsBrowserWindow_ef76766433(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f77696e646f775f7473_s4a7342726f7773657257696e646f775265666572656e63655f373831"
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

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_84f06b8a61 = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_84f06b8a61(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_84f06b8a61"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_84f06b8a61, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_84f06b8a61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_84f06b8a61 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l0_f2d30b3280_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                local_t2p_l2_2f5406a576_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2_2f5406a576_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 7
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l1_135d58562b_1.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 7
                    value_10 = value_13
                value_14 = value_10
                if not value_10:
                    value_15 = local_t2p_l1_135d58562b_1.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15.tag != 7:
                        raise PortableFault(1, None)
                    value_16 = value_15._read(0)
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._read_tag_1ace6f09ebc9cd(value_18, _roots.operands[-1])
                    value_20 = value_19 != 37
                    value_14 = value_20
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: browser document binding requires original branded objects")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_21)
                        _stmt_stack[-1].append(value_22)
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
                value_23 = _Cell("Window.global")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l3_4724bf89c3_24 = _roots.bind(_Cell(value_24))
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
                    local_t2p_l4_683efe3e44_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l4_683efe3e44_25
                            value_28 = local_t2p_l2_2f5406a576_5.get()
                            if value_28.tag != 7:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_27 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_38 = local_t2p_l2_2f5406a576_5.get()
                                    if value_38.tag != 7:
                                        raise PortableFault(1, None)
                                    value_39 = value_38._read(0)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_43 = local_t2p_l4_683efe3e44_25
                                    value_44 = value_43
                                    if math.isnan(value_44):
                                        value_44 = 0
                                    elif math.isinf(value_44):
                                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                    else:
                                        value_44 = int(value_44)
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    if value_45 < 0 or value_45 >= len(value_42.cells):
                                        raise PortableFault(1, None)
                                    value_46 = value_42.cells[value_45].get()
                                    local_t2p_l5_b0cb50bf84_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_48 = local_t2p_l5_b0cb50bf84_46.get()
                                    _stmt_stack[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = value_50.tag
                                    value_52 = value_51 == 4
                                    value_53 = value_52
                                    if value_52:
                                        value_54 = local_t2p_l5_b0cb50bf84_46.get()
                                        _stmt_stack[-1].append(value_54)
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                        _stmt_stack[-1].append(value_56)
                                        if value_56.tag != 4:
                                            raise PortableFault(1, None)
                                        value_57 = value_56._read(0)
                                        value_58 = value_57 == "document"
                                        value_53 = value_58
                                    if value_53:
                                        def value_59():
                                            nonlocal local_t2p_l4_683efe3e44_25
                                            with _roots.heap.statement_context:
                                                value_60 = local_t2p_l5_b0cb50bf84_46.get()
                                                _stmt_stack[-1].append(value_60)
                                                if value_60 is None:
                                                    raise PortableFault(1, None)
                                                value_61 = value_60.get()
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = (value_61._fields[8].get() if value_61._addressed & (1 << 8) else value_61._fields[8])
                                                value_63 = value_62 == ""
                                                value_64 = value_63
                                                if not value_63:
                                                    value_65 = local_t2p_l5_b0cb50bf84_46.get()
                                                    _stmt_stack[-1].append(value_65)
                                                    if value_65 is None:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = (value_66._fields[4].get() if value_66._addressed & (1 << 4) else value_66._fields[4])
                                                    value_68 = not (value_67)
                                                    value_64 = value_68
                                                if value_64:
                                                    with _roots.heap.statement_context:
                                                        value_69 = _Cell("t2p: browser document binding is already initialized")
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l6_67104717c4_70 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_72 = local_t2p_l6_67104717c4_70
                                                            value_73 = local_t2p_l3_4724bf89c3_24.get()
                                                            if value_73 is None:
                                                                raise PortableFault(1, None)
                                                            value_74 = value_73.get()
                                                            value_75 = len(value_74.cells)
                                                            value_76 = int(value_75) & ((1 << 64) - 1)
                                                            value_77 = float(value_76)
                                                            value_78 = value_72 < value_77
                                                            value_79 = value_78
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_79:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_80 = local_t2p_l3_4724bf89c3_24.get()
                                                                _stmt_stack[-1].append(value_80)
                                                                if value_80 is None:
                                                                    raise PortableFault(1, None)
                                                                value_81 = value_80.get()
                                                                _stmt_stack[-1].append(value_81)
                                                                value_82 = local_t2p_l6_67104717c4_70
                                                                value_83 = value_82
                                                                if math.isnan(value_83):
                                                                    value_83 = 0
                                                                elif math.isinf(value_83):
                                                                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                                                                else:
                                                                    value_83 = int(value_83)
                                                                value_84 = int(value_83) & ((1 << 64) - 1)
                                                                if value_84 < 0 or value_84 >= len(value_81.cells):
                                                                    raise PortableFault(1, None)
                                                                value_85 = value_81.cells[value_84].get()
                                                                _stmt_stack[-1].append(value_85)
                                                                if value_85 is None:
                                                                    raise PortableFault(1, None)
                                                                value_86 = value_85.get()
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                                                                value_88 = value_87 == "document"
                                                                if value_88:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_89 = local_t2p_l3_4724bf89c3_24.get()
                                                                            if value_89 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_90 = value_89.get()
                                                                            value_91 = local_t2p_l6_67104717c4_70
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
                                                                            local_t2p_l7_cf2c831fd4_94 = value_94
                                                                            _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_94)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_96 = None
                                                                            try:
                                                                                value_98 = local_t2p_l5_b0cb50bf84_46.get()
                                                                                _stmt_stack[-1].append(value_98)
                                                                                if value_98 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_99 = value_98.get()
                                                                                _stmt_stack[-1].append(value_99)
                                                                                value_97 = value_99
                                                                            except PortableFault as value_100:
                                                                                value_96 = value_100
                                                                                value_97 = None
                                                                            value_101 = local_t2p_l7_cf2c831fd4_94
                                                                            if value_101 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_102 = value_101.get()
                                                                            _stmt_stack[-1].append(value_102)
                                                                            value_103 = (value_102._fields[8].get() if value_102._addressed & (1 << 8) else value_102._fields[8])
                                                                            value_104 = _Cell(value_103)
                                                                            _stmt_stack[-1].append(value_104)
                                                                            value_105 = local_t2p_l7_cf2c831fd4_94
                                                                            if value_105 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_106 = value_105.get()
                                                                            _stmt_stack[-1].append(value_106)
                                                                            value_107 = (value_106._fields[9].get() if value_106._addressed & (1 << 9) else value_106._fields[9])
                                                                            value_108 = _Cell(value_107)
                                                                            _stmt_stack[-1].append(value_108)
                                                                            value_109 = local_t2p_l7_cf2c831fd4_94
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
                                                                            value_115 = local_t2p_l1_135d58562b_1.get()
                                                                            _stmt_stack[-1].append(value_115)
                                                                            value_116 = _Cell(value_115)
                                                                            _stmt_stack[-1].append(value_116)
                                                                            value_117 = local_t2p_l2_2f5406a576_5.get()
                                                                            _stmt_stack[-1].append(value_117)
                                                                            value_118 = _Cell(value_117)
                                                                            _stmt_stack[-1].append(value_118)
                                                                            def value_119(capture0, capture1):
                                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                                    return fn_t2p_rt_browser_window_ts_t2p_static_fn_2_0ae24731f3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                def clone():
                                                                                    value_120 = capture0.get()
                                                                                    value_121 = _storage._copy_e18b50ad06c684(value_120, True)
                                                                                    value_122 = _Cell(value_121)
                                                                                    value_123 = capture1.get()
                                                                                    value_124 = _storage._copy_e18b50ad06c684(value_123, True)
                                                                                    value_125 = _Cell(value_124)
                                                                                    return value_119(value_122, value_125)
                                                                                return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_2_0ae24731f3, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_2_0ae24731f3), (state, capture0, capture1,))
                                                                            value_126 = _roots.keep(value_119(value_116, value_118))
                                                                            value_127 = _Cell(value_126)
                                                                            _stmt_stack[-1].append(value_127)
                                                                            value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_104, value_108, value_112, value_113, value_114, value_127)
                                                                            _stmt_stack[-1].append(value_128)
                                                                            if value_96 is not None:
                                                                                raise value_96
                                                                            value_97._cell(2).value = value_128
                                                                        try:
                                                                            value_129 = None
                                                                            try:
                                                                                value_131 = local_t2p_l5_b0cb50bf84_46.get()
                                                                                if value_131 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_132 = value_131.get()
                                                                                value_130 = value_132
                                                                            except PortableFault as value_133:
                                                                                value_129 = value_133
                                                                                value_130 = None
                                                                            if value_129 is not None:
                                                                                raise value_129
                                                                            value_130._cell(8).value = ""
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
                                                                value_134 = local_t2p_l6_67104717c4_70
                                                                value_135 = value_134 + 1.0
                                                                local_t2p_l6_67104717c4_70 = value_135
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_59()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_136 = local_t2p_l4_683efe3e44_25
                                value_137 = value_136 + 1.0
                                local_t2p_l4_683efe3e44_25 = value_137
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
                value_138 = _Cell("t2p: original Window document descriptor is missing")
                _stmt_stack[-1].append(value_138)
                value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_138)
                _stmt_stack[-1].append(value_139)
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

_linked_fn_t2p_rt_browser_window_ts_unbound_2366____b04b92a782 = False
def fn_t2p_rt_browser_window_ts_unbound_2366____b04b92a782(state, local_t2p_l8_73d7c64049_0) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_unbound_2366____b04b92a782"
    global _linked_fn_t2p_rt_browser_window_ts_unbound_2366____b04b92a782, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_window_ts_unbound_2366____b04b92a782:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_window_ts_unbound_2366____b04b92a782 = True
    with state._heap.frame(state, (local_t2p_l8_73d7c64049_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: browser Window storage is still being constructed")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_2)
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

_linked_fn_t2p_rt_browser_window_ts_propertyKey_246_9a97d0b3fd = False
def fn_t2p_rt_browser_window_ts_propertyKey_246_9a97d0b3fd(state, local_t2p_l9_48b1474cb7_0):
    "Generated function: fn_t2p_rt_browser_window_ts_propertyKey_246_9a97d0b3fd"
    global _linked_fn_t2p_rt_browser_window_ts_propertyKey_246_9a97d0b3fd, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_window_ts_propertyKey_246_9a97d0b3fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_window_ts_propertyKey_246_9a97d0b3fd = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                if value_4:
                    value_6 = local_t2p_l9_48b1474cb7_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_9)
                    _stmt_stack[-1].append(value_10)
                    value_5 = value_10
                else:
                    value_11 = local_t2p_l9_48b1474cb7_0.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_14)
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

_linked_fn_t2p_rt_browser_window_ts_blank_2594____3e36139bda = False
def fn_t2p_rt_browser_window_ts_blank_2594____3e36139bda(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1):
    "Generated function: fn_t2p_rt_browser_window_ts_blank_2594____3e36139bda"
    global _linked_fn_t2p_rt_browser_window_ts_blank_2594____3e36139bda, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_window_ts_blank_2594____3e36139bda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_window_ts_blank_2594____3e36139bda = True
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = fn_t2p_rt_browser_window_ts_propertyKey_246_9a97d0b3fd(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                        value_14 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                        value_17 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                        value_20 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[4].get() if value_21._addressed & (1 << 4) else value_21._fields[4])
                        value_23 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
                        if value_25:
                            value_26 = ""
                        else:
                            value_27 = local_t2p_l11_3de17e38ad_1.get()
                            value_28 = value_27 + "."
                            value_29 = local_t2p_l10_bfb1783f2d_0.get()
                            _stmt_stack[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                            value_32 = value_28 + value_31
                            value_26 = value_32
                        value_33 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_5, value_8, value_9, value_10, value_13, value_16, value_19, value_22, value_26))
                        local_t2p_l12_ce5cecb714_33 = _roots.bind(_Cell(value_33))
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
                    value_35 = _roots.keep(local_t2p_l12_ce5cecb714_33)
                    value_36 = value_35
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

_linked_fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f = False
def fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f"
    global _linked_fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f, unit_ac73ed8aef22, unit_e5097580a892, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14_1e0578a88a_1.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l15_c11a0aeb31_5 = value_5
                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_5)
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
                value_7 = local_t2p_l13_7c5e0b83ce_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                local_t2p_l16_0ee134e0ea_9 = _roots.bind(_Cell(value_9))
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
                        local_t2p_l17_abcbcd630c_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l17_abcbcd630c_11)
                    value_14 = value_13
                local_t2p_l18_8601e4b9fd_14 = value_14
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_14)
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
                    local_t2p_l19_4c1a73dcb3_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l19_4c1a73dcb3_15
                            value_18 = local_t2p_l15_c11a0aeb31_5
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
                                    value_25 = local_t2p_l15_c11a0aeb31_5
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l19_4c1a73dcb3_15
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
                                    local_t2p_l20_414de710bd_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l20_414de710bd_30.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l14_1e0578a88a_1.get()
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = fn_t2p_rt_browser_window_ts_blank_2594____3e36139bda(state, value_33, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l21_5df930dc86_36 = _roots.bind(_Cell(value_36))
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
                                        local_t2p_l22_ac72df1520_37 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_39 = local_t2p_l22_ac72df1520_37
                                                value_40 = local_t2p_l16_0ee134e0ea_9.get()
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
                                                    nonlocal local_t2p_l19_4c1a73dcb3_15, local_t2p_l22_ac72df1520_37
                                                    with _roots.heap.statement_context:
                                                        value_48 = local_t2p_l16_0ee134e0ea_9.get()
                                                        _stmt_stack[-1].append(value_48)
                                                        if value_48 is None:
                                                            raise PortableFault(1, None)
                                                        value_49 = value_48.get()
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = local_t2p_l22_ac72df1520_37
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
                                                        value_56 = _Cell(value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = local_t2p_l21_5df930dc86_36.get()
                                                        _stmt_stack[-1].append(value_57)
                                                        if value_57 is None:
                                                            raise PortableFault(1, None)
                                                        value_58 = value_57.get()
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _Cell(value_59)
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_56, value_60)
                                                        if value_61:
                                                            try:
                                                                value_62 = local_t2p_l16_0ee134e0ea_9.get()
                                                                if value_62 is None:
                                                                    raise PortableFault(1, None)
                                                                value_63 = value_62.get()
                                                                value_64 = local_t2p_l22_ac72df1520_37
                                                                value_65 = value_64
                                                                if math.isnan(value_65):
                                                                    value_65 = 0
                                                                elif math.isinf(value_65):
                                                                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                                                else:
                                                                    value_65 = int(value_65)
                                                                value_66 = int(value_65) & ((1 << 64) - 1)
                                                                if value_66 < 0 or value_66 >= len(value_63.cells):
                                                                    raise PortableFault(1, None)
                                                                value_67 = value_63.cells[value_66].get()
                                                                local_t2p_l21_5df930dc86_36.value = value_67
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_68 = local_t2p_l21_5df930dc86_36.get()
                                                                _stmt_stack[-1].append(value_68)
                                                                if value_68 is None:
                                                                    raise PortableFault(1, None)
                                                                value_69 = value_68.get()
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = (value_69._fields[4].get() if value_69._addressed & (1 << 4) else value_69._fields[4])
                                                                value_71 = local_t2p_l20_414de710bd_30.get()
                                                                _stmt_stack[-1].append(value_71)
                                                                if value_71 is None:
                                                                    raise PortableFault(1, None)
                                                                value_72 = value_71.get()
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = (value_72._fields[5].get() if value_72._addressed & (1 << 5) else value_72._fields[5])
                                                                value_74 = value_70 != value_73
                                                                if value_74:
                                                                    with _roots.heap.statement_context:
                                                                        value_75 = _Cell("t2p: browser Window descriptor kind changed")
                                                                        _stmt_stack[-1].append(value_75)
                                                                        value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_75)
                                                                        _stmt_stack[-1].append(value_76)
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return(None)
                                                                else:
                                                                    pass
                                                            try:
                                                                value_77 = None
                                                                try:
                                                                    value_79 = local_t2p_l21_5df930dc86_36.get()
                                                                    if value_79 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_80 = value_79.get()
                                                                    value_78 = value_80
                                                                except PortableFault as value_81:
                                                                    value_77 = value_81
                                                                    value_78 = None
                                                                value_82 = local_t2p_l20_414de710bd_30.get()
                                                                if value_82 is None:
                                                                    raise PortableFault(1, None)
                                                                value_83 = value_82.get()
                                                                value_84 = (value_83._fields[2].get() if value_83._addressed & (1 << 2) else value_83._fields[2])
                                                                if value_77 is not None:
                                                                    raise value_77
                                                                value_78._cell(5).value = value_84
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            try:
                                                                value_85 = None
                                                                try:
                                                                    value_87 = local_t2p_l21_5df930dc86_36.get()
                                                                    if value_87 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_88 = value_87.get()
                                                                    value_86 = value_88
                                                                except PortableFault as value_89:
                                                                    value_85 = value_89
                                                                    value_86 = None
                                                                value_90 = local_t2p_l20_414de710bd_30.get()
                                                                if value_90 is None:
                                                                    raise PortableFault(1, None)
                                                                value_91 = value_90.get()
                                                                value_92 = (value_91._fields[3].get() if value_91._addressed & (1 << 3) else value_91._fields[3])
                                                                if value_85 is not None:
                                                                    raise value_85
                                                                value_86._cell(6).value = value_92
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            try:
                                                                value_93 = None
                                                                try:
                                                                    value_95 = local_t2p_l21_5df930dc86_36.get()
                                                                    if value_95 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_96 = value_95.get()
                                                                    value_94 = value_96
                                                                except PortableFault as value_97:
                                                                    value_93 = value_97
                                                                    value_94 = None
                                                                value_98 = local_t2p_l20_414de710bd_30.get()
                                                                if value_98 is None:
                                                                    raise PortableFault(1, None)
                                                                value_99 = value_98.get()
                                                                value_100 = (value_99._fields[4].get() if value_99._addressed & (1 << 4) else value_99._fields[4])
                                                                if value_93 is not None:
                                                                    raise value_93
                                                                value_94._cell(7).value = value_100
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
                                                def value_101():
                                                    nonlocal local_t2p_l19_4c1a73dcb3_15, local_t2p_l22_ac72df1520_37
                                                    try:
                                                        value_102 = local_t2p_l22_ac72df1520_37
                                                        value_103 = value_102 + 1.0
                                                        local_t2p_l22_ac72df1520_37 = value_103
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_101()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l18_8601e4b9fd_14
                                    if value_104 is None:
                                        raise PortableFault(1, None)
                                    value_105 = value_104.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = local_t2p_l21_5df930dc86_36.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = value_105.capacity
                                    try:
                                        value_105.cells.append(_Cell(value_106))
                                        value_108 = len(value_105.cells)
                                        value_105.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                                        if value_105.capacity != value_107:
                                            value_105.owner = object()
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
                                value_109 = local_t2p_l19_4c1a73dcb3_15
                                value_110 = value_109 + 1.0
                                local_t2p_l19_4c1a73dcb3_15 = value_110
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
                value_111 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l18_8601e4b9fd_14
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78(state, value_112, value_114)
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

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_556cfd0cb4 = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_556cfd0cb4(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1):
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_556cfd0cb4"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_556cfd0cb4, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5781308b4b8, unit_d79bc5f7d0bd, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_556cfd0cb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_web.runtime.units.runtime_source import browser_timers_d7ba4cf44c as unit_c5781308b4b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_556cfd0cb4 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _roots.keep(Type_t2p_rt_browser_window_ts_BrowserCurrentE_27e1eadadf(value_3))
                        local_t2p_l25_e68f9c066f_4 = _roots.bind(_Cell(value_4))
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
                    value_6 = _roots.keep(local_t2p_l25_e68f9c066f_4)
                    value_7 = value_6
                local_t2p_l26_3953cfda15_7 = _roots.bind(_Cell(value_7))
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
                value_9 = local_t2p_l26_3953cfda15_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_3_ae449254ac(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_3_ae449254ac, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_3_ae449254ac), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                local_t2p_l27_bbe1d21ecf_14 = value_14
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_14)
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
                value_16 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l28_fa5f01525c_22 = value_22
                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_22)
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
                value_24 = local_t2p_l28_fa5f01525c_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(36, [])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_27, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l29_4c5d1997b2_30 = value_30
                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_30)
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
                value_32 = local_t2p_l29_4c5d1997b2_30
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l30_f4b3324412_38 = value_38
                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_38)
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
                value_40 = local_t2p_l30_f4b3324412_38
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_window_ts_unbound_2366____b04b92a782(state, _Cell(argument0))
                    def clone():
                        return value_44()
                    return _Function(fn_t2p_rt_browser_window_ts_unbound_2366____b04b92a782, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_unbound_2366____b04b92a782), (state, ))
                value_45 = _roots.keep(value_44())
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(35, [value_46, value_48])
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_43, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l31_c45a39a612_51 = _roots.bind(_Cell(value_51))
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
                    value_55 = local_t2p_l31_c45a39a612_51.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l31_c45a39a612_51.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l32_adacdc6612_60 = _roots.bind(_Cell(value_60))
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
                value_62 = local_t2p_l32_adacdc6612_60.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_c5781308b4b8.fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760(state, value_63, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l33_2273933e52_66 = value_66
                _roots.scopes[-1].append(local_t2p_l33_2273933e52_66)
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
                value_68 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(0.0)
                _stmt_stack[-1].append(value_69)
                def value_70():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b613293609(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_70()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b613293609, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b613293609), (state, ))
                value_71 = _roots.keep(value_70())
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                def value_73():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_3bc9b04376(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_73()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_3bc9b04376, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_3bc9b04376), (state, ))
                value_74 = _roots.keep(value_73())
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("function EventTarget() { [native code] }")
                _stmt_stack[-1].append(value_76)
                value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_68, value_69, value_72, value_75, value_76)
                _stmt_stack[-1].append(value_77)
                local_t2p_l34_ff37ecc8ca_77 = value_77
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_77)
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
                value_79 = _Cell("Window")
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(0.0)
                _stmt_stack[-1].append(value_80)
                def value_81():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_1a13d10dc2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_81()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_1a13d10dc2, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_1a13d10dc2), (state, ))
                value_82 = _roots.keep(value_81())
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                def value_84():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_5_b8951f55f5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_84()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_b8951f55f5, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_b8951f55f5), (state, ))
                value_85 = _roots.keep(value_84())
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("function Window() { [native code] }")
                _stmt_stack[-1].append(value_87)
                value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_79, value_80, value_83, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l35_b2aa569bbd_88 = value_88
                _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_88)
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
                value_90 = local_t2p_l35_b2aa569bbd_88
                value_91 = value_90.tag
                value_92 = value_91 != 7
                value_93 = value_92
                if not value_92:
                    value_94 = local_t2p_l34_ff37ecc8ca_77
                    value_95 = value_94.tag
                    value_96 = value_95 != 7
                    value_93 = value_96
                if value_93:
                    _stmt_stack.append([])
                    try:
                        value_97 = _Cell("t2p: browser constructor metadata needs its callable storage")
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_97)
                        _stmt_stack[-1].append(value_98)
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
                                value_99 = local_t2p_l32_adacdc6612_60.get()
                                value_100 = local_t2p_l35_b2aa569bbd_88
                                value_101 = local_t2p_l34_ff37ecc8ca_77
                                value_102 = local_t2p_l33_2273933e52_66
                                value_103 = local_t2p_l27_bbe1d21ecf_14
                                value_104 = Type_t2p_rt_browser_window_ts_JsBrowserWindow_ef76766433(value_99, value_100, value_101, value_103, value_102, 0.0, 0.0)
                                local_t2p_l36_817f2a98e4_104 = _roots.bind(_Cell(value_104))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_106 = _roots.keep(local_t2p_l36_817f2a98e4_104)
                            value_107 = value_106
                        _roots.operands[0].append(value_107)
                        return value_107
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
                value_108 = None
                try:
                    value_110 = local_t2p_l35_b2aa569bbd_88
                    if value_110.tag != 7:
                        raise PortableFault(1, None)
                    value_111 = value_110._read(0)
                    if value_111 is None:
                        raise PortableFault(1, None)
                    value_112 = value_111.get()
                    value_109 = value_112
                except PortableFault as value_113:
                    value_108 = value_113
                    value_109 = None
                value_114 = local_t2p_l34_ff37ecc8ca_77
                if value_108 is not None:
                    raise value_108
                value_109._cell(0).value = value_114
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = local_t2p_l35_b2aa569bbd_88
                if value_115.tag != 7:
                    raise PortableFault(1, None)
                value_116 = value_115._read(0)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("prototype")
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l30_f4b3324412_38
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(False)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(False)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(False)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_117, value_118, value_122, value_123, value_124, value_125)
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
                value_127 = local_t2p_l34_ff37ecc8ca_77
                if value_127.tag != 7:
                    raise PortableFault(1, None)
                value_128 = value_127._read(0)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("prototype")
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l28_fa5f01525c_22
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(False)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(False)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(False)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_129, value_130, value_134, value_135, value_136, value_137)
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
                value_139 = local_t2p_l30_f4b3324412_38
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("constructor")
                _stmt_stack[-1].append(value_141)
                value_142 = local_t2p_l35_b2aa569bbd_88
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(False)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(True)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(True)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_140, value_141, value_143, value_144, value_145, value_146)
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
                value_148 = local_t2p_l28_fa5f01525c_22
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("constructor")
                _stmt_stack[-1].append(value_150)
                value_151 = local_t2p_l34_ff37ecc8ca_77
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(False)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(True)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(True)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_149, value_150, value_152, value_153, value_154, value_155)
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
                value_157 = local_t2p_l28_fa5f01525c_22
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("EventTarget.prototype")
                _stmt_stack[-1].append(value_159)
                value_160 = fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f(state, value_158, value_159)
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
                value_161 = local_t2p_l29_4c5d1997b2_30
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("WindowProperties")
                _stmt_stack[-1].append(value_163)
                value_164 = fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f(state, value_162, value_163)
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
                value_165 = local_t2p_l30_f4b3324412_38
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell("Window.prototype")
                _stmt_stack[-1].append(value_167)
                value_168 = fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f(state, value_166, value_167)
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
                value_169 = local_t2p_l35_b2aa569bbd_88
                if value_169.tag != 7:
                    raise PortableFault(1, None)
                value_170 = value_169._read(0)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("Window.constructor")
                _stmt_stack[-1].append(value_172)
                value_173 = fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f(state, value_171, value_172)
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
                value_174 = local_t2p_l34_ff37ecc8ca_77
                if value_174.tag != 7:
                    raise PortableFault(1, None)
                value_175 = value_174._read(0)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("EventTarget.constructor")
                _stmt_stack[-1].append(value_177)
                value_178 = fn_t2p_rt_browser_window_ts_originalPropert_c86360ee7f(state, value_176, value_177)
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
                value_179 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = local_t2p_l24_80c640f929_1.get()
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l32_adacdc6612_60.get()
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = local_t2p_l33_2273933e52_66
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = local_t2p_l34_ff37ecc8ca_77
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l35_b2aa569bbd_88
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                def value_191(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_6_7ae3a92f10(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_192 = capture0.get()
                        value_193 = value_192.clone() if value_192 is not None else None
                        value_194 = _Cell(value_193)
                        value_195 = capture1.get()
                        value_196 = value_195.clone() if value_195 is not None else None
                        value_197 = _Cell(value_196)
                        value_198 = capture2.get()
                        value_199 = _storage._copy_e18b50ad06c684(value_198, True)
                        value_200 = _Cell(value_199)
                        value_201 = capture3.get()
                        value_202 = _Cell(value_201)
                        value_203 = capture4.get()
                        value_204 = _storage._copy_e18b50ad06c684(value_203, True)
                        value_205 = _Cell(value_204)
                        value_206 = capture5.get()
                        value_207 = _storage._copy_e18b50ad06c684(value_206, True)
                        value_208 = _Cell(value_207)
                        return value_191(value_194, value_197, value_200, value_202, value_205, value_208)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_7ae3a92f10, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_7ae3a92f10), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_209 = _roots.keep(value_191(value_180, value_182, value_184, value_186, value_188, value_190))
                local_t2p_l37_91a9f6584d_209 = value_209
                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_209)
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
                value_211 = local_t2p_l31_c45a39a612_51.get()
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = local_t2p_l37_91a9f6584d_209
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                def value_215(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_7_4ecc8d7466(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_216 = capture0.get()
                        value_217 = _Cell(value_216)
                        value_218 = capture1.get()
                        value_219 = value_218.clone() if value_218 is not None else None
                        value_220 = _Cell(value_219)
                        return value_215(value_217, value_220)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_4ecc8d7466, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_4ecc8d7466), (state, capture0, capture1,))
                value_221 = _roots.keep(value_215(value_212, value_214))
                local_t2p_l38_1ba6fabe56_221 = value_221
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_221)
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
                value_223 = None
                try:
                    value_225 = local_t2p_l31_c45a39a612_51.get()
                    if value_225 is None:
                        raise PortableFault(1, None)
                    value_226 = value_225.get()
                    value_224 = value_226
                except PortableFault as value_227:
                    value_223 = value_227
                    value_224 = None
                value_228 = local_t2p_l38_1ba6fabe56_221
                value_229 = _Cell(value_228)
                value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
                value_231 = _Cell(value_230)
                value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(35, [value_229, value_231])
                if value_223 is not None:
                    raise value_223
                value_224._cell(5).value = _storage._store_1ace6f09ebc9cd(value_224._cell(5).value, value_232)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                def value_233():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_7_bb10ed10ec(state, _Cell(argument0))
                    def clone():
                        return value_233()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_bb10ed10ec, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_bb10ed10ec), (state, ))
                value_234 = _roots.keep(value_233())
                local_t2p_l39_f5e4bdac94_234 = _roots.bind(_Cell(value_234))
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
                value_236 = local_t2p_l32_adacdc6612_60.get()
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                def value_238(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_7_716eb0675c(state, capture0, _Cell(argument1))
                    def clone():
                        value_239 = capture0.get()
                        value_240 = _storage._copy_e18b50ad06c684(value_239, True)
                        value_241 = _Cell(value_240)
                        return value_238(value_241)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_716eb0675c, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_716eb0675c), (state, capture0,))
                value_242 = _roots.keep(value_238(value_237))
                local_t2p_l40_8779ef86a9_242 = _roots.bind(_Cell(value_242))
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
                value_244 = _Cell("Window.global")
                _stmt_stack[-1].append(value_244)
                value_245 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_244)
                _stmt_stack[-1].append(value_245)
                local_t2p_l41_2e65edf862_245 = value_245
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_245)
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
                    local_t2p_l42_cf6373f4d7_246 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_248 = local_t2p_l42_cf6373f4d7_246
                            value_249 = local_t2p_l41_2e65edf862_245
                            if value_249 is None:
                                raise PortableFault(1, None)
                            value_250 = value_249.get()
                            value_251 = len(value_250.cells)
                            value_252 = int(value_251) & ((1 << 64) - 1)
                            value_253 = float(value_252)
                            value_254 = value_248 < value_253
                            value_255 = value_254
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_255:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_256 = local_t2p_l41_2e65edf862_245
                                    if value_256 is None:
                                        raise PortableFault(1, None)
                                    value_257 = value_256.get()
                                    value_258 = local_t2p_l42_cf6373f4d7_246
                                    value_259 = value_258
                                    if math.isnan(value_259):
                                        value_259 = 0
                                    elif math.isinf(value_259):
                                        value_259 = ((1 << 64) - 1) if value_259 > 0 else 0
                                    else:
                                        value_259 = int(value_259)
                                    value_260 = int(value_259) & ((1 << 64) - 1)
                                    if value_260 < 0 or value_260 >= len(value_257.cells):
                                        raise PortableFault(1, None)
                                    value_261 = value_257.cells[value_260].get()
                                    local_t2p_l43_afdf41e8b9_261 = _roots.bind(_Cell(value_261))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_263 = local_t2p_l43_afdf41e8b9_261.get()
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _Cell("Window.global")
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = fn_t2p_rt_browser_window_ts_blank_2594____3e36139bda(state, value_264, value_265)
                                    _stmt_stack[-1].append(value_266)
                                    local_t2p_l44_98e87f3811_266 = _roots.bind(_Cell(value_266))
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
                                    value_268 = local_t2p_l43_afdf41e8b9_261.get()
                                    _stmt_stack[-1].append(value_268)
                                    if value_268 is None:
                                        raise PortableFault(1, None)
                                    value_269 = value_268.get()
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = (value_269._fields[0].get() if value_269._addressed & (1 << 0) else value_269._fields[0])
                                    value_271 = value_270 == "globalThis"
                                    if value_271:
                                        def value_272():
                                            nonlocal local_t2p_l42_cf6373f4d7_246
                                            try:
                                                value_273 = None
                                                try:
                                                    value_275 = local_t2p_l44_98e87f3811_266.get()
                                                    if value_275 is None:
                                                        raise PortableFault(1, None)
                                                    value_276 = value_275.get()
                                                    value_274 = value_276
                                                except PortableFault as value_277:
                                                    value_273 = value_277
                                                    value_274 = None
                                                value_278 = local_t2p_l32_adacdc6612_60.get()
                                                if value_273 is not None:
                                                    raise value_273
                                                value_274._cell(1).value = value_278
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_279 = None
                                                try:
                                                    value_281 = local_t2p_l44_98e87f3811_266.get()
                                                    if value_281 is None:
                                                        raise PortableFault(1, None)
                                                    value_282 = value_281.get()
                                                    value_280 = value_282
                                                except PortableFault as value_283:
                                                    value_279 = value_283
                                                    value_280 = None
                                                if value_279 is not None:
                                                    raise value_279
                                                value_280._cell(8).value = ""
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_272()
                                    else:
                                        def value_284():
                                            nonlocal local_t2p_l42_cf6373f4d7_246
                                            with _roots.heap.statement_context:
                                                value_285 = local_t2p_l43_afdf41e8b9_261.get()
                                                _stmt_stack[-1].append(value_285)
                                                if value_285 is None:
                                                    raise PortableFault(1, None)
                                                value_286 = value_285.get()
                                                _stmt_stack[-1].append(value_286)
                                                value_287 = (value_286._fields[5].get() if value_286._addressed & (1 << 5) else value_286._fields[5])
                                                value_288 = value_287
                                                if value_287:
                                                    value_289 = local_t2p_l39_f5e4bdac94_234.get()
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = local_t2p_l43_afdf41e8b9_261.get()
                                                    _stmt_stack[-1].append(value_290)
                                                    if value_290 is None:
                                                        raise PortableFault(1, None)
                                                    value_291 = value_290.get()
                                                    _stmt_stack[-1].append(value_291)
                                                    value_292 = (value_291._fields[0].get() if value_291._addressed & (1 << 0) else value_291._fields[0])
                                                    if value_289 is None:
                                                        raise PortableFault(1, None)
                                                    value_293 = value_289.invoke(value_292)
                                                    value_294 = value_293
                                                    if not value_293:
                                                        value_295 = local_t2p_l43_afdf41e8b9_261.get()
                                                        _stmt_stack[-1].append(value_295)
                                                        if value_295 is None:
                                                            raise PortableFault(1, None)
                                                        value_296 = value_295.get()
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = (value_296._fields[0].get() if value_296._addressed & (1 << 0) else value_296._fields[0])
                                                        value_298 = value_297 == "event"
                                                        value_294 = value_298
                                                    value_288 = value_294
                                                if value_288:
                                                    with _roots.heap.statement_context:
                                                        value_299 = None
                                                        try:
                                                            value_301 = local_t2p_l44_98e87f3811_266.get()
                                                            _stmt_stack[-1].append(value_301)
                                                            if value_301 is None:
                                                                raise PortableFault(1, None)
                                                            value_302 = value_301.get()
                                                            _stmt_stack[-1].append(value_302)
                                                            value_300 = value_302
                                                        except PortableFault as value_303:
                                                            value_299 = value_303
                                                            value_300 = None
                                                        value_304 = local_t2p_l43_afdf41e8b9_261.get()
                                                        _stmt_stack[-1].append(value_304)
                                                        if value_304 is None:
                                                            raise PortableFault(1, None)
                                                        value_305 = value_304.get()
                                                        _stmt_stack[-1].append(value_305)
                                                        value_306 = (value_305._fields[8].get() if value_305._addressed & (1 << 8) else value_305._fields[8])
                                                        value_307 = _Cell(value_306)
                                                        _stmt_stack[-1].append(value_307)
                                                        value_308 = local_t2p_l43_afdf41e8b9_261.get()
                                                        _stmt_stack[-1].append(value_308)
                                                        if value_308 is None:
                                                            raise PortableFault(1, None)
                                                        value_309 = value_308.get()
                                                        _stmt_stack[-1].append(value_309)
                                                        value_310 = (value_309._fields[9].get() if value_309._addressed & (1 << 9) else value_309._fields[9])
                                                        value_311 = _Cell(value_310)
                                                        _stmt_stack[-1].append(value_311)
                                                        value_312 = local_t2p_l43_afdf41e8b9_261.get()
                                                        _stmt_stack[-1].append(value_312)
                                                        if value_312 is None:
                                                            raise PortableFault(1, None)
                                                        value_313 = value_312.get()
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = (value_313._fields[10].get() if value_313._addressed & (1 << 10) else value_313._fields[10])
                                                        value_315 = _Cell(value_314)
                                                        _stmt_stack[-1].append(value_315)
                                                        value_316 = _Cell(False)
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = _Cell(True)
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = local_t2p_l26_3953cfda15_7.get()
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = _Cell(value_318)
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = local_t2p_l32_adacdc6612_60.get()
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = _Cell(value_320)
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = local_t2p_l40_8779ef86a9_242.get()
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = local_t2p_l43_afdf41e8b9_261.get()
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        def value_326(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5, argument6, argument7):
                                                                return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_1f56d19dd1(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                                            def clone():
                                                                value_327 = capture0.get()
                                                                value_328 = _Cell(value_327)
                                                                value_329 = capture1.get()
                                                                value_330 = _storage._copy_e18b50ad06c684(value_329, True)
                                                                value_331 = _Cell(value_330)
                                                                value_332 = capture2.get()
                                                                value_333 = value_332.clone() if value_332 is not None else None
                                                                value_334 = _Cell(value_333)
                                                                value_335 = capture3.get()
                                                                value_336 = _Cell(value_335)
                                                                return value_326(value_328, value_331, value_334, value_336)
                                                            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_1f56d19dd1, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_1f56d19dd1), (state, capture0, capture1, capture2, capture3,))
                                                        value_337 = _roots.keep(value_326(value_319, value_321, value_323, value_325))
                                                        value_338 = _Cell(value_337)
                                                        _stmt_stack[-1].append(value_338)
                                                        value_339 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_307, value_311, value_315, value_316, value_317, value_338)
                                                        _stmt_stack[-1].append(value_339)
                                                        if value_299 is not None:
                                                            raise value_299
                                                        value_300._cell(2).value = value_339
                                                    with _roots.heap.statement_context:
                                                        value_340 = local_t2p_l43_afdf41e8b9_261.get()
                                                        _stmt_stack[-1].append(value_340)
                                                        if value_340 is None:
                                                            raise PortableFault(1, None)
                                                        value_341 = value_340.get()
                                                        _stmt_stack[-1].append(value_341)
                                                        value_342 = (value_341._fields[13].get() if value_341._addressed & (1 << 13) else value_341._fields[13])
                                                        value_343 = value_342 != ""
                                                        if value_343:
                                                            with _roots.heap.statement_context:
                                                                value_344 = None
                                                                try:
                                                                    value_346 = local_t2p_l44_98e87f3811_266.get()
                                                                    _stmt_stack[-1].append(value_346)
                                                                    if value_346 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_347 = value_346.get()
                                                                    _stmt_stack[-1].append(value_347)
                                                                    value_345 = value_347
                                                                except PortableFault as value_348:
                                                                    value_344 = value_348
                                                                    value_345 = None
                                                                value_349 = local_t2p_l43_afdf41e8b9_261.get()
                                                                _stmt_stack[-1].append(value_349)
                                                                if value_349 is None:
                                                                    raise PortableFault(1, None)
                                                                value_350 = value_349.get()
                                                                _stmt_stack[-1].append(value_350)
                                                                value_351 = (value_350._fields[11].get() if value_350._addressed & (1 << 11) else value_350._fields[11])
                                                                value_352 = _Cell(value_351)
                                                                _stmt_stack[-1].append(value_352)
                                                                value_353 = local_t2p_l43_afdf41e8b9_261.get()
                                                                _stmt_stack[-1].append(value_353)
                                                                if value_353 is None:
                                                                    raise PortableFault(1, None)
                                                                value_354 = value_353.get()
                                                                _stmt_stack[-1].append(value_354)
                                                                value_355 = (value_354._fields[12].get() if value_354._addressed & (1 << 12) else value_354._fields[12])
                                                                value_356 = _Cell(value_355)
                                                                _stmt_stack[-1].append(value_356)
                                                                value_357 = local_t2p_l43_afdf41e8b9_261.get()
                                                                _stmt_stack[-1].append(value_357)
                                                                if value_357 is None:
                                                                    raise PortableFault(1, None)
                                                                value_358 = value_357.get()
                                                                _stmt_stack[-1].append(value_358)
                                                                value_359 = (value_358._fields[13].get() if value_358._addressed & (1 << 13) else value_358._fields[13])
                                                                value_360 = _Cell(value_359)
                                                                _stmt_stack[-1].append(value_360)
                                                                value_361 = _Cell(False)
                                                                _stmt_stack[-1].append(value_361)
                                                                value_362 = _Cell(True)
                                                                _stmt_stack[-1].append(value_362)
                                                                value_363 = local_t2p_l31_c45a39a612_51.get()
                                                                _stmt_stack[-1].append(value_363)
                                                                value_364 = _Cell(value_363)
                                                                _stmt_stack[-1].append(value_364)
                                                                value_365 = local_t2p_l40_8779ef86a9_242.get()
                                                                _stmt_stack[-1].append(value_365)
                                                                value_366 = _Cell(value_365)
                                                                _stmt_stack[-1].append(value_366)
                                                                value_367 = local_t2p_l43_afdf41e8b9_261.get()
                                                                _stmt_stack[-1].append(value_367)
                                                                value_368 = _Cell(value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                def value_369(capture0, capture1, capture2):
                                                                    def invoke(argument3, argument4, argument5, argument6):
                                                                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_cbcb018e04(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                    def clone():
                                                                        value_370 = capture0.get()
                                                                        value_371 = _Cell(value_370)
                                                                        value_372 = capture1.get()
                                                                        value_373 = value_372.clone() if value_372 is not None else None
                                                                        value_374 = _Cell(value_373)
                                                                        value_375 = capture2.get()
                                                                        value_376 = _Cell(value_375)
                                                                        return value_369(value_371, value_374, value_376)
                                                                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_cbcb018e04, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_cbcb018e04), (state, capture0, capture1, capture2,))
                                                                value_377 = _roots.keep(value_369(value_364, value_366, value_368))
                                                                value_378 = _Cell(value_377)
                                                                _stmt_stack[-1].append(value_378)
                                                                value_379 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_352, value_356, value_360, value_361, value_362, value_378)
                                                                _stmt_stack[-1].append(value_379)
                                                                if value_344 is not None:
                                                                    raise value_344
                                                                value_345._cell(3).value = value_379
                                                        else:
                                                            pass
                                                    try:
                                                        value_380 = None
                                                        try:
                                                            value_382 = local_t2p_l44_98e87f3811_266.get()
                                                            if value_382 is None:
                                                                raise PortableFault(1, None)
                                                            value_383 = value_382.get()
                                                            value_381 = value_383
                                                        except PortableFault as value_384:
                                                            value_380 = value_384
                                                            value_381 = None
                                                        if value_380 is not None:
                                                            raise value_380
                                                        value_381._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_284()
                                _stmt_stack.append([])
                                try:
                                    value_385 = local_t2p_l31_c45a39a612_51.get()
                                    _stmt_stack[-1].append(value_385)
                                    if value_385 is None:
                                        raise PortableFault(1, None)
                                    value_386 = value_385.get()
                                    _stmt_stack[-1].append(value_386)
                                    value_387 = (value_386._fields[3].get() if value_386._addressed & (1 << 3) else value_386._fields[3])
                                    _stmt_stack[-1].append(value_387)
                                    if value_387 is None:
                                        raise PortableFault(1, None)
                                    value_388 = value_387.get()
                                    _stmt_stack[-1].append(value_388)
                                    value_389 = local_t2p_l44_98e87f3811_266.get()
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = value_388.capacity
                                    try:
                                        value_388.cells.append(_Cell(value_389))
                                        value_391 = len(value_388.cells)
                                        value_388.capacity = value_390 if value_391 <= value_390 else max(value_391, max(1, value_390 * 2))
                                        if value_388.capacity != value_390:
                                            value_388.owner = object()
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
                                value_392 = local_t2p_l42_cf6373f4d7_246
                                value_393 = value_392 + 1.0
                                local_t2p_l42_cf6373f4d7_246 = value_393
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
                        value_394 = local_t2p_l32_adacdc6612_60.get()
                        value_395 = local_t2p_l35_b2aa569bbd_88
                        value_396 = local_t2p_l34_ff37ecc8ca_77
                        value_397 = local_t2p_l33_2273933e52_66
                        value_398 = local_t2p_l27_bbe1d21ecf_14
                        value_399 = Type_t2p_rt_browser_window_ts_JsBrowserWindow_ef76766433(value_394, value_395, value_396, value_398, value_397, 0.0, 0.0)
                        local_t2p_l45_43479e4ff3_399 = _roots.bind(_Cell(value_399))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_401 = _roots.keep(local_t2p_l45_43479e4ff3_399)
                    value_402 = value_401
                _roots.operands[0].append(value_402)
                return value_402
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

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_ac52a4d149 = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_ac52a4d149(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_ac52a4d149"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_ac52a4d149, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_ac52a4d149:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_ac52a4d149 = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l49_dfa465f779_12 = value_12
                _roots.scopes[-1].append(local_t2p_l49_dfa465f779_12)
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
                value_14 = local_t2p_l49_dfa465f779_12
                value_15 = value_14.tag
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
                value_17 = local_t2p_l48_6e13c3f6c3_2.get()
                value_18 = "https://" + value_17
                local_t2p_l50_a93244f920_18 = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l50_a93244f920_18
                value_21 = value_20 + "/"
                local_t2p_l51_495981ac44_21 = value_21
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
                        local_t2p_l52_4223434bf1_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l52_4223434bf1_24)
                    value_27 = value_26
                local_t2p_l53_5fc9cb59f5_27 = value_27
                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_27)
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
                        value_29 = local_t2p_l50_a93244f920_18
                        value_30 = _Cell(value_29)
                        value_31 = _Cell("https:")
                        value_32 = local_t2p_l48_6e13c3f6c3_2.get()
                        value_33 = _Cell(value_32)
                        value_34 = local_t2p_l48_6e13c3f6c3_2.get()
                        value_35 = _Cell(value_34)
                        value_36 = _Cell("")
                        value_37 = _Cell("/")
                        value_38 = _Cell("")
                        value_39 = _Cell("")
                        value_40 = local_t2p_l51_495981ac44_21
                        value_41 = _Cell(value_40)
                        value_42 = _Vector([value_30, value_31, value_33, value_35, value_36, value_37, value_38, value_39, value_41], 9)
                        local_t2p_l54_0591951947_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l54_0591951947_42)
                    value_45 = value_44
                local_t2p_l55_88de113ff7_45 = value_45
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_45)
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
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_9_38334dbef9(state)
                    def clone():
                        return value_47()
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_9_38334dbef9, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_9_38334dbef9), (state, ))
                value_48 = _roots.keep(value_47())
                local_t2p_l56_3eec12e389_48 = value_48
                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_48)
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
                    local_t2p_l57_b6d032597d_49 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_51 = local_t2p_l57_b6d032597d_49
                            value_52 = local_t2p_l53_5fc9cb59f5_27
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
                                    value_59 = local_t2p_l53_5fc9cb59f5_27
                                    if value_59 is None:
                                        raise PortableFault(1, None)
                                    value_60 = value_59.get()
                                    value_61 = local_t2p_l57_b6d032597d_49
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
                                    local_t2p_l58_6c79e4146d_64 = value_64
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_66 = local_t2p_l55_88de113ff7_45
                                    if value_66 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_66.get()
                                    value_68 = local_t2p_l57_b6d032597d_49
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
                                    local_t2p_l59_1390630493_71 = value_71
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l58_6c79e4146d_64
                                    value_74 = "get " + value_73
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = local_t2p_l58_6c79e4146d_64
                                    value_78 = "function get " + value_77
                                    value_79 = value_78 + "() { [native code] }"
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(False)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(True)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l49_dfa465f779_12
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l59_1390630493_71
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    def value_87(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_62ca5eb460(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_88 = capture0.get()
                                            value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                                            value_90 = _Cell(value_89)
                                            value_91 = capture1.get()
                                            value_92 = _Cell(value_91)
                                            return value_87(value_90, value_92)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_62ca5eb460, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_62ca5eb460), (state, capture0, capture1,))
                                    value_93 = _roots.keep(value_87(value_84, value_86))
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_75, value_76, value_80, value_81, value_82, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    local_t2p_l60_9f8a8b22eb_95 = value_95
                                    _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_95)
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
                                    value_97 = local_t2p_l58_6c79e4146d_64
                                    value_98 = value_97 == "origin"
                                    if value_98:
                                        value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_100)
                                        value_99 = value_100
                                    else:
                                        value_101 = local_t2p_l58_6c79e4146d_64
                                        value_102 = "set " + value_101
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l58_6c79e4146d_64
                                        value_106 = "function set " + value_105
                                        value_107 = value_106 + "() { [native code] }"
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(False)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(True)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = local_t2p_l56_3eec12e389_48
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        def value_113(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_806fa20f57(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_114 = capture0.get()
                                                value_115 = value_114.clone() if value_114 is not None else None
                                                value_116 = _Cell(value_115)
                                                return value_113(value_116)
                                            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_806fa20f57, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_806fa20f57), (state, capture0,))
                                        value_117 = _roots.keep(value_113(value_112))
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_103, value_104, value_108, value_109, value_110, value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_99 = value_119
                                    local_t2p_l61_2f58a2b6a6_119 = value_99
                                    _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_119)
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
                                    value_121 = local_t2p_l49_dfa465f779_12
                                    if value_121.tag != 7:
                                        raise PortableFault(1, None)
                                    value_122 = value_121._read(0)
                                    _stmt_stack[-1].append(value_122)
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_123 = value_122.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = (value_123._fields[3].get() if value_123._addressed & (1 << 3) else value_123._fields[3])
                                    _stmt_stack[-1].append(value_124)
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    _stmt_stack[-1].append(value_125)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_126 = local_t2p_l58_6c79e4146d_64
                                            value_127 = _Cell(value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = local_t2p_l60_9f8a8b22eb_95
                                            value_131 = local_t2p_l61_2f58a2b6a6_119
                                            value_132 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_128, value_129, value_130, value_131, True, True, False, False, ""))
                                            local_t2p_l62_b3013a9588_132 = _roots.bind(_Cell(value_132))
                                        value_134 = _roots.keep(local_t2p_l62_b3013a9588_132)
                                        value_135 = value_134
                                    value_136 = value_125.capacity
                                    try:
                                        value_125.cells.append(_Cell(value_135))
                                        value_137 = len(value_125.cells)
                                        value_125.capacity = value_136 if value_137 <= value_136 else max(value_137, max(1, value_136 * 2))
                                        if value_125.capacity != value_136:
                                            value_125.owner = object()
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
                                value_138 = local_t2p_l57_b6d032597d_49
                                value_139 = value_138 + 1.0
                                local_t2p_l57_b6d032597d_49 = value_139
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
                value_140 = local_t2p_l49_dfa465f779_12
                if value_140.tag != 7:
                    raise PortableFault(1, None)
                value_141 = value_140._read(0)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("toString")
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("toString")
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(0.0)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("function toString() { [native code] }")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(False)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(True)
                _stmt_stack[-1].append(value_148)
                value_149 = local_t2p_l49_dfa465f779_12
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = local_t2p_l51_495981ac44_21
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                def value_153(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ce65d1ae13(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_154 = capture0.get()
                        value_155 = _storage._copy_e18b50ad06c684(value_154, True)
                        value_156 = _Cell(value_155)
                        value_157 = capture1.get()
                        value_158 = _Cell(value_157)
                        return value_153(value_156, value_158)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ce65d1ae13, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ce65d1ae13), (state, capture0, capture1,))
                value_159 = _roots.keep(value_153(value_150, value_152))
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_144, value_145, value_146, value_147, value_148, value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(True)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(False)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(False)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_142, value_143, value_162, value_163, value_164, value_165)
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
                value_167 = local_t2p_l49_dfa465f779_12
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = local_t2p_l56_3eec12e389_48
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                def value_171(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_fdde2ffb1d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_172 = capture0.get()
                        value_173 = _storage._copy_e18b50ad06c684(value_172, True)
                        value_174 = _Cell(value_173)
                        value_175 = capture1.get()
                        value_176 = value_175.clone() if value_175 is not None else None
                        value_177 = _Cell(value_176)
                        return value_171(value_174, value_177)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_fdde2ffb1d, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_fdde2ffb1d), (state, capture0, capture1,))
                value_178 = _roots.keep(value_171(value_168, value_170))
                local_t2p_l63_db453540ac_178 = value_178
                _roots.scopes[-1].append(local_t2p_l63_db453540ac_178)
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
                value_180 = local_t2p_l63_db453540ac_178
                value_181 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_181)
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181.get()
                _stmt_stack[-1].append(value_182)
                value_183 = (value_182._fields[0].get() if value_182._addressed & (1 << 0) else value_182._fields[0])
                _stmt_stack[-1].append(value_183)
                if value_180 is None:
                    raise PortableFault(1, None)
                value_184 = value_180.invoke(value_183, True)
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
                value_185 = local_t2p_l63_db453540ac_178
                value_186 = local_t2p_l47_e24738c294_1.get()
                _stmt_stack[-1].append(value_186)
                if value_185 is None:
                    raise PortableFault(1, None)
                value_187 = value_185.invoke(value_186, False)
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

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_128b764a3b = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_128b764a3b(state, local_t2p_l64_adcd6ff785_0) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_128b764a3b"
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_128b764a3b, unit_3e8550d7330a, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_128b764a3b:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_128b764a3b = True
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l64_adcd6ff785_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                local_t2p_l65_f9c133897b_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l65_f9c133897b_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: viewport needs a window")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
                        _stmt_stack[-1].append(value_10)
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
                value_11 = None
                try:
                    value_13 = local_t2p_l64_adcd6ff785_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_967782ef8a(state)
                if value_11 is not None:
                    raise value_11
                value_12._cell(5).value = value_16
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
                value_17 = None
                try:
                    value_19 = local_t2p_l64_adcd6ff785_0.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                value_22 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_5e0c24b903(state)
                if value_17 is not None:
                    raise value_17
                value_18._cell(6).value = value_22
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
                value_23 = _Cell("Window.global")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l66_5e235f308e_24 = _roots.bind(_Cell(value_24))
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
                    local_t2p_l67_c324e1f797_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l67_c324e1f797_25
                            value_28 = local_t2p_l65_f9c133897b_4.get()
                            if value_28.tag != 7:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_27 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_38 = local_t2p_l65_f9c133897b_4.get()
                                    if value_38.tag != 7:
                                        raise PortableFault(1, None)
                                    value_39 = value_38._read(0)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_43 = local_t2p_l67_c324e1f797_25
                                    value_44 = value_43
                                    if math.isnan(value_44):
                                        value_44 = 0
                                    elif math.isinf(value_44):
                                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                    else:
                                        value_44 = int(value_44)
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    if value_45 < 0 or value_45 >= len(value_42.cells):
                                        raise PortableFault(1, None)
                                    value_46 = value_42.cells[value_45].get()
                                    local_t2p_l68_7c1e8a52bd_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l68_7c1e8a52bd_46.get()
                                    _stmt_stack[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = value_50.tag
                                    value_52 = value_51 != 4
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l67_c324e1f797_25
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
                                        value_53()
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
                                    value_54 = local_t2p_l68_7c1e8a52bd_46.get()
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                    if value_56.tag != 4:
                                        raise PortableFault(1, None)
                                    value_57 = value_56._read(0)
                                    local_t2p_l69_b7c6e616fa_57 = value_57
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l69_b7c6e616fa_57
                                    value_60 = value_59 != "innerWidth"
                                    value_61 = value_60
                                    if value_60:
                                        value_62 = local_t2p_l69_b7c6e616fa_57
                                        value_63 = value_62 != "innerHeight"
                                        value_61 = value_63
                                    value_64 = value_61
                                    if value_61:
                                        value_65 = local_t2p_l69_b7c6e616fa_57
                                        value_66 = value_65 != "devicePixelRatio"
                                        value_64 = value_66
                                    if value_64:
                                        def value_67():
                                            nonlocal local_t2p_l67_c324e1f797_25, local_t2p_l69_b7c6e616fa_57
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
                                        value_67()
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
                                        local_t2p_l70_df915044d4_67 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_69 = local_t2p_l70_df915044d4_67
                                                value_70 = local_t2p_l66_5e235f308e_24.get()
                                                if value_70 is None:
                                                    raise PortableFault(1, None)
                                                value_71 = value_70.get()
                                                value_72 = len(value_71.cells)
                                                value_73 = int(value_72) & ((1 << 64) - 1)
                                                value_74 = float(value_73)
                                                value_75 = value_69 < value_74
                                                value_76 = value_75
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_76:
                                                break
                                            try:
                                                def value_77():
                                                    nonlocal local_t2p_l67_c324e1f797_25, local_t2p_l69_b7c6e616fa_57, local_t2p_l70_df915044d4_67
                                                    with _roots.heap.statement_context:
                                                        value_78 = local_t2p_l66_5e235f308e_24.get()
                                                        _stmt_stack[-1].append(value_78)
                                                        if value_78 is None:
                                                            raise PortableFault(1, None)
                                                        value_79 = value_78.get()
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l70_df915044d4_67
                                                        value_81 = value_80
                                                        if math.isnan(value_81):
                                                            value_81 = 0
                                                        elif math.isinf(value_81):
                                                            value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                                        else:
                                                            value_81 = int(value_81)
                                                        value_82 = int(value_81) & ((1 << 64) - 1)
                                                        if value_82 < 0 or value_82 >= len(value_79.cells):
                                                            raise PortableFault(1, None)
                                                        value_83 = value_79.cells[value_82].get()
                                                        _stmt_stack[-1].append(value_83)
                                                        if value_83 is None:
                                                            raise PortableFault(1, None)
                                                        value_84 = value_83.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                                                        value_86 = local_t2p_l69_b7c6e616fa_57
                                                        value_87 = value_85 == value_86
                                                        if value_87:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_88 = local_t2p_l66_5e235f308e_24.get()
                                                                    if value_88 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_89 = value_88.get()
                                                                    value_90 = local_t2p_l70_df915044d4_67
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
                                                                    local_t2p_l71_410ee583b3_93 = value_93
                                                                    _roots.scopes[-1].append(local_t2p_l71_410ee583b3_93)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_95 = None
                                                                    try:
                                                                        value_97 = local_t2p_l68_7c1e8a52bd_46.get()
                                                                        _stmt_stack[-1].append(value_97)
                                                                        if value_97 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_98 = value_97.get()
                                                                        _stmt_stack[-1].append(value_98)
                                                                        value_96 = value_98
                                                                    except PortableFault as value_99:
                                                                        value_95 = value_99
                                                                        value_96 = None
                                                                    value_100 = local_t2p_l71_410ee583b3_93
                                                                    if value_100 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_101 = value_100.get()
                                                                    _stmt_stack[-1].append(value_101)
                                                                    value_102 = (value_101._fields[8].get() if value_101._addressed & (1 << 8) else value_101._fields[8])
                                                                    value_103 = _Cell(value_102)
                                                                    _stmt_stack[-1].append(value_103)
                                                                    value_104 = local_t2p_l71_410ee583b3_93
                                                                    if value_104 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_105 = value_104.get()
                                                                    _stmt_stack[-1].append(value_105)
                                                                    value_106 = (value_105._fields[9].get() if value_105._addressed & (1 << 9) else value_105._fields[9])
                                                                    value_107 = _Cell(value_106)
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = local_t2p_l71_410ee583b3_93
                                                                    if value_108 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_109 = value_108.get()
                                                                    _stmt_stack[-1].append(value_109)
                                                                    value_110 = (value_109._fields[10].get() if value_109._addressed & (1 << 10) else value_109._fields[10])
                                                                    value_111 = _Cell(value_110)
                                                                    _stmt_stack[-1].append(value_111)
                                                                    value_112 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_112)
                                                                    value_113 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_113)
                                                                    value_114 = local_t2p_l64_adcd6ff785_0.get()
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = _Cell(value_114)
                                                                    _stmt_stack[-1].append(value_115)
                                                                    value_116 = local_t2p_l65_f9c133897b_4.get()
                                                                    _stmt_stack[-1].append(value_116)
                                                                    value_117 = _Cell(value_116)
                                                                    _stmt_stack[-1].append(value_117)
                                                                    value_118 = local_t2p_l69_b7c6e616fa_57
                                                                    value_119 = _Cell(value_118)
                                                                    _stmt_stack[-1].append(value_119)
                                                                    def value_120(capture0, capture1, capture2):
                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_4f36781f1b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                        def clone():
                                                                            value_121 = capture0.get()
                                                                            value_122 = _Cell(value_121)
                                                                            value_123 = capture1.get()
                                                                            value_124 = _storage._copy_e18b50ad06c684(value_123, True)
                                                                            value_125 = _Cell(value_124)
                                                                            value_126 = capture2.get()
                                                                            value_127 = _Cell(value_126)
                                                                            return value_120(value_122, value_125, value_127)
                                                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_4f36781f1b, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_4f36781f1b), (state, capture0, capture1, capture2,))
                                                                    value_128 = _roots.keep(value_120(value_115, value_117, value_119))
                                                                    value_129 = _Cell(value_128)
                                                                    _stmt_stack[-1].append(value_129)
                                                                    value_130 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_103, value_107, value_111, value_112, value_113, value_129)
                                                                    _stmt_stack[-1].append(value_130)
                                                                    if value_95 is not None:
                                                                        raise value_95
                                                                    value_96._cell(2).value = value_130
                                                                with _roots.heap.statement_context:
                                                                    value_131 = None
                                                                    try:
                                                                        value_133 = local_t2p_l68_7c1e8a52bd_46.get()
                                                                        _stmt_stack[-1].append(value_133)
                                                                        if value_133 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_134 = value_133.get()
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_132 = value_134
                                                                    except PortableFault as value_135:
                                                                        value_131 = value_135
                                                                        value_132 = None
                                                                    value_136 = local_t2p_l71_410ee583b3_93
                                                                    if value_136 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_137 = value_136.get()
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = (value_137._fields[11].get() if value_137._addressed & (1 << 11) else value_137._fields[11])
                                                                    value_139 = _Cell(value_138)
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = local_t2p_l71_410ee583b3_93
                                                                    if value_140 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_141 = value_140.get()
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = (value_141._fields[12].get() if value_141._addressed & (1 << 12) else value_141._fields[12])
                                                                    value_143 = _Cell(value_142)
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_144 = local_t2p_l71_410ee583b3_93
                                                                    if value_144 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_145 = value_144.get()
                                                                    _stmt_stack[-1].append(value_145)
                                                                    value_146 = (value_145._fields[13].get() if value_145._addressed & (1 << 13) else value_145._fields[13])
                                                                    value_147 = _Cell(value_146)
                                                                    _stmt_stack[-1].append(value_147)
                                                                    value_148 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_148)
                                                                    value_149 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_149)
                                                                    value_150 = local_t2p_l65_f9c133897b_4.get()
                                                                    _stmt_stack[-1].append(value_150)
                                                                    value_151 = _Cell(value_150)
                                                                    _stmt_stack[-1].append(value_151)
                                                                    value_152 = local_t2p_l69_b7c6e616fa_57
                                                                    value_153 = _Cell(value_152)
                                                                    _stmt_stack[-1].append(value_153)
                                                                    def value_154(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_04f41b9cd2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_155 = capture0.get()
                                                                            value_156 = _storage._copy_e18b50ad06c684(value_155, True)
                                                                            value_157 = _Cell(value_156)
                                                                            value_158 = capture1.get()
                                                                            value_159 = _Cell(value_158)
                                                                            return value_154(value_157, value_159)
                                                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_04f41b9cd2, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_04f41b9cd2), (state, capture0, capture1,))
                                                                    value_160 = _roots.keep(value_154(value_151, value_153))
                                                                    value_161 = _Cell(value_160)
                                                                    _stmt_stack[-1].append(value_161)
                                                                    value_162 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_139, value_143, value_147, value_148, value_149, value_161)
                                                                    _stmt_stack[-1].append(value_162)
                                                                    if value_131 is not None:
                                                                        raise value_131
                                                                    value_132._cell(3).value = value_162
                                                                try:
                                                                    value_163 = None
                                                                    try:
                                                                        value_165 = local_t2p_l68_7c1e8a52bd_46.get()
                                                                        if value_165 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_166 = value_165.get()
                                                                        value_164 = value_166
                                                                    except PortableFault as value_167:
                                                                        value_163 = value_167
                                                                        value_164 = None
                                                                    if value_163 is not None:
                                                                        raise value_163
                                                                    value_164._cell(8).value = ""
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                        else:
                                                            pass
                                                value_77()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_168():
                                                    nonlocal local_t2p_l67_c324e1f797_25, local_t2p_l69_b7c6e616fa_57, local_t2p_l70_df915044d4_67
                                                    try:
                                                        value_169 = local_t2p_l70_df915044d4_67
                                                        value_170 = value_169 + 1.0
                                                        local_t2p_l70_df915044d4_67 = value_170
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_168()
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
                                value_171 = local_t2p_l67_c324e1f797_25
                                value_172 = value_171 + 1.0
                                local_t2p_l67_c324e1f797_25 = value_172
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_0ae24731f3 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_2_0ae24731f3(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3, local_t2p_l76_7abea40ec6_4, local_t2p_l77_93acd82ba8_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_2_0ae24731f3"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_0ae24731f3, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_0ae24731f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_0ae24731f3 = True
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3, local_t2p_l76_7abea40ec6_4, local_t2p_l77_93acd82ba8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l76_7abea40ec6_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l76_7abea40ec6_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l76_7abea40ec6_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l73_0c46b7f83c_1.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_16, value_18)
                    value_20 = not (value_19)
                    value_14 = value_20
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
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
                value_23 = local_t2p_l72_8a8b358134_0.get()
                _roots.operands[0].append(value_23)
                return value_23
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

def fn_t2p_rt_browser_window_ts_t2p_static_fn_3_ae449254ac(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_3_ae449254ac"
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l78_74f2c69a00_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                local_t2p_l80_57d75c6e32_5 = value_5
                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_5)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l78_74f2c69a00_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = local_t2p_l79_e582939d8a_1.get()
                if value_7 is not None:
                    raise value_7
                value_8._cell(0).value = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l80_57d75c6e32_5
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b613293609 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b613293609(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b613293609"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b613293609, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b613293609:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_b613293609 = True
    with state._heap.frame(state, (local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: browser EventTarget construction needs its original event protocol")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_3bc9b04376 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_3bc9b04376(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_3bc9b04376"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_3bc9b04376, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_3bc9b04376:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_3bc9b04376 = True
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: browser EventTarget construction needs its original event protocol")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_1a13d10dc2 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_1a13d10dc2(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_1a13d10dc2"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_1a13d10dc2, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_1a13d10dc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_1a13d10dc2 = True
    with state._heap.frame(state, (local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_b8951f55f5 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_5_b8951f55f5(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_5_b8951f55f5"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_b8951f55f5, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_b8951f55f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_b8951f55f5 = True
    with state._heap.frame(state, (local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Window': Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_4f1709a7f1 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_6_4f1709a7f1(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l91_73f9084c56_2, local_t2p_l92_887e886a3b_3, local_t2p_l93_bae8f70828_4, local_t2p_l94_457d2acd90_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_6_4f1709a7f1"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_4f1709a7f1, unit_232313f05355, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_4f1709a7f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_4f1709a7f1 = True
    with state._heap.frame(state, (local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l91_73f9084c56_2, local_t2p_l92_887e886a3b_3, local_t2p_l93_bae8f70828_4, local_t2p_l94_457d2acd90_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l93_bae8f70828_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l93_bae8f70828_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l93_bae8f70828_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l90_7eadb0def4_1.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_16, value_18)
                    value_20 = not (value_19)
                    value_14 = value_20
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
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
                value_23 = local_t2p_l94_457d2acd90_5.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                value_28 = value_27 == 0.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("Failed to execute 'reportError' on 'Window': 1 argument required, but only 0 present.")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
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
                value_31 = local_t2p_l89_8ab40717a2_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l94_457d2acd90_5.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = 0.0
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_36 = value_33.cells[value_35].get()
                _stmt_stack[-1].append(value_36)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_37 = value_31.invoke(value_36)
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
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_7ae3a92f10 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_6_7ae3a92f10(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3, local_t2p_l99_92f082e013_4, local_t2p_l100_b145b592de_5, local_t2p_l101_11840e347f_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_6_7ae3a92f10"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_7ae3a92f10, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_7ae3a92f10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_7ae3a92f10 = True
    with state._heap.frame(state, (local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3, local_t2p_l99_92f082e013_4, local_t2p_l100_b145b592de_5, local_t2p_l101_11840e347f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l101_11840e347f_6.get()
                value_9 = value_8 == "Window"
                if value_9:
                    try:
                        value_10 = local_t2p_l100_b145b592de_5.get()
                        _roots.operands[0].append(value_10)
                        return value_10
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
                value_11 = local_t2p_l101_11840e347f_6.get()
                value_12 = value_11 == "EventTarget"
                if value_12:
                    try:
                        value_13 = local_t2p_l99_92f082e013_4.get()
                        _roots.operands[0].append(value_13)
                        return value_13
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
                value_14 = local_t2p_l101_11840e347f_6.get()
                value_15 = value_14 == "setTimeout"
                if value_15:
                    try:
                        value_16 = local_t2p_l98_fb80d8a83a_3.get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                        _roots.operands[0].append(value_18)
                        return value_18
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
                value_19 = local_t2p_l101_11840e347f_6.get()
                value_20 = value_19 == "clearTimeout"
                if value_20:
                    try:
                        value_21 = local_t2p_l98_fb80d8a83a_3.get()
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                        _roots.operands[0].append(value_23)
                        return value_23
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
                value_24 = local_t2p_l101_11840e347f_6.get()
                value_25 = value_24 == "setInterval"
                if value_25:
                    try:
                        value_26 = local_t2p_l98_fb80d8a83a_3.get()
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                        _roots.operands[0].append(value_28)
                        return value_28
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
                value_29 = local_t2p_l101_11840e347f_6.get()
                value_30 = value_29 == "clearInterval"
                if value_30:
                    try:
                        value_31 = local_t2p_l98_fb80d8a83a_3.get()
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        value_33 = (value_32._fields[5].get() if value_32._addressed & (1 << 5) else value_32._fields[5])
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
                value_34 = local_t2p_l101_11840e347f_6.get()
                value_35 = value_34 == "queueMicrotask"
                if value_35:
                    try:
                        value_36 = local_t2p_l98_fb80d8a83a_3.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
                        _roots.operands[0].append(value_38)
                        return value_38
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
                value_39 = local_t2p_l101_11840e347f_6.get()
                value_40 = value_39 == "reportError"
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = _Cell("reportError")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(1.0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("function reportError() { [native code] }")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(False)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(True)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l95_83189293b8_0.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l97_710aa6b62f_2.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        def value_50(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_window_ts_t2p_static_fn_6_4f1709a7f1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_51 = capture0.get()
                                value_52 = value_51.clone() if value_51 is not None else None
                                value_53 = _Cell(value_52)
                                value_54 = capture1.get()
                                value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                                value_56 = _Cell(value_55)
                                return value_50(value_53, value_56)
                            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_4f1709a7f1, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_4f1709a7f1), (state, capture0, capture1,))
                        value_57 = _roots.keep(value_50(value_47, value_49))
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_41, value_42, value_43, value_44, value_45, value_58)
                        _stmt_stack[-1].append(value_59)
                        _roots.operands[0].append(value_59)
                        return value_59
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
                value_60 = local_t2p_l96_15cb31a92e_1.get()
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l101_11840e347f_6.get()
                if value_60 is None:
                    raise PortableFault(1, None)
                value_62 = value_60.invoke(value_61)
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_4ecc8d7466 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_7_4ecc8d7466(state, local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, local_t2p_l104_7e36effbcb_2) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_7_4ecc8d7466"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_4ecc8d7466, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_4ecc8d7466:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_4ecc8d7466 = True
    with state._heap.frame(state, (local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, local_t2p_l104_7e36effbcb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l105_94afa48e74_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l105_94afa48e74_3
                            value_6 = local_t2p_l102_cfdbf1cea5_0.get()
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
                                    value_15 = local_t2p_l102_cfdbf1cea5_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l105_94afa48e74_3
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
                                    local_t2p_l106_ce297db04e_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l106_ce297db04e_22.get()
                                    _stmt_stack[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l104_7e36effbcb_2.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_27, value_29)
                                    if value_30:
                                        def value_31():
                                            nonlocal local_t2p_l105_94afa48e74_3
                                            with _roots.heap.statement_context:
                                                value_32 = local_t2p_l106_ce297db04e_22.get()
                                                _stmt_stack[-1].append(value_32)
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = (value_33._fields[8].get() if value_33._addressed & (1 << 8) else value_33._fields[8])
                                                value_35 = value_34 == ""
                                                if value_35:
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l106_ce297db04e_22.get()
                                                _stmt_stack[-1].append(value_36)
                                                if value_36 is None:
                                                    raise PortableFault(1, None)
                                                value_37 = value_36.get()
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                                                value_39 = value_38
                                                if not value_38:
                                                    value_40 = local_t2p_l104_7e36effbcb_2.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = value_40.tag
                                                    value_42 = value_41 != 4
                                                    value_39 = value_42
                                                if value_39:
                                                    with _roots.heap.statement_context:
                                                        value_43 = local_t2p_l106_ce297db04e_22.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        if value_43 is None:
                                                            raise PortableFault(1, None)
                                                        value_44 = value_43.get()
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = (value_44._fields[8].get() if value_44._addressed & (1 << 8) else value_44._fields[8])
                                                        value_46 = "t2p: " + value_45
                                                        value_47 = value_46 + " needs its original browser binding"
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_48)
                                                        _stmt_stack[-1].append(value_49)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_50 = None
                                                try:
                                                    value_52 = local_t2p_l106_ce297db04e_22.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    if value_52 is None:
                                                        raise PortableFault(1, None)
                                                    value_53 = value_52.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_51 = value_53
                                                except PortableFault as value_54:
                                                    value_50 = value_54
                                                    value_51 = None
                                                value_55 = local_t2p_l103_c6600a5705_1.get()
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = local_t2p_l104_7e36effbcb_2.get()
                                                _stmt_stack[-1].append(value_56)
                                                if value_56.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_57 = value_56._read(0)
                                                if value_55 is None:
                                                    raise PortableFault(1, None)
                                                value_58 = value_55.invoke(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                if value_50 is not None:
                                                    raise value_50
                                                value_51._cell(1).value = value_58
                                            try:
                                                value_59 = None
                                                try:
                                                    value_61 = local_t2p_l106_ce297db04e_22.get()
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    value_60 = value_62
                                                except PortableFault as value_63:
                                                    value_59 = value_63
                                                    value_60 = None
                                                if value_59 is not None:
                                                    raise value_59
                                                value_60._cell(8).value = ""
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
                                        value_31()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_64 = local_t2p_l105_94afa48e74_3
                                value_65 = value_64 + 1.0
                                local_t2p_l105_94afa48e74_3 = value_65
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

def fn_t2p_rt_browser_window_ts_t2p_static_fn_7_bb10ed10ec(state, local_t2p_l107_4e12ac27c8_0) -> bool:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_7_bb10ed10ec"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l107_4e12ac27c8_0.get()
            value_3 = value_2 == "window"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l107_4e12ac27c8_0.get()
                value_6 = value_5 == "self"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l107_4e12ac27c8_0.get()
                value_9 = value_8 == "frames"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l107_4e12ac27c8_0.get()
                value_12 = value_11 == "parent"
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l107_4e12ac27c8_0.get()
                value_15 = value_14 == "top"
                value_13 = value_15
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l107_4e12ac27c8_0, _leaf_result))

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_716eb0675c = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_7_716eb0675c(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_7_716eb0675c"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_716eb0675c, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_716eb0675c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_716eb0675c = True
    with state._heap.frame(state, (local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l109_9cb708f1bd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l109_9cb708f1bd_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 != 1
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l109_9cb708f1bd_1.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l108_d9cd7b3475_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_12, value_14)
                    value_16 = not (value_15)
                    value_10 = value_16
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_17)
                        _stmt_stack[-1].append(value_18)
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

def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_1f56d19dd1(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l114_c1b047f1d0_4, local_t2p_l115_7d3eede67d_5, local_t2p_l116_1b5eaeac14_6, local_t2p_l117_eddef7ff3e_7):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_1f56d19dd1"
    with state._heap.frame(state, (local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l114_c1b047f1d0_4, local_t2p_l115_7d3eede67d_5, local_t2p_l116_1b5eaeac14_6, local_t2p_l117_eddef7ff3e_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l112_d2555c70f0_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l116_1b5eaeac14_6.get()
                _stmt_stack[-1].append(value_10)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_11 = value_9.invoke(value_10)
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
                value_12 = local_t2p_l113_2af19f2002_3.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                value_15 = value_14 == "event"
                if value_15:
                    value_17 = local_t2p_l110_ea352cdc7a_0.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                    _stmt_stack[-1].append(value_19)
                    value_16 = value_19
                else:
                    value_20 = local_t2p_l111_90fcc95819_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_16 = value_20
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_cbcb018e04 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_cbcb018e04(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_cbcb018e04"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_cbcb018e04, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_cbcb018e04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_cbcb018e04 = True
    with state._heap.frame(state, (local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l119_ee62bc8e3f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l123_b768544202_5.get()
                _stmt_stack[-1].append(value_9)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_10 = value_8.invoke(value_9)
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
                value_11 = local_t2p_l118_0f6ac37989_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l120_83e9545801_2.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l124_90f030d837_6.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_12, value_18, value_23, value_24, value_25, value_26)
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
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_9_38334dbef9 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_9_38334dbef9(state):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_9_38334dbef9"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_9_38334dbef9, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_9_38334dbef9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_9_38334dbef9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: navigation needs a live document owner")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_1)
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_62ca5eb460 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_62ca5eb460(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, local_t2p_l128_3a025aedb1_3, local_t2p_l129_56603719a4_4, local_t2p_l130_57da4bd172_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_62ca5eb460"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_62ca5eb460, unit_232313f05355, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_62ca5eb460:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_62ca5eb460 = True
    with state._heap.frame(state, (local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, local_t2p_l128_3a025aedb1_3, local_t2p_l129_56603719a4_4, local_t2p_l130_57da4bd172_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l129_56603719a4_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l125_dfc203f750_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_8, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l126_a538c967b7_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_16)
                _stmt_stack[-1].append(value_17)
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

def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_806fa20f57(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_806fa20f57"
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l131_8161343142_0.get()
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ce65d1ae13 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ce65d1ae13(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, local_t2p_l141_870182163f_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ce65d1ae13"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ce65d1ae13, unit_232313f05355, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ce65d1ae13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ce65d1ae13 = True
    with state._heap.frame(state, (local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, local_t2p_l141_870182163f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l140_e536a2cffc_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l136_ae846fa7aa_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_8, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l137_81d478ef98_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_16)
                _stmt_stack[-1].append(value_17)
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_850857f0a7 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_850857f0a7(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3, local_t2p_l146_e0c98ecf34_4, local_t2p_l147_f90dc91665_5, local_t2p_l148_6d4368a803_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_850857f0a7"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_850857f0a7, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_850857f0a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_850857f0a7 = True
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3, local_t2p_l146_e0c98ecf34_4, local_t2p_l147_f90dc91665_5, local_t2p_l148_6d4368a803_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l147_f90dc91665_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l143_6d81c35155_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_9, value_11)
                value_13 = not (value_12)
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l144_afba9a0f90_2.get()
                    value_16 = value_15
                    if value_15:
                        value_17 = local_t2p_l147_f90dc91665_5.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = value_17.tag
                        value_19 = value_18 == 0
                        value_20 = value_19
                        if not value_19:
                            value_21 = local_t2p_l147_f90dc91665_5.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = value_21.tag
                            value_23 = value_22 == 1
                            value_20 = value_23
                        value_16 = value_20
                    value_24 = not (value_16)
                    value_14 = value_24
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_25)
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
            try:
                value_27 = local_t2p_l142_7614050236_0.get()
                _roots.operands[0].append(value_27)
                return value_27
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

def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_e45474f1db(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3, local_t2p_l153_32630c5be0_4):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_e45474f1db"
    with state._heap.frame(state, (local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3, local_t2p_l153_32630c5be0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l149_a3697c3e83_0.get()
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_fdde2ffb1d = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_fdde2ffb1d(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_fdde2ffb1d"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_fdde2ffb1d, unit_4d89f1d7a209, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_fdde2ffb1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_fdde2ffb1d = True
    with state._heap.frame(state, (local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l156_cfe87aebb9_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: location owner is missing")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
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
                    local_t2p_l158_d72a5b5a82_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l158_d72a5b5a82_9
                            value_12 = local_t2p_l156_cfe87aebb9_2.get()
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
                                    value_22 = local_t2p_l156_cfe87aebb9_2.get()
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
                                    value_27 = local_t2p_l158_d72a5b5a82_9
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
                                    local_t2p_l159_6525af1b89_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l159_6525af1b89_30)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l159_6525af1b89_30
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = value_34.tag
                                    value_36 = value_35 != 4
                                    value_37 = value_36
                                    if not value_36:
                                        value_38 = local_t2p_l159_6525af1b89_30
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
                                            nonlocal local_t2p_l158_d72a5b5a82_9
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
                                    value_44 = local_t2p_l159_6525af1b89_30
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                                    value_47 = not (value_46)
                                    value_48 = value_47
                                    if not value_47:
                                        value_49 = local_t2p_l159_6525af1b89_30
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = (value_50._fields[7].get() if value_50._addressed & (1 << 7) else value_50._fields[7])
                                        value_48 = value_51
                                    value_52 = value_48
                                    if not value_48:
                                        value_53 = local_t2p_l159_6525af1b89_30
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = (value_54._fields[8].get() if value_54._addressed & (1 << 8) else value_54._fields[8])
                                        value_56 = value_55 == ""
                                        value_52 = value_56
                                    if value_52:
                                        def value_57():
                                            nonlocal local_t2p_l158_d72a5b5a82_9
                                            with _roots.heap.statement_context:
                                                value_58 = _Cell("t2p: expected an unbound location accessor")
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_58)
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
                                        value_62 = local_t2p_l159_6525af1b89_30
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
                                    value_70 = local_t2p_l154_d6377fcd0c_0.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l156_cfe87aebb9_2.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l157_50fb04dc1b_3.get()
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    def value_76(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_850857f0a7(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_77 = capture0.get()
                                            value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                                            value_79 = _Cell(value_78)
                                            value_80 = capture1.get()
                                            value_81 = _storage._copy_e18b50ad06c684(value_80, True)
                                            value_82 = _Cell(value_81)
                                            value_83 = capture2.get()
                                            value_84 = _Cell(value_83)
                                            return value_76(value_79, value_82, value_84)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_850857f0a7, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_850857f0a7), (state, capture0, capture1, capture2,))
                                    value_85 = _roots.keep(value_76(value_71, value_73, value_75))
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_65, value_66, value_67, value_68, value_69, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    if value_60 is not None:
                                        raise value_60
                                    value_61._cell(2).value = value_87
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
                                    value_88 = None
                                    try:
                                        value_90 = local_t2p_l159_6525af1b89_30
                                        if value_90 is None:
                                            raise PortableFault(1, None)
                                        value_91 = value_90.get()
                                        _stmt_stack[-1].append(value_91)
                                        value_89 = value_91
                                    except PortableFault as value_92:
                                        value_88 = value_92
                                        value_89 = None
                                    value_93 = _Cell("set location")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell("function set location() { [native code] }")
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(False)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(True)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l155_a896252f35_1.get()
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    def value_100(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_e45474f1db(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_101 = capture0.get()
                                            value_102 = value_101.clone() if value_101 is not None else None
                                            value_103 = _Cell(value_102)
                                            return value_100(value_103)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_e45474f1db, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_e45474f1db), (state, capture0,))
                                    value_104 = _roots.keep(value_100(value_99))
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_93, value_94, value_95, value_96, value_97, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    if value_88 is not None:
                                        raise value_88
                                    value_89._cell(3).value = value_106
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
                                    value_107 = None
                                    try:
                                        value_109 = local_t2p_l159_6525af1b89_30
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        value_108 = value_110
                                    except PortableFault as value_111:
                                        value_107 = value_111
                                        value_108 = None
                                    if value_107 is not None:
                                        raise value_107
                                    value_108._cell(8).value = ""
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
                                value_112 = local_t2p_l158_d72a5b5a82_9
                                value_113 = value_112 + 1.0
                                local_t2p_l158_d72a5b5a82_9 = value_113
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
                value_114 = _Cell("t2p: location accessor was not observed")
                _stmt_stack[-1].append(value_114)
                value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_114)
                _stmt_stack[-1].append(value_115)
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_4f36781f1b = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_4f36781f1b(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, local_t2p_l164_eedf7b2887_4, local_t2p_l165_e9f40e69ab_5, local_t2p_l166_17780fbaaa_6):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_4f36781f1b"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_4f36781f1b, unit_232313f05355, unit_3e8550d7330a, unit_7b3fe7ddb961, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_4f36781f1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_4f36781f1b = True
    with state._heap.frame(state, (local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, local_t2p_l164_eedf7b2887_4, local_t2p_l165_e9f40e69ab_5, local_t2p_l166_17780fbaaa_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l165_e9f40e69ab_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 != 0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l165_e9f40e69ab_5.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = value_12.tag
                    value_14 = value_13 != 1
                    value_11 = value_14
                value_15 = value_11
                if value_11:
                    value_16 = local_t2p_l165_e9f40e69ab_5.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l161_56399994a4_1.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_17, value_19)
                    value_21 = not (value_20)
                    value_15 = value_21
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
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
                value_24 = local_t2p_l162_8080691cd2_2.get()
                value_25 = value_24 == "innerWidth"
                if value_25:
                    value_27 = local_t2p_l160_dba3228c45_0.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                    value_26 = value_29
                else:
                    value_30 = local_t2p_l162_8080691cd2_2.get()
                    value_31 = value_30 == "innerHeight"
                    if value_31:
                        value_33 = local_t2p_l160_dba3228c45_0.get()
                        _stmt_stack[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
                        value_32 = value_35
                    else:
                        value_36 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_f5c1ccc2e4(state)
                        value_32 = value_36
                    value_26 = value_32
                value_37 = _Cell(value_26)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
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

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_04f41b9cd2 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_04f41b9cd2(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, local_t2p_l171_a234491217_4, local_t2p_l172_329f1406cf_5):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_04f41b9cd2"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_04f41b9cd2, unit_232313f05355, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_04f41b9cd2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_04f41b9cd2 = True
    with state._heap.frame(state, (local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, local_t2p_l171_a234491217_4, local_t2p_l172_329f1406cf_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l171_a234491217_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 7
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l171_a234491217_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l167_539316a31d_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_12, value_14)
                    value_16 = not (value_15)
                    value_10 = value_16
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_17)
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
                value_19 = local_t2p_l171_a234491217_4.get()
                _stmt_stack[-1].append(value_19)
                if value_19.tag != 7:
                    raise PortableFault(1, None)
                value_20 = value_19._read(0)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l168_b0cb593167_1.get()
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l172_329f1406cf_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(0.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_21, value_23, value_28, value_29, value_30, value_31)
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
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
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
