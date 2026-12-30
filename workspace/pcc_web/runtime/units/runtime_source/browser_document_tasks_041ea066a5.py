# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_document_tasks_ts_IdleReq_2df845c45b(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f7461736b735f7473_s49646c65526571756573745f383433"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_expires_ab8a2845f1(self):
        return self._cell(1)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(2)

class Type_t2p_rt_browser_document_tasks_ts_FrameRe_c701bfcabd(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f7461736b735f7473_s4672616d65526571756573745f393237"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(1)

class Type_t2p_rt_browser_document_tasks_ts_JsBrows_252c6eedb4(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f7461736b735f7473_s4a7342726f77736572446f63756d656e745461736b735f393935"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_idleId_f6ad7f8816(self):
        return self._cell(0)

    @property
    def _slot_idle_4fb6234885(self):
        return self._cell(1)

    @property
    def _slot_frameId_f68c2bb40f(self):
        return self._cell(2)

    @property
    def _slot_frames_594cfd2607(self):
        return self._cell(3)

    @property
    def _slot_window_44ff7b02c8(self):
        return self._cell(4)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(5)

    @property
    def _slot_active_9687961165(self):
        return self._cell(6)

    @property
    def _slot_retired_5b720147b6(self):
        return self._cell(7)

_linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39 = False
def fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, local_t2p_l0_f2d30b3280_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("t2p: original document task owner has retired")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_5)
                        _stmt_stack[-1].append(value_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: document scheduling requires original CSP/activity and session ownership")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_11)
                        _stmt_stack[-1].append(value_12)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5 = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1_135d58562b_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = local_t2p_l2_2f5406a576_1.get()
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l3_4724bf89c3_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l3_4724bf89c3_5)
                            value_8 = value_7
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l4_683efe3e44_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l4_683efe3e44_9)
                            value_12 = value_11
                        value_13 = _roots.keep(Type_t2p_rt_browser_document_tasks_ts_JsBrows_252c6eedb4(0.0, value_8, 0.0, value_12, value_3, value_4, False, False))
                        local_t2p_l5_b0cb50bf84_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l5_b0cb50bf84_13)
                    value_16 = value_15
                local_t2p_l6_67104717c4_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l1_135d58562b_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                local_t2p_l7_cf2c831fd4_20 = _roots.bind(_Cell(value_20))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = local_t2p_l1_135d58562b_0.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
                local_t2p_l8_73d7c64049_24 = _roots.bind(_Cell(value_24))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l7_cf2c831fd4_20.get()
                _stmt_stack[-1].append(value_26)
                value_27 = value_26.tag
                value_28 = value_27 != 7
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("t2p: document task owner requires its original Window")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_29)
                        _stmt_stack[-1].append(value_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = local_t2p_l6_67104717c4_16.get()
                        _roots.operands[0].append(value_31)
                        return value_31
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9_48b1474cb7_31 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_33 = local_t2p_l9_48b1474cb7_31
                            value_34 = local_t2p_l7_cf2c831fd4_20.get()
                            if value_34.tag != 7:
                                raise PortableFault(1, None)
                            value_35 = value_34._read(0)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_39 = len(value_38.cells)
                            value_40 = int(value_39) & ((1 << 64) - 1)
                            value_41 = float(value_40)
                            value_42 = value_33 < value_41
                            value_43 = value_42
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_43:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = local_t2p_l7_cf2c831fd4_20.get()
                                    if value_44.tag != 7:
                                        raise PortableFault(1, None)
                                    value_45 = value_44._read(0)
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    value_49 = local_t2p_l9_48b1474cb7_31
                                    value_50 = value_49
                                    if math.isnan(value_50):
                                        value_50 = 0
                                    elif math.isinf(value_50):
                                        value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                    else:
                                        value_50 = int(value_50)
                                    value_51 = int(value_50) & ((1 << 64) - 1)
                                    if value_51 < 0 or value_51 >= len(value_48.cells):
                                        raise PortableFault(1, None)
                                    value_52 = value_48.cells[value_51].get()
                                    local_t2p_l10_bfb1783f2d_52 = _roots.bind(_Cell(value_52))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_54 = local_t2p_l10_bfb1783f2d_52.get()
                                    _stmt_stack[-1].append(value_54)
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = value_56.tag
                                    value_58 = value_57 == 4
                                    if value_58:
                                        def value_59():
                                            nonlocal local_t2p_l9_48b1474cb7_31
                                            try:
                                                value_60 = local_t2p_l10_bfb1783f2d_52.get()
                                                if value_60 is None:
                                                    raise PortableFault(1, None)
                                                value_61 = value_60.get()
                                                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                                if value_62.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_63 = value_62._read(0)
                                                local_t2p_l11_3de17e38ad_63 = value_63
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_65 = local_t2p_l11_3de17e38ad_63
                                                value_66 = value_65 == "setTimeout"
                                                value_67 = value_66
                                                if not value_66:
                                                    value_68 = local_t2p_l11_3de17e38ad_63
                                                    value_69 = value_68 == "setInterval"
                                                    value_67 = value_69
                                                value_70 = value_67
                                                if not value_67:
                                                    value_71 = local_t2p_l11_3de17e38ad_63
                                                    value_72 = value_71 == "queueMicrotask"
                                                    value_70 = value_72
                                                if value_70:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_73 = local_t2p_l11_3de17e38ad_63
                                                            value_74 = value_73 == "setTimeout"
                                                            if value_74:
                                                                value_76 = local_t2p_l8_73d7c64049_24.get()
                                                                _stmt_stack[-1].append(value_76)
                                                                if value_76 is None:
                                                                    raise PortableFault(1, None)
                                                                value_77 = value_76.get()
                                                                _stmt_stack[-1].append(value_77)
                                                                value_78 = (value_77._fields[2].get() if value_77._addressed & (1 << 2) else value_77._fields[2])
                                                                _stmt_stack[-1].append(value_78)
                                                                value_75 = value_78
                                                            else:
                                                                value_79 = local_t2p_l11_3de17e38ad_63
                                                                value_80 = value_79 == "setInterval"
                                                                if value_80:
                                                                    value_82 = local_t2p_l8_73d7c64049_24.get()
                                                                    _stmt_stack[-1].append(value_82)
                                                                    if value_82 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_83 = value_82.get()
                                                                    _stmt_stack[-1].append(value_83)
                                                                    value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_81 = value_84
                                                                else:
                                                                    value_85 = local_t2p_l8_73d7c64049_24.get()
                                                                    _stmt_stack[-1].append(value_85)
                                                                    if value_85 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_86 = value_85.get()
                                                                    _stmt_stack[-1].append(value_86)
                                                                    value_87 = (value_86._fields[6].get() if value_86._addressed & (1 << 6) else value_86._fields[6])
                                                                    _stmt_stack[-1].append(value_87)
                                                                    value_81 = value_87
                                                                value_75 = value_81
                                                            local_t2p_l12_ce5cecb714_87 = value_75
                                                            _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_87)
                                                        with _roots.heap.statement_context:
                                                            value_89 = None
                                                            try:
                                                                value_91 = local_t2p_l10_bfb1783f2d_52.get()
                                                                _stmt_stack[-1].append(value_91)
                                                                if value_91 is None:
                                                                    raise PortableFault(1, None)
                                                                value_92 = value_91.get()
                                                                _stmt_stack[-1].append(value_92)
                                                                value_90 = value_92
                                                            except PortableFault as value_93:
                                                                value_89 = value_93
                                                                value_90 = None
                                                            value_94 = local_t2p_l11_3de17e38ad_63
                                                            value_95 = _Cell(value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = local_t2p_l11_3de17e38ad_63
                                                            value_98 = "function " + value_97
                                                            value_99 = value_98 + "() { [native code] }"
                                                            value_100 = _Cell(value_99)
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = _Cell(False)
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = _Cell(True)
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = local_t2p_l6_67104717c4_16.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = local_t2p_l12_ce5cecb714_87
                                                            value_106 = _Cell(value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            def value_107(capture0, capture1):
                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                    return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                def clone():
                                                                    value_108 = capture0.get()
                                                                    value_109 = _Cell(value_108)
                                                                    value_110 = capture1.get()
                                                                    value_111 = _storage._copy_e18b50ad06c684(value_110, True)
                                                                    value_112 = _Cell(value_111)
                                                                    return value_107(value_109, value_112)
                                                                return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf), (state, capture0, capture1,))
                                                            value_113 = _roots.keep(value_107(value_104, value_106))
                                                            value_114 = _Cell(value_113)
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_95, value_96, value_100, value_101, value_102, value_114)
                                                            _stmt_stack[-1].append(value_115)
                                                            if value_89 is not None:
                                                                raise value_89
                                                            value_90._cell(1).value = value_115
                                                        try:
                                                            value_116 = None
                                                            try:
                                                                value_118 = local_t2p_l10_bfb1783f2d_52.get()
                                                                if value_118 is None:
                                                                    raise PortableFault(1, None)
                                                                value_119 = value_118.get()
                                                                value_117 = value_119
                                                            except PortableFault as value_120:
                                                                value_116 = value_120
                                                                value_117 = None
                                                            if value_116 is not None:
                                                                raise value_116
                                                            value_117._cell(8).value = ""
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_121 = local_t2p_l11_3de17e38ad_63
                                                        value_122 = value_121 == "requestAnimationFrame"
                                                        value_123 = value_122
                                                        if not value_122:
                                                            value_124 = local_t2p_l11_3de17e38ad_63
                                                            value_125 = value_124 == "cancelAnimationFrame"
                                                            value_123 = value_125
                                                        value_126 = value_123
                                                        if not value_123:
                                                            value_127 = local_t2p_l11_3de17e38ad_63
                                                            value_128 = value_127 == "reportError"
                                                            value_126 = value_128
                                                        value_129 = value_126
                                                        if not value_126:
                                                            value_130 = local_t2p_l11_3de17e38ad_63
                                                            value_131 = value_130 == "requestIdleCallback"
                                                            value_129 = value_131
                                                        value_132 = value_129
                                                        if not value_129:
                                                            value_133 = local_t2p_l11_3de17e38ad_63
                                                            value_134 = value_133 == "cancelIdleCallback"
                                                            value_132 = value_134
                                                        if value_132:
                                                            with _roots.heap.statement_context:
                                                                value_135 = None
                                                                try:
                                                                    value_137 = local_t2p_l10_bfb1783f2d_52.get()
                                                                    _stmt_stack[-1].append(value_137)
                                                                    if value_137 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_138 = value_137.get()
                                                                    _stmt_stack[-1].append(value_138)
                                                                    value_136 = value_138
                                                                except PortableFault as value_139:
                                                                    value_135 = value_139
                                                                    value_136 = None
                                                                value_140 = local_t2p_l11_3de17e38ad_63
                                                                value_141 = _Cell(value_140)
                                                                _stmt_stack[-1].append(value_141)
                                                                value_142 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_142)
                                                                value_143 = local_t2p_l11_3de17e38ad_63
                                                                value_144 = "function " + value_143
                                                                value_145 = value_144 + "() { [native code] }"
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = _Cell(False)
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = _Cell(True)
                                                                _stmt_stack[-1].append(value_148)
                                                                value_149 = local_t2p_l2_2f5406a576_1.get()
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = local_t2p_l6_67104717c4_16.get()
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell(value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = local_t2p_l7_cf2c831fd4_20.get()
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = _Cell(value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = local_t2p_l11_3de17e38ad_63
                                                                value_156 = _Cell(value_155)
                                                                _stmt_stack[-1].append(value_156)
                                                                def value_157(capture0, capture1, capture2, capture3):
                                                                    def invoke(argument4, argument5, argument6, argument7):
                                                                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                                                    def clone():
                                                                        value_158 = capture0.get()
                                                                        value_159 = _Cell(value_158)
                                                                        value_160 = capture1.get()
                                                                        value_161 = _Cell(value_160)
                                                                        value_162 = capture2.get()
                                                                        value_163 = _storage._copy_e18b50ad06c684(value_162, True)
                                                                        value_164 = _Cell(value_163)
                                                                        value_165 = capture3.get()
                                                                        value_166 = _Cell(value_165)
                                                                        return value_157(value_159, value_161, value_164, value_166)
                                                                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff), (state, capture0, capture1, capture2, capture3,))
                                                                value_167 = _roots.keep(value_157(value_150, value_152, value_154, value_156))
                                                                value_168 = _Cell(value_167)
                                                                _stmt_stack[-1].append(value_168)
                                                                value_169 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_141, value_142, value_146, value_147, value_148, value_168)
                                                                _stmt_stack[-1].append(value_169)
                                                                if value_135 is not None:
                                                                    raise value_135
                                                                value_136._cell(1).value = value_169
                                                            try:
                                                                value_170 = None
                                                                try:
                                                                    value_172 = local_t2p_l10_bfb1783f2d_52.get()
                                                                    if value_172 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_173 = value_172.get()
                                                                    value_171 = value_173
                                                                except PortableFault as value_174:
                                                                    value_170 = value_174
                                                                    value_171 = None
                                                                if value_170 is not None:
                                                                    raise value_170
                                                                value_171._cell(8).value = ""
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_175 = local_t2p_l11_3de17e38ad_63
                                                                value_176 = value_175 == "closed"
                                                                if value_176:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_177 = _Cell("Window.global")
                                                                            _stmt_stack[-1].append(value_177)
                                                                            value_178 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_177)
                                                                            _stmt_stack[-1].append(value_178)
                                                                            local_t2p_l13_7c5e0b83ce_178 = _roots.bind(_Cell(value_178))
                                                                        with _roots.heap.statement_context:
                                                                            try:
                                                                                local_t2p_l14_1e0578a88a_179 = 0.0
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                while True:
                                                                                    try:
                                                                                        value_181 = local_t2p_l14_1e0578a88a_179
                                                                                        value_182 = local_t2p_l13_7c5e0b83ce_178.get()
                                                                                        if value_182 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_183 = value_182.get()
                                                                                        value_184 = len(value_183.cells)
                                                                                        value_185 = int(value_184) & ((1 << 64) - 1)
                                                                                        value_186 = float(value_185)
                                                                                        value_187 = value_181 < value_186
                                                                                        value_188 = value_187
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    if not value_188:
                                                                                        break
                                                                                    try:
                                                                                        def value_189():
                                                                                            nonlocal local_t2p_l11_3de17e38ad_63, local_t2p_l14_1e0578a88a_179, local_t2p_l9_48b1474cb7_31
                                                                                            with _roots.heap.statement_context:
                                                                                                value_190 = local_t2p_l13_7c5e0b83ce_178.get()
                                                                                                _stmt_stack[-1].append(value_190)
                                                                                                if value_190 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_191 = value_190.get()
                                                                                                _stmt_stack[-1].append(value_191)
                                                                                                value_192 = local_t2p_l14_1e0578a88a_179
                                                                                                value_193 = value_192
                                                                                                if math.isnan(value_193):
                                                                                                    value_193 = 0
                                                                                                elif math.isinf(value_193):
                                                                                                    value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                                                                                                else:
                                                                                                    value_193 = int(value_193)
                                                                                                value_194 = int(value_193) & ((1 << 64) - 1)
                                                                                                if value_194 < 0 or value_194 >= len(value_191.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_195 = value_191.cells[value_194].get()
                                                                                                _stmt_stack[-1].append(value_195)
                                                                                                if value_195 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_196 = value_195.get()
                                                                                                _stmt_stack[-1].append(value_196)
                                                                                                value_197 = (value_196._fields[0].get() if value_196._addressed & (1 << 0) else value_196._fields[0])
                                                                                                value_198 = local_t2p_l11_3de17e38ad_63
                                                                                                value_199 = value_197 == value_198
                                                                                                if value_199:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_200 = local_t2p_l13_7c5e0b83ce_178.get()
                                                                                                            if value_200 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_201 = value_200.get()
                                                                                                            value_202 = local_t2p_l14_1e0578a88a_179
                                                                                                            value_203 = value_202
                                                                                                            if math.isnan(value_203):
                                                                                                                value_203 = 0
                                                                                                            elif math.isinf(value_203):
                                                                                                                value_203 = ((1 << 64) - 1) if value_203 > 0 else 0
                                                                                                            else:
                                                                                                                value_203 = int(value_203)
                                                                                                            value_204 = int(value_203) & ((1 << 64) - 1)
                                                                                                            if value_204 < 0 or value_204 >= len(value_201.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_205 = value_201.cells[value_204].get()
                                                                                                            local_t2p_l15_c11a0aeb31_205 = value_205
                                                                                                            _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_205)
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_207 = local_t2p_l15_c11a0aeb31_205
                                                                                                            if value_207 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_208 = value_207.get()
                                                                                                            _stmt_stack[-1].append(value_208)
                                                                                                            value_209 = (value_208._fields[5].get() if value_208._addressed & (1 << 5) else value_208._fields[5])
                                                                                                            value_210 = not (value_209)
                                                                                                            value_211 = value_210
                                                                                                            if not value_210:
                                                                                                                value_212 = local_t2p_l15_c11a0aeb31_205
                                                                                                                if value_212 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_213 = value_212.get()
                                                                                                                _stmt_stack[-1].append(value_213)
                                                                                                                value_214 = (value_213._fields[10].get() if value_213._addressed & (1 << 10) else value_213._fields[10])
                                                                                                                value_215 = value_214 == ""
                                                                                                                value_211 = value_215
                                                                                                            if value_211:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_216 = _Cell("t2p: original closed descriptor is missing")
                                                                                                                    _stmt_stack[-1].append(value_216)
                                                                                                                    value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_216)
                                                                                                                    _stmt_stack[-1].append(value_217)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_218 = local_t2p_l6_67104717c4_16.get()
                                                                                                                    _stmt_stack[-1].append(value_218)
                                                                                                                    raise _Return(value_218)
                                                                                                            else:
                                                                                                                pass
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_219 = None
                                                                                                            try:
                                                                                                                value_221 = local_t2p_l10_bfb1783f2d_52.get()
                                                                                                                _stmt_stack[-1].append(value_221)
                                                                                                                if value_221 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_222 = value_221.get()
                                                                                                                _stmt_stack[-1].append(value_222)
                                                                                                                value_220 = value_222
                                                                                                            except PortableFault as value_223:
                                                                                                                value_219 = value_223
                                                                                                                value_220 = None
                                                                                                            value_224 = local_t2p_l15_c11a0aeb31_205
                                                                                                            if value_224 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_225 = value_224.get()
                                                                                                            _stmt_stack[-1].append(value_225)
                                                                                                            value_226 = (value_225._fields[8].get() if value_225._addressed & (1 << 8) else value_225._fields[8])
                                                                                                            value_227 = _Cell(value_226)
                                                                                                            _stmt_stack[-1].append(value_227)
                                                                                                            value_228 = local_t2p_l15_c11a0aeb31_205
                                                                                                            if value_228 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_229 = value_228.get()
                                                                                                            _stmt_stack[-1].append(value_229)
                                                                                                            value_230 = (value_229._fields[9].get() if value_229._addressed & (1 << 9) else value_229._fields[9])
                                                                                                            value_231 = _Cell(value_230)
                                                                                                            _stmt_stack[-1].append(value_231)
                                                                                                            value_232 = local_t2p_l15_c11a0aeb31_205
                                                                                                            if value_232 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_233 = value_232.get()
                                                                                                            _stmt_stack[-1].append(value_233)
                                                                                                            value_234 = (value_233._fields[10].get() if value_233._addressed & (1 << 10) else value_233._fields[10])
                                                                                                            value_235 = _Cell(value_234)
                                                                                                            _stmt_stack[-1].append(value_235)
                                                                                                            value_236 = _Cell(False)
                                                                                                            _stmt_stack[-1].append(value_236)
                                                                                                            value_237 = _Cell(True)
                                                                                                            _stmt_stack[-1].append(value_237)
                                                                                                            value_238 = local_t2p_l6_67104717c4_16.get()
                                                                                                            _stmt_stack[-1].append(value_238)
                                                                                                            value_239 = _Cell(value_238)
                                                                                                            _stmt_stack[-1].append(value_239)
                                                                                                            value_240 = local_t2p_l7_cf2c831fd4_20.get()
                                                                                                            _stmt_stack[-1].append(value_240)
                                                                                                            value_241 = _Cell(value_240)
                                                                                                            _stmt_stack[-1].append(value_241)
                                                                                                            def value_242(capture0, capture1):
                                                                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                                                                    return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                                                def clone():
                                                                                                                    value_243 = capture0.get()
                                                                                                                    value_244 = _Cell(value_243)
                                                                                                                    value_245 = capture1.get()
                                                                                                                    value_246 = _storage._copy_e18b50ad06c684(value_245, True)
                                                                                                                    value_247 = _Cell(value_246)
                                                                                                                    return value_242(value_244, value_247)
                                                                                                                return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f), (state, capture0, capture1,))
                                                                                                            value_248 = _roots.keep(value_242(value_239, value_241))
                                                                                                            value_249 = _Cell(value_248)
                                                                                                            _stmt_stack[-1].append(value_249)
                                                                                                            value_250 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_227, value_231, value_235, value_236, value_237, value_249)
                                                                                                            _stmt_stack[-1].append(value_250)
                                                                                                            if value_219 is not None:
                                                                                                                raise value_219
                                                                                                            value_220._cell(2).value = value_250
                                                                                                        try:
                                                                                                            value_251 = None
                                                                                                            try:
                                                                                                                value_253 = local_t2p_l10_bfb1783f2d_52.get()
                                                                                                                if value_253 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_254 = value_253.get()
                                                                                                                value_252 = value_254
                                                                                                            except PortableFault as value_255:
                                                                                                                value_251 = value_255
                                                                                                                value_252 = None
                                                                                                            if value_251 is not None:
                                                                                                                raise value_251
                                                                                                            value_252._cell(8).value = ""
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                else:
                                                                                                    pass
                                                                                        value_189()
                                                                                    except _Continue:
                                                                                        pass
                                                                                    except _Break:
                                                                                        break
                                                                                    try:
                                                                                        def value_256():
                                                                                            nonlocal local_t2p_l11_3de17e38ad_63, local_t2p_l14_1e0578a88a_179, local_t2p_l9_48b1474cb7_31
                                                                                            try:
                                                                                                value_257 = local_t2p_l14_1e0578a88a_179
                                                                                                value_258 = value_257 + 1.0
                                                                                                local_t2p_l14_1e0578a88a_179 = value_258
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_256()
                                                                                    except _Continue:
                                                                                        continue
                                                                                    except _Break:
                                                                                        break
                                                                else:
                                                                    pass
                                        value_59()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_259 = local_t2p_l9_48b1474cb7_31
                                value_260 = value_259 + 1.0
                                local_t2p_l9_48b1474cb7_31 = value_260
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_261 = local_t2p_l6_67104717c4_16.get()
                _roots.operands[0].append(value_261)
                return value_261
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

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d(state, local_t2p_l16_0ee134e0ea_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16_0ee134e0ea_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l16_0ee134e0ea_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: document task activation requires a fresh live owner")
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
                    value_13 = local_t2p_l16_0ee134e0ea_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_12 = value_20
                except PortableFault as value_21:
                    value_11 = value_21
                    value_12 = None
                value_22 = local_t2p_l16_0ee134e0ea_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                if value_11 is not None:
                    raise value_11
                value_12._cell(0).value = value_27
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = None
                try:
                    value_30 = local_t2p_l16_0ee134e0ea_0.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_29 = value_31
                except PortableFault as value_32:
                    value_28 = value_32
                    value_29 = None
                if value_28 is not None:
                    raise value_28
                value_29._cell(6).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, local_t2p_l17_abcbcd630c_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d"
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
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
                value_5 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke():
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208(state, capture0)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_16 = value_9.invoke(value_15)
                _stmt_stack[-1].append(value_16)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_31040d44e5(state, local_t2p_l18_8601e4b9fd_0) -> bool:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_31040d44e5"
    with state._heap.frame(state, (local_t2p_l18_8601e4b9fd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l18_8601e4b9fd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l19_4c1a73dcb3_4 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l18_8601e4b9fd_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l18_8601e4b9fd_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _roots.keep(local_t2p_l19_4c1a73dcb3_4)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885(state, capture0, capture1)
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_15(value_17, value_19)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885), (state, capture0, capture1,))
                value_20 = _roots.keep(value_15(value_12, value_14))
                if value_10 is None:
                    raise PortableFault(1, None)
                value_21 = value_10.invoke(value_20)
                _stmt_stack[-1].append(value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l19_4c1a73dcb3_4.get()
                return value_22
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

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_e89b73076f(state, local_t2p_l20_414de710bd_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_e89b73076f"
    with state._heap.frame(state, (local_t2p_l20_414de710bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l20_414de710bd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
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
                value_5 = local_t2p_l20_414de710bd_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l20_414de710bd_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke():
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e(state, capture0)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_16 = value_9.invoke(value_15)
                _stmt_stack[-1].append(value_16)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21_5df930dc86_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l21_5df930dc86_0.get()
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
                local_t2p_l23_70c7383ef8_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24_80c640f929_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_15 = local_t2p_l24_80c640f929_13
                            value_16 = local_t2p_l23_70c7383ef8_12
                            value_17 = value_15 < value_16
                            value_18 = value_17
                            if value_17:
                                value_19 = local_t2p_l21_5df930dc86_0.get()
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                value_21 = (value_20._fields[7].get() if value_20._addressed & (1 << 7) else value_20._fields[7])
                                value_22 = not (value_21)
                                value_18 = value_22
                            value_23 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_23:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_24 = local_t2p_l21_5df930dc86_0.get()
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    value_28 = local_t2p_l24_80c640f929_13
                                    value_29 = value_28
                                    if math.isnan(value_29):
                                        value_29 = 0
                                    elif math.isinf(value_29):
                                        value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                    else:
                                        value_29 = int(value_29)
                                    value_30 = int(value_29) & ((1 << 64) - 1)
                                    if value_30 < 0 or value_30 >= len(value_27.cells):
                                        raise PortableFault(1, None)
                                    value_31 = value_27.cells[value_30].get()
                                    local_t2p_l25_e68f9c066f_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_31)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_33 = local_t2p_l25_e68f9c066f_31
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                    local_t2p_l26_3953cfda15_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l26_3953cfda15_35)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = None
                                    try:
                                        value_39 = local_t2p_l25_e68f9c066f_31
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_38 = value_40
                                    except PortableFault as value_41:
                                        value_37 = value_41
                                        value_38 = None
                                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_42)
                                    if value_37 is not None:
                                        raise value_37
                                    value_38._cell(1).value = value_42
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_43 = local_t2p_l26_3953cfda15_35
                                    value_44 = value_43.tag
                                    value_45 = value_44 == 0
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l23_70c7383ef8_12, local_t2p_l24_80c640f929_13
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_46()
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
                                    value_47 = local_t2p_l21_5df930dc86_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = (value_48._fields[5].get() if value_48._addressed & (1 << 5) else value_48._fields[5])
                                    _stmt_stack[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[6].get() if value_50._addressed & (1 << 6) else value_50._fields[6])
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l21_5df930dc86_0.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l22_ac72df1520_1.get()
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l26_3953cfda15_35
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    def value_58(capture0, capture1, capture2):
                                        def invoke():
                                            return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420(state, capture0, capture1, capture2)
                                        def clone():
                                            value_59 = capture0.get()
                                            value_60 = _Cell(value_59)
                                            value_61 = capture1.get()
                                            value_62 = _Cell(value_61)
                                            value_63 = capture2.get()
                                            value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                                            value_65 = _Cell(value_64)
                                            return value_58(value_60, value_62, value_65)
                                        return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420), (state, capture0, capture1, capture2,))
                                    value_66 = _roots.keep(value_58(value_53, value_55, value_57))
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_51.invoke(value_66)
                                    _stmt_stack[-1].append(value_67)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_68 = local_t2p_l21_5df930dc86_0.get()
                                    _stmt_stack[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = (value_69._fields[7].get() if value_69._addressed & (1 << 7) else value_69._fields[7])
                                    value_71 = not (value_70)
                                    if value_71:
                                        def value_72():
                                            nonlocal local_t2p_l23_70c7383ef8_12, local_t2p_l24_80c640f929_13
                                            with _roots.heap.statement_context:
                                                value_73 = local_t2p_l21_5df930dc86_0.get()
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_74)
                                        value_72()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_76 = local_t2p_l24_80c640f929_13
                                value_77 = value_76 + 1.0
                                local_t2p_l24_80c640f929_13 = value_77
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
                with _roots.heap.scope_context:
                    try:
                        value_78 = _Vector([], 0)
                        local_t2p_l27_bbe1d21ecf_78 = _roots.bind(_Cell(value_78))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = _roots.keep(local_t2p_l27_bbe1d21ecf_78)
                    value_81 = value_80
                local_t2p_l28_fa5f01525c_81 = value_81
                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_81)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_83 = local_t2p_l23_70c7383ef8_12
                    local_t2p_l29_4c5d1997b2_83 = value_83
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_85 = local_t2p_l29_4c5d1997b2_83
                            value_86 = local_t2p_l21_5df930dc86_0.get()
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            value_88 = (value_87._fields[3].get() if value_87._addressed & (1 << 3) else value_87._fields[3])
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88.get()
                            value_90 = len(value_89.cells)
                            value_91 = int(value_90) & ((1 << 64) - 1)
                            value_92 = float(value_91)
                            value_93 = value_85 < value_92
                            value_94 = value_93
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_94:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l21_5df930dc86_0.get()
                                _stmt_stack[-1].append(value_95)
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = (value_96._fields[3].get() if value_96._addressed & (1 << 3) else value_96._fields[3])
                                _stmt_stack[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = local_t2p_l29_4c5d1997b2_83
                                value_100 = value_99
                                if math.isnan(value_100):
                                    value_100 = 0
                                elif math.isinf(value_100):
                                    value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                else:
                                    value_100 = int(value_100)
                                value_101 = int(value_100) & ((1 << 64) - 1)
                                if value_101 < 0 or value_101 >= len(value_98.cells):
                                    raise PortableFault(1, None)
                                value_102 = value_98.cells[value_101].get()
                                _stmt_stack[-1].append(value_102)
                                if value_102 is None:
                                    raise PortableFault(1, None)
                                value_103 = value_102.get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = (value_103._fields[1].get() if value_103._addressed & (1 << 1) else value_103._fields[1])
                                _stmt_stack[-1].append(value_104)
                                value_105 = value_104.tag
                                value_106 = value_105 != 0
                                if value_106:
                                    with _roots.heap.statement_context:
                                        value_107 = local_t2p_l28_fa5f01525c_81
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = local_t2p_l21_5df930dc86_0.get()
                                        _stmt_stack[-1].append(value_109)
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = (value_110._fields[3].get() if value_110._addressed & (1 << 3) else value_110._fields[3])
                                        _stmt_stack[-1].append(value_111)
                                        if value_111 is None:
                                            raise PortableFault(1, None)
                                        value_112 = value_111.get()
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = local_t2p_l29_4c5d1997b2_83
                                        value_114 = value_113
                                        if math.isnan(value_114):
                                            value_114 = 0
                                        elif math.isinf(value_114):
                                            value_114 = ((1 << 64) - 1) if value_114 > 0 else 0
                                        else:
                                            value_114 = int(value_114)
                                        value_115 = int(value_114) & ((1 << 64) - 1)
                                        if value_115 < 0 or value_115 >= len(value_112.cells):
                                            raise PortableFault(1, None)
                                        value_116 = value_112.cells[value_115].get()
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = value_108.capacity
                                        try:
                                            value_108.cells.append(_Cell(value_116))
                                            value_118 = len(value_108.cells)
                                            value_108.capacity = value_117 if value_118 <= value_117 else max(value_118, max(1, value_117 * 2))
                                            if value_108.capacity != value_117:
                                                value_108.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_119 = local_t2p_l29_4c5d1997b2_83
                                value_120 = value_119 + 1.0
                                local_t2p_l29_4c5d1997b2_83 = value_120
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
            try:
                value_121 = None
                try:
                    value_123 = local_t2p_l21_5df930dc86_0.get()
                    if value_123 is None:
                        raise PortableFault(1, None)
                    value_124 = value_123.get()
                    value_122 = value_124
                except PortableFault as value_125:
                    value_121 = value_125
                    value_122 = None
                value_126 = local_t2p_l28_fa5f01525c_81
                if value_121 is not None:
                    raise value_121
                value_122._cell(3).value = value_126
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694 = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694, unit_302496467c1c, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694 = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l30_f4b3324412_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                local_t2p_l32_adacdc6612_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l32_adacdc6612_6
                value_9 = local_t2p_l31_c45a39a612_1.get()
                value_10 = value_9 > 50.0
                if value_10:
                    value_11 = 50.0
                else:
                    value_12 = local_t2p_l31_c45a39a612_1.get()
                    value_11 = value_12
                value_13 = value_8 + value_11
                local_t2p_l33_2273933e52_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l30_f4b3324412_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                local_t2p_l34_ff37ecc8ca_21 = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l35_b2aa569bbd_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_24 = local_t2p_l35_b2aa569bbd_22
                            value_25 = local_t2p_l34_ff37ecc8ca_21
                            value_26 = value_24 < value_25
                            value_27 = value_26
                            if value_26:
                                value_28 = local_t2p_l30_f4b3324412_0.get()
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                value_30 = (value_29._fields[7].get() if value_29._addressed & (1 << 7) else value_29._fields[7])
                                value_31 = not (value_30)
                                value_27 = value_31
                            value_32 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_33 = local_t2p_l30_f4b3324412_0.get()
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_37 = local_t2p_l35_b2aa569bbd_22
                                    value_38 = value_37
                                    if math.isnan(value_38):
                                        value_38 = 0
                                    elif math.isinf(value_38):
                                        value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                    else:
                                        value_38 = int(value_38)
                                    value_39 = int(value_38) & ((1 << 64) - 1)
                                    if value_39 < 0 or value_39 >= len(value_36.cells):
                                        raise PortableFault(1, None)
                                    value_40 = value_36.cells[value_39].get()
                                    local_t2p_l36_817f2a98e4_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_40)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_42 = local_t2p_l36_817f2a98e4_40
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                                    local_t2p_l37_91a9f6584d_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_44)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l37_91a9f6584d_44
                                    value_47 = value_46.tag
                                    value_48 = value_47 == 0
                                    if value_48:
                                        def value_49():
                                            nonlocal local_t2p_l32_adacdc6612_6, local_t2p_l33_2273933e52_13, local_t2p_l34_ff37ecc8ca_21, local_t2p_l35_b2aa569bbd_22
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_49()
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
                                    value_50 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                                    local_t2p_l38_1ba6fabe56_50 = value_50
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_52 = local_t2p_l36_817f2a98e4_40
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.get()
                                    value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                                    value_55 = value_54 >= 0.0
                                    value_56 = value_55
                                    if value_55:
                                        value_57 = local_t2p_l38_1ba6fabe56_50
                                        value_58 = local_t2p_l36_817f2a98e4_40
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                                        value_61 = value_57 >= value_60
                                        value_56 = value_61
                                    local_t2p_l39_f5e4bdac94_61 = value_56
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l39_f5e4bdac94_61
                                    value_64 = not (value_63)
                                    value_65 = value_64
                                    if value_64:
                                        value_66 = local_t2p_l38_1ba6fabe56_50
                                        value_67 = local_t2p_l33_2273933e52_13
                                        value_68 = value_66 >= value_67
                                        value_65 = value_68
                                    if value_65:
                                        def value_69():
                                            nonlocal local_t2p_l32_adacdc6612_6, local_t2p_l33_2273933e52_13, local_t2p_l34_ff37ecc8ca_21, local_t2p_l35_b2aa569bbd_22, local_t2p_l38_1ba6fabe56_50, local_t2p_l39_f5e4bdac94_61
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_69()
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
                                    value_70 = None
                                    try:
                                        value_72 = local_t2p_l36_817f2a98e4_40
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_71 = value_73
                                    except PortableFault as value_74:
                                        value_70 = value_74
                                        value_71 = None
                                    value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_75)
                                    if value_70 is not None:
                                        raise value_70
                                    value_71._cell(2).value = value_75
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_76 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_76)
                                    local_t2p_l40_8779ef86a9_76 = value_76
                                    _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_76)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_78 = local_t2p_l40_8779ef86a9_76
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell("didTimeout")
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("get didTimeout")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l39_f5e4bdac94_61
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l40_8779ef86a9_76
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    def value_87(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_88 = capture0.get()
                                            value_89 = _Cell(value_88)
                                            value_90 = capture1.get()
                                            value_91 = _storage._copy_e18b50ad06c684(value_90, True)
                                            value_92 = _Cell(value_91)
                                            return value_87(value_89, value_92)
                                        return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e), (state, capture0, capture1,))
                                    value_93 = _roots.keep(value_87(value_84, value_86))
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_81, value_82, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(True)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_79, value_80, value_96, value_98, value_99)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_101 = local_t2p_l40_8779ef86a9_76
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("timeRemaining")
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell("timeRemaining")
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = local_t2p_l30_f4b3324412_0.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l33_2273933e52_13
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = local_t2p_l39_f5e4bdac94_61
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = local_t2p_l40_8779ef86a9_76
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    def value_114(capture0, capture1, capture2, capture3):
                                        def invoke(argument4, argument5):
                                            return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_115 = capture0.get()
                                            value_116 = _Cell(value_115)
                                            value_117 = capture1.get()
                                            value_118 = _Cell(value_117)
                                            value_119 = capture2.get()
                                            value_120 = _Cell(value_119)
                                            value_121 = capture3.get()
                                            value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                                            value_123 = _Cell(value_122)
                                            return value_114(value_116, value_118, value_120, value_123)
                                        return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11), (state, capture0, capture1, capture2, capture3,))
                                    value_124 = _roots.keep(value_114(value_107, value_109, value_111, value_113))
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_104, value_105, value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_102, value_103, value_127)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_129 = local_t2p_l30_f4b3324412_0.get()
                                    _stmt_stack[-1].append(value_129)
                                    if value_129 is None:
                                        raise PortableFault(1, None)
                                    value_130 = value_129.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = (value_130._fields[5].get() if value_130._addressed & (1 << 5) else value_130._fields[5])
                                    _stmt_stack[-1].append(value_131)
                                    if value_131 is None:
                                        raise PortableFault(1, None)
                                    value_132 = value_131.get()
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = (value_132._fields[6].get() if value_132._addressed & (1 << 6) else value_132._fields[6])
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = local_t2p_l30_f4b3324412_0.get()
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = local_t2p_l37_91a9f6584d_44
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = local_t2p_l40_8779ef86a9_76
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    def value_140(capture0, capture1, capture2):
                                        def invoke():
                                            return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6(state, capture0, capture1, capture2)
                                        def clone():
                                            value_141 = capture0.get()
                                            value_142 = _Cell(value_141)
                                            value_143 = capture1.get()
                                            value_144 = _storage._copy_e18b50ad06c684(value_143, True)
                                            value_145 = _Cell(value_144)
                                            value_146 = capture2.get()
                                            value_147 = _storage._copy_e18b50ad06c684(value_146, True)
                                            value_148 = _Cell(value_147)
                                            return value_140(value_142, value_145, value_148)
                                        return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6), (state, capture0, capture1, capture2,))
                                    value_149 = _roots.keep(value_140(value_135, value_137, value_139))
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_150 = value_133.invoke(value_149)
                                    _stmt_stack[-1].append(value_150)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_151 = local_t2p_l30_f4b3324412_0.get()
                                    _stmt_stack[-1].append(value_151)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_152 = value_151.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = (value_152._fields[7].get() if value_152._addressed & (1 << 7) else value_152._fields[7])
                                    value_154 = not (value_153)
                                    if value_154:
                                        def value_155():
                                            nonlocal local_t2p_l32_adacdc6612_6, local_t2p_l33_2273933e52_13, local_t2p_l34_ff37ecc8ca_21, local_t2p_l35_b2aa569bbd_22, local_t2p_l38_1ba6fabe56_50, local_t2p_l39_f5e4bdac94_61
                                            with _roots.heap.statement_context:
                                                value_156 = local_t2p_l30_f4b3324412_0.get()
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = _Cell(value_156)
                                                _stmt_stack[-1].append(value_157)
                                                value_158 = fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_157)
                                        value_155()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_159 = local_t2p_l35_b2aa569bbd_22
                                value_160 = value_159 + 1.0
                                local_t2p_l35_b2aa569bbd_22 = value_160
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
                with _roots.heap.scope_context:
                    try:
                        value_161 = _Vector([], 0)
                        local_t2p_l41_2e65edf862_161 = _roots.bind(_Cell(value_161))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_163 = _roots.keep(local_t2p_l41_2e65edf862_161)
                    value_164 = value_163
                local_t2p_l42_cf6373f4d7_164 = value_164
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_164)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l43_afdf41e8b9_165 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_167 = local_t2p_l43_afdf41e8b9_165
                            value_168 = local_t2p_l30_f4b3324412_0.get()
                            if value_168 is None:
                                raise PortableFault(1, None)
                            value_169 = value_168.get()
                            value_170 = (value_169._fields[1].get() if value_169._addressed & (1 << 1) else value_169._fields[1])
                            if value_170 is None:
                                raise PortableFault(1, None)
                            value_171 = value_170.get()
                            value_172 = len(value_171.cells)
                            value_173 = int(value_172) & ((1 << 64) - 1)
                            value_174 = float(value_173)
                            value_175 = value_167 < value_174
                            value_176 = value_175
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_176:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l30_f4b3324412_0.get()
                                _stmt_stack[-1].append(value_177)
                                if value_177 is None:
                                    raise PortableFault(1, None)
                                value_178 = value_177.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = (value_178._fields[1].get() if value_178._addressed & (1 << 1) else value_178._fields[1])
                                _stmt_stack[-1].append(value_179)
                                if value_179 is None:
                                    raise PortableFault(1, None)
                                value_180 = value_179.get()
                                _stmt_stack[-1].append(value_180)
                                value_181 = local_t2p_l43_afdf41e8b9_165
                                value_182 = value_181
                                if math.isnan(value_182):
                                    value_182 = 0
                                elif math.isinf(value_182):
                                    value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                                else:
                                    value_182 = int(value_182)
                                value_183 = int(value_182) & ((1 << 64) - 1)
                                if value_183 < 0 or value_183 >= len(value_180.cells):
                                    raise PortableFault(1, None)
                                value_184 = value_180.cells[value_183].get()
                                _stmt_stack[-1].append(value_184)
                                if value_184 is None:
                                    raise PortableFault(1, None)
                                value_185 = value_184.get()
                                _stmt_stack[-1].append(value_185)
                                value_186 = (value_185._fields[2].get() if value_185._addressed & (1 << 2) else value_185._fields[2])
                                _stmt_stack[-1].append(value_186)
                                value_187 = value_186.tag
                                value_188 = value_187 != 0
                                if value_188:
                                    with _roots.heap.statement_context:
                                        value_189 = local_t2p_l42_cf6373f4d7_164
                                        if value_189 is None:
                                            raise PortableFault(1, None)
                                        value_190 = value_189.get()
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = local_t2p_l30_f4b3324412_0.get()
                                        _stmt_stack[-1].append(value_191)
                                        if value_191 is None:
                                            raise PortableFault(1, None)
                                        value_192 = value_191.get()
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = (value_192._fields[1].get() if value_192._addressed & (1 << 1) else value_192._fields[1])
                                        _stmt_stack[-1].append(value_193)
                                        if value_193 is None:
                                            raise PortableFault(1, None)
                                        value_194 = value_193.get()
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = local_t2p_l43_afdf41e8b9_165
                                        value_196 = value_195
                                        if math.isnan(value_196):
                                            value_196 = 0
                                        elif math.isinf(value_196):
                                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                        else:
                                            value_196 = int(value_196)
                                        value_197 = int(value_196) & ((1 << 64) - 1)
                                        if value_197 < 0 or value_197 >= len(value_194.cells):
                                            raise PortableFault(1, None)
                                        value_198 = value_194.cells[value_197].get()
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = value_190.capacity
                                        try:
                                            value_190.cells.append(_Cell(value_198))
                                            value_200 = len(value_190.cells)
                                            value_190.capacity = value_199 if value_200 <= value_199 else max(value_200, max(1, value_199 * 2))
                                            if value_190.capacity != value_199:
                                                value_190.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_201 = local_t2p_l43_afdf41e8b9_165
                                value_202 = value_201 + 1.0
                                local_t2p_l43_afdf41e8b9_165 = value_202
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
            try:
                value_203 = None
                try:
                    value_205 = local_t2p_l30_f4b3324412_0.get()
                    if value_205 is None:
                        raise PortableFault(1, None)
                    value_206 = value_205.get()
                    value_204 = value_206
                except PortableFault as value_207:
                    value_203 = value_207
                    value_204 = None
                value_208 = local_t2p_l42_cf6373f4d7_164
                if value_203 is not None:
                    raise value_203
                value_204._cell(1).value = value_208
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b(state, local_t2p_l44_98e87f3811_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b, unit_c5781308b4b8
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b:
        from pcc_web.runtime.units.runtime_source import browser_timers_d7ba4cf44c as unit_c5781308b4b8
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b = True
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l44_98e87f3811_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                if value_4:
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
                value_5 = None
                try:
                    value_7 = local_t2p_l44_98e87f3811_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l45_43479e4ff3_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l45_43479e4ff3_10)
                    value_13 = value_12
                if value_5 is not None:
                    raise value_5
                value_6._cell(3).value = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = None
                try:
                    value_16 = local_t2p_l44_98e87f3811_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l46_1d7e83e9bb_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l46_1d7e83e9bb_19)
                    value_22 = value_21
                if value_14 is not None:
                    raise value_14
                value_15._cell(1).value = value_22
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = None
                try:
                    value_25 = local_t2p_l44_98e87f3811_0.get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                if value_23 is not None:
                    raise value_23
                value_24._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l44_98e87f3811_0.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_29 = value_31
                except PortableFault as value_32:
                    value_28 = value_32
                    value_29 = None
                if value_28 is not None:
                    raise value_28
                value_29._cell(6).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l44_98e87f3811_0.get()
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_c5781308b4b8.fn_t2p_rt_browser_timers_ts_jsBrowserTimers_dc248a899b(state, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3, local_t2p_l51_495981ac44_4, local_t2p_l52_4223434bf1_5):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf = True
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3, local_t2p_l51_495981ac44_4, local_t2p_l52_4223434bf1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l47_e24738c294_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l48_6e13c3f6c3_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l51_495981ac44_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l52_4223434bf1_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_15, value_17, value_19)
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l58_6c79e4146d_5, local_t2p_l59_1390630493_6, local_t2p_l60_9f8a8b22eb_7):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff, unit_232313f05355, unit_302496467c1c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l58_6c79e4146d_5, local_t2p_l59_1390630493_6, local_t2p_l60_9f8a8b22eb_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l59_1390630493_6.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9.tag
                value_11 = value_10 != 0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l59_1390630493_6.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = value_13.tag
                    value_15 = value_14 != 1
                    value_12 = value_15
                value_16 = value_12
                if value_12:
                    value_17 = local_t2p_l59_1390630493_6.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = local_t2p_l55_88de113ff7_2.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_18, value_20)
                    value_22 = not (value_21)
                    value_16 = value_22
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_23)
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
                value_25 = local_t2p_l60_9f8a8b22eb_7.get()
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
                        value_31 = local_t2p_l56_3eec12e389_3.get()
                        value_32 = "Failed to execute '" + value_31
                        value_33 = value_32 + "' on 'Window': 1 argument required, but only 0 present."
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_34)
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
                value_36 = local_t2p_l54_0591951947_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l56_3eec12e389_3.get()
                value_40 = value_39 == "reportError"
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l53_5fc9cb59f5_0.get()
                        _stmt_stack[-1].append(value_41)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = (value_42._fields[5].get() if value_42._addressed & (1 << 5) else value_42._fields[5])
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l60_9f8a8b22eb_7.get()
                        _stmt_stack[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = 0.0
                        if math.isnan(value_46):
                            value_46 = 0
                        elif math.isinf(value_46):
                            value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                        else:
                            value_46 = int(value_46)
                        value_47 = int(value_46) & ((1 << 64) - 1)
                        if value_47 < 0 or value_47 >= len(value_45.cells):
                            raise PortableFault(1, None)
                        value_48 = value_45.cells[value_47].get()
                        _stmt_stack[-1].append(value_48)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_49 = value_43.invoke(value_48)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_51 = local_t2p_l56_3eec12e389_3.get()
                value_52 = value_51 == "cancelIdleCallback"
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l60_9f8a8b22eb_7.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = 0.0
                        if math.isnan(value_55):
                            value_55 = 0
                        elif math.isinf(value_55):
                            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                        else:
                            value_55 = int(value_55)
                        value_56 = int(value_55) & ((1 << 64) - 1)
                        if value_56 < 0 or value_56 >= len(value_54.cells):
                            raise PortableFault(1, None)
                        value_57 = value_54.cells[value_56].get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_58)
                        local_t2p_l61_2f58a2b6a6_59 = value_59
                    except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l62_b3013a9588_60 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_62 = local_t2p_l62_b3013a9588_60
                                    value_63 = local_t2p_l54_0591951947_1.get()
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    value_67 = len(value_66.cells)
                                    value_68 = int(value_67) & ((1 << 64) - 1)
                                    value_69 = float(value_68)
                                    value_70 = value_62 < value_69
                                    value_71 = value_70
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_71:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_72 = local_t2p_l54_0591951947_1.get()
                                        _stmt_stack[-1].append(value_72)
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                                        _stmt_stack[-1].append(value_74)
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = local_t2p_l62_b3013a9588_60
                                        value_77 = value_76
                                        if math.isnan(value_77):
                                            value_77 = 0
                                        elif math.isinf(value_77):
                                            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                        else:
                                            value_77 = int(value_77)
                                        value_78 = int(value_77) & ((1 << 64) - 1)
                                        if value_78 < 0 or value_78 >= len(value_75.cells):
                                            raise PortableFault(1, None)
                                        value_79 = value_75.cells[value_78].get()
                                        _stmt_stack[-1].append(value_79)
                                        if value_79 is None:
                                            raise PortableFault(1, None)
                                        value_80 = value_79.get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                                        value_82 = local_t2p_l61_2f58a2b6a6_59
                                        value_83 = value_81 == value_82
                                        if value_83:
                                            def value_84():
                                                nonlocal local_t2p_l61_2f58a2b6a6_59, local_t2p_l62_b3013a9588_60
                                                with _roots.heap.statement_context:
                                                    value_85 = None
                                                    try:
                                                        value_87 = local_t2p_l54_0591951947_1.get()
                                                        _stmt_stack[-1].append(value_87)
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = (value_88._fields[1].get() if value_88._addressed & (1 << 1) else value_88._fields[1])
                                                        _stmt_stack[-1].append(value_89)
                                                        if value_89 is None:
                                                            raise PortableFault(1, None)
                                                        value_90 = value_89.get()
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = local_t2p_l62_b3013a9588_60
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
                                                        _stmt_stack[-1].append(value_94)
                                                        if value_94 is None:
                                                            raise PortableFault(1, None)
                                                        value_95 = value_94.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        value_86 = value_95
                                                    except PortableFault as value_96:
                                                        value_85 = value_96
                                                        value_86 = None
                                                    value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                    _stmt_stack[-1].append(value_97)
                                                    if value_85 is not None:
                                                        raise value_85
                                                    value_86._cell(2).value = value_97
                                            value_84()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_98 = local_t2p_l62_b3013a9588_60
                                        value_99 = value_98 + 1.0
                                        local_t2p_l62_b3013a9588_60 = value_99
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
                        value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_100)
                        _roots.operands[0].append(value_100)
                        return value_100
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l56_3eec12e389_3.get()
                value_102 = value_101 == "requestIdleCallback"
                if value_102:
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l60_9f8a8b22eb_7.get()
                        _stmt_stack[-1].append(value_103)
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = 0.0
                        if math.isnan(value_105):
                            value_105 = 0
                        elif math.isinf(value_105):
                            value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                        else:
                            value_105 = int(value_105)
                        value_106 = int(value_105) & ((1 << 64) - 1)
                        if value_106 < 0 or value_106 >= len(value_104.cells):
                            raise PortableFault(1, None)
                        value_107 = value_104.cells[value_106].get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_108)
                        value_110 = not (value_109)
                        if value_110:
                            _stmt_stack.append([])
                            try:
                                value_111 = _Cell("Failed to execute 'requestIdleCallback' on 'Window': The callback provided as parameter 1 is not a function.")
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_111)
                                _stmt_stack[-1].append(value_112)
                                _roots.operands[0].append(value_112)
                                return value_112
                            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l63_db453540ac_112 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_114 = local_t2p_l60_9f8a8b22eb_7.get()
                        _stmt_stack[-1].append(value_114)
                        if value_114 is None:
                            raise PortableFault(1, None)
                        value_115 = value_114.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = len(value_115.cells)
                        value_117 = int(value_116) & ((1 << 64) - 1)
                        value_118 = float(value_117)
                        value_119 = value_118 > 1.0
                        value_120 = value_119
                        if value_119:
                            value_121 = local_t2p_l60_9f8a8b22eb_7.get()
                            _stmt_stack[-1].append(value_121)
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = 1.0
                            if math.isnan(value_123):
                                value_123 = 0
                            elif math.isinf(value_123):
                                value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                            else:
                                value_123 = int(value_123)
                            value_124 = int(value_123) & ((1 << 64) - 1)
                            if value_124 < 0 or value_124 >= len(value_122.cells):
                                raise PortableFault(1, None)
                            value_125 = value_122.cells[value_124].get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = value_125.tag
                            value_127 = value_126 != 0
                            value_120 = value_127
                        value_128 = value_120
                        if value_120:
                            value_129 = local_t2p_l60_9f8a8b22eb_7.get()
                            _stmt_stack[-1].append(value_129)
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = 1.0
                            if math.isnan(value_131):
                                value_131 = 0
                            elif math.isinf(value_131):
                                value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                            else:
                                value_131 = int(value_131)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            if value_132 < 0 or value_132 >= len(value_130.cells):
                                raise PortableFault(1, None)
                            value_133 = value_130.cells[value_132].get()
                            _stmt_stack[-1].append(value_133)
                            value_134 = value_133.tag
                            value_135 = value_134 != 1
                            value_128 = value_135
                        if value_128:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_136 = local_t2p_l60_9f8a8b22eb_7.get()
                                    _stmt_stack[-1].append(value_136)
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = 1.0
                                    if math.isnan(value_138):
                                        value_138 = 0
                                    elif math.isinf(value_138):
                                        value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                    else:
                                        value_138 = int(value_138)
                                    value_139 = int(value_138) & ((1 << 64) - 1)
                                    if value_139 < 0 or value_139 >= len(value_137.cells):
                                        raise PortableFault(1, None)
                                    value_140 = value_137.cells[value_139].get()
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = value_140.tag
                                    value_142 = value_141 != 7
                                    if value_142:
                                        def value_143():
                                            nonlocal local_t2p_l63_db453540ac_112
                                            with _roots.heap.statement_context:
                                                value_144 = _Cell("Failed to execute 'requestIdleCallback' on 'Window': The provided value is not of type 'IdleRequestOptions'.")
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_144)
                                                _stmt_stack[-1].append(value_145)
                                                _roots.operands[0].append(value_145)
                                                return (value_145,)
                                        _forwarded = value_143()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_146 = local_t2p_l60_9f8a8b22eb_7.get()
                                    _stmt_stack[-1].append(value_146)
                                    if value_146 is None:
                                        raise PortableFault(1, None)
                                    value_147 = value_146.get()
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = 1.0
                                    if math.isnan(value_148):
                                        value_148 = 0
                                    elif math.isinf(value_148):
                                        value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                    else:
                                        value_148 = int(value_148)
                                    value_149 = int(value_148) & ((1 << 64) - 1)
                                    if value_149 < 0 or value_149 >= len(value_147.cells):
                                        raise PortableFault(1, None)
                                    value_150 = value_147.cells[value_149].get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell("timeout")
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_151, value_152)
                                    _stmt_stack[-1].append(value_153)
                                    local_t2p_l64_adcd6ff785_153 = _roots.bind(_Cell(value_153))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_155 = local_t2p_l64_adcd6ff785_153.get()
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = value_155.tag
                                    value_157 = value_156 != 0
                                    if value_157:
                                        def value_158():
                                            nonlocal local_t2p_l63_db453540ac_112
                                            with _roots.heap.statement_context:
                                                value_159 = local_t2p_l64_adcd6ff785_153.get()
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = _Cell(value_159)
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_160)
                                                local_t2p_l63_db453540ac_112 = value_161
                                        value_158()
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
                        value_162 = local_t2p_l54_0591951947_1.get()
                        if value_162 is None:
                            raise PortableFault(1, None)
                        value_163 = value_162.get()
                        value_164 = (value_163._fields[0].get() if value_163._addressed & (1 << 0) else value_163._fields[0])
                        value_165 = value_164 + 1.0
                        local_t2p_l65_f9c133897b_165 = value_165
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_167 = None
                        try:
                            value_169 = local_t2p_l54_0591951947_1.get()
                            if value_169 is None:
                                raise PortableFault(1, None)
                            value_170 = value_169.get()
                            value_168 = value_170
                        except PortableFault as value_171:
                            value_167 = value_171
                            value_168 = None
                        value_172 = local_t2p_l65_f9c133897b_165
                        if value_167 is not None:
                            raise value_167
                        value_168._cell(0).value = value_172
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_173 = local_t2p_l54_0591951947_1.get()
                        _stmt_stack[-1].append(value_173)
                        if value_173 is None:
                            raise PortableFault(1, None)
                        value_174 = value_173.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = (value_174._fields[7].get() if value_174._addressed & (1 << 7) else value_174._fields[7])
                        value_176 = not (value_175)
                        if value_176:
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l54_0591951947_1.get()
                                _stmt_stack[-1].append(value_177)
                                if value_177 is None:
                                    raise PortableFault(1, None)
                                value_178 = value_177.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = (value_178._fields[1].get() if value_178._addressed & (1 << 1) else value_178._fields[1])
                                _stmt_stack[-1].append(value_179)
                                if value_179 is None:
                                    raise PortableFault(1, None)
                                value_180 = value_179.get()
                                _stmt_stack[-1].append(value_180)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_181 = local_t2p_l65_f9c133897b_165
                                        value_182 = local_t2p_l60_9f8a8b22eb_7.get()
                                        _stmt_stack[-1].append(value_182)
                                        if value_182 is None:
                                            raise PortableFault(1, None)
                                        value_183 = value_182.get()
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = 0.0
                                        if math.isnan(value_184):
                                            value_184 = 0
                                        elif math.isinf(value_184):
                                            value_184 = ((1 << 64) - 1) if value_184 > 0 else 0
                                        else:
                                            value_184 = int(value_184)
                                        value_185 = int(value_184) & ((1 << 64) - 1)
                                        if value_185 < 0 or value_185 >= len(value_183.cells):
                                            raise PortableFault(1, None)
                                        value_186 = value_183.cells[value_185].get()
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = local_t2p_l63_db453540ac_112
                                        value_188 = value_187 == 0.0
                                        if value_188:
                                            value_190 = -(1.0)
                                            value_189 = value_190
                                        else:
                                            value_191 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                                            value_192 = local_t2p_l63_db453540ac_112
                                            value_193 = value_191 + value_192
                                            value_189 = value_193
                                        value_194 = _roots.keep(Type_t2p_rt_browser_document_tasks_ts_IdleReq_2df845c45b(value_181, value_189, value_186))
                                        local_t2p_l66_5e235f308e_194 = _roots.bind(_Cell(value_194))
                                    value_196 = _roots.keep(local_t2p_l66_5e235f308e_194)
                                    value_197 = value_196
                                value_198 = value_180.capacity
                                try:
                                    value_180.cells.append(_Cell(value_197))
                                    value_199 = len(value_180.cells)
                                    value_180.capacity = value_198 if value_199 <= value_198 else max(value_199, max(1, value_198 * 2))
                                    if value_180.capacity != value_198:
                                        value_180.owner = object()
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
                        value_200 = local_t2p_l65_f9c133897b_165
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_201)
                        _stmt_stack[-1].append(value_202)
                        _roots.operands[0].append(value_202)
                        return value_202
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_203 = local_t2p_l56_3eec12e389_3.get()
                value_204 = value_203 == "cancelAnimationFrame"
                if value_204:
                    _stmt_stack.append([])
                    try:
                        value_205 = local_t2p_l60_9f8a8b22eb_7.get()
                        _stmt_stack[-1].append(value_205)
                        if value_205 is None:
                            raise PortableFault(1, None)
                        value_206 = value_205.get()
                        _stmt_stack[-1].append(value_206)
                        value_207 = 0.0
                        if math.isnan(value_207):
                            value_207 = 0
                        elif math.isinf(value_207):
                            value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                        else:
                            value_207 = int(value_207)
                        value_208 = int(value_207) & ((1 << 64) - 1)
                        if value_208 < 0 or value_208 >= len(value_206.cells):
                            raise PortableFault(1, None)
                        value_209 = value_206.cells[value_208].get()
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_210)
                        local_t2p_l67_c324e1f797_211 = value_211
                    except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l68_7c1e8a52bd_212 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_214 = local_t2p_l68_7c1e8a52bd_212
                                    value_215 = local_t2p_l54_0591951947_1.get()
                                    if value_215 is None:
                                        raise PortableFault(1, None)
                                    value_216 = value_215.get()
                                    value_217 = (value_216._fields[3].get() if value_216._addressed & (1 << 3) else value_216._fields[3])
                                    if value_217 is None:
                                        raise PortableFault(1, None)
                                    value_218 = value_217.get()
                                    value_219 = len(value_218.cells)
                                    value_220 = int(value_219) & ((1 << 64) - 1)
                                    value_221 = float(value_220)
                                    value_222 = value_214 < value_221
                                    value_223 = value_222
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_223:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_224 = local_t2p_l54_0591951947_1.get()
                                        _stmt_stack[-1].append(value_224)
                                        if value_224 is None:
                                            raise PortableFault(1, None)
                                        value_225 = value_224.get()
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = (value_225._fields[3].get() if value_225._addressed & (1 << 3) else value_225._fields[3])
                                        _stmt_stack[-1].append(value_226)
                                        if value_226 is None:
                                            raise PortableFault(1, None)
                                        value_227 = value_226.get()
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = local_t2p_l68_7c1e8a52bd_212
                                        value_229 = value_228
                                        if math.isnan(value_229):
                                            value_229 = 0
                                        elif math.isinf(value_229):
                                            value_229 = ((1 << 64) - 1) if value_229 > 0 else 0
                                        else:
                                            value_229 = int(value_229)
                                        value_230 = int(value_229) & ((1 << 64) - 1)
                                        if value_230 < 0 or value_230 >= len(value_227.cells):
                                            raise PortableFault(1, None)
                                        value_231 = value_227.cells[value_230].get()
                                        _stmt_stack[-1].append(value_231)
                                        if value_231 is None:
                                            raise PortableFault(1, None)
                                        value_232 = value_231.get()
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = (value_232._fields[0].get() if value_232._addressed & (1 << 0) else value_232._fields[0])
                                        value_234 = local_t2p_l67_c324e1f797_211
                                        value_235 = value_233 == value_234
                                        if value_235:
                                            def value_236():
                                                nonlocal local_t2p_l67_c324e1f797_211, local_t2p_l68_7c1e8a52bd_212
                                                with _roots.heap.statement_context:
                                                    value_237 = None
                                                    try:
                                                        value_239 = local_t2p_l54_0591951947_1.get()
                                                        _stmt_stack[-1].append(value_239)
                                                        if value_239 is None:
                                                            raise PortableFault(1, None)
                                                        value_240 = value_239.get()
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = (value_240._fields[3].get() if value_240._addressed & (1 << 3) else value_240._fields[3])
                                                        _stmt_stack[-1].append(value_241)
                                                        if value_241 is None:
                                                            raise PortableFault(1, None)
                                                        value_242 = value_241.get()
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = local_t2p_l68_7c1e8a52bd_212
                                                        value_244 = value_243
                                                        if math.isnan(value_244):
                                                            value_244 = 0
                                                        elif math.isinf(value_244):
                                                            value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
                                                        else:
                                                            value_244 = int(value_244)
                                                        value_245 = int(value_244) & ((1 << 64) - 1)
                                                        if value_245 < 0 or value_245 >= len(value_242.cells):
                                                            raise PortableFault(1, None)
                                                        value_246 = value_242.cells[value_245].get()
                                                        _stmt_stack[-1].append(value_246)
                                                        if value_246 is None:
                                                            raise PortableFault(1, None)
                                                        value_247 = value_246.get()
                                                        _stmt_stack[-1].append(value_247)
                                                        value_238 = value_247
                                                    except PortableFault as value_248:
                                                        value_237 = value_248
                                                        value_238 = None
                                                    value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                    _stmt_stack[-1].append(value_249)
                                                    if value_237 is not None:
                                                        raise value_237
                                                    value_238._cell(1).value = value_249
                                            value_236()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_250 = local_t2p_l68_7c1e8a52bd_212
                                        value_251 = value_250 + 1.0
                                        local_t2p_l68_7c1e8a52bd_212 = value_251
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
                        value_252 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_252)
                        _roots.operands[0].append(value_252)
                        return value_252
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_253 = local_t2p_l60_9f8a8b22eb_7.get()
                _stmt_stack[-1].append(value_253)
                if value_253 is None:
                    raise PortableFault(1, None)
                value_254 = value_253.get()
                _stmt_stack[-1].append(value_254)
                value_255 = 0.0
                if math.isnan(value_255):
                    value_255 = 0
                elif math.isinf(value_255):
                    value_255 = ((1 << 64) - 1) if value_255 > 0 else 0
                else:
                    value_255 = int(value_255)
                value_256 = int(value_255) & ((1 << 64) - 1)
                if value_256 < 0 or value_256 >= len(value_254.cells):
                    raise PortableFault(1, None)
                value_257 = value_254.cells[value_256].get()
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_258)
                value_260 = not (value_259)
                if value_260:
                    _stmt_stack.append([])
                    try:
                        value_261 = _Cell("Failed to execute 'requestAnimationFrame' on 'Window': The callback provided as parameter 1 is not a function.")
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_261)
                        _stmt_stack[-1].append(value_262)
                        _roots.operands[0].append(value_262)
                        return value_262
                    except (_Return, _Thrown) as _stmt_error:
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
                value_263 = local_t2p_l54_0591951947_1.get()
                if value_263 is None:
                    raise PortableFault(1, None)
                value_264 = value_263.get()
                value_265 = (value_264._fields[2].get() if value_264._addressed & (1 << 2) else value_264._fields[2])
                value_266 = value_265 + 1.0
                local_t2p_l69_b7c6e616fa_266 = value_266
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_268 = None
                try:
                    value_270 = local_t2p_l54_0591951947_1.get()
                    if value_270 is None:
                        raise PortableFault(1, None)
                    value_271 = value_270.get()
                    value_269 = value_271
                except PortableFault as value_272:
                    value_268 = value_272
                    value_269 = None
                value_273 = local_t2p_l69_b7c6e616fa_266
                if value_268 is not None:
                    raise value_268
                value_269._cell(2).value = value_273
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_274 = local_t2p_l54_0591951947_1.get()
                _stmt_stack[-1].append(value_274)
                if value_274 is None:
                    raise PortableFault(1, None)
                value_275 = value_274.get()
                _stmt_stack[-1].append(value_275)
                value_276 = (value_275._fields[3].get() if value_275._addressed & (1 << 3) else value_275._fields[3])
                _stmt_stack[-1].append(value_276)
                if value_276 is None:
                    raise PortableFault(1, None)
                value_277 = value_276.get()
                _stmt_stack[-1].append(value_277)
                with _roots.heap.scope_context:
                    try:
                        value_278 = local_t2p_l69_b7c6e616fa_266
                        value_279 = local_t2p_l60_9f8a8b22eb_7.get()
                        if value_279 is None:
                            raise PortableFault(1, None)
                        value_280 = value_279.get()
                        value_281 = 0.0
                        if math.isnan(value_281):
                            value_281 = 0
                        elif math.isinf(value_281):
                            value_281 = ((1 << 64) - 1) if value_281 > 0 else 0
                        else:
                            value_281 = int(value_281)
                        value_282 = int(value_281) & ((1 << 64) - 1)
                        if value_282 < 0 or value_282 >= len(value_280.cells):
                            raise PortableFault(1, None)
                        value_283 = value_280.cells[value_282].get()
                        value_284 = Type_t2p_rt_browser_document_tasks_ts_FrameRe_c701bfcabd(value_278, value_283)
                        local_t2p_l70_df915044d4_284 = _roots.bind(_Cell(value_284))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_286 = _roots.keep(local_t2p_l70_df915044d4_284)
                    value_287 = value_286
                value_288 = value_277.capacity
                try:
                    value_277.cells.append(_Cell(value_287))
                    value_289 = len(value_277.cells)
                    value_277.capacity = value_288 if value_289 <= value_288 else max(value_289, max(1, value_288 * 2))
                    if value_277.capacity != value_288:
                        value_277.owner = object()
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
            _stmt_stack.append([])
            try:
                value_290 = local_t2p_l69_b7c6e616fa_266
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_291)
                _stmt_stack[-1].append(value_292)
                _roots.operands[0].append(value_292)
                return value_292
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, local_t2p_l73_0c46b7f83c_2, local_t2p_l74_dfd2936577_3, local_t2p_l75_8904cfc5f1_4, local_t2p_l76_7abea40ec6_5):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f, unit_232313f05355, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f = True
    with state._heap.frame(state, (local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, local_t2p_l73_0c46b7f83c_2, local_t2p_l74_dfd2936577_3, local_t2p_l75_8904cfc5f1_4, local_t2p_l76_7abea40ec6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l75_8904cfc5f1_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l75_8904cfc5f1_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l75_8904cfc5f1_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l72_8a8b358134_1.get()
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
                value_23 = local_t2p_l71_410ee583b3_0.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[7].get() if value_24._addressed & (1 << 7) else value_24._fields[7])
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_26)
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09 = True
    with state._heap.frame(state, (local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[7].get() if value_4._addressed & (1 << 7) else value_4._fields[7])
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_6)
                        _roots.operands[0].append(value_6)
                        return value_6
                    except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l78_74f2c69a00_1.get()
                _stmt_stack[-1].append(value_12)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_13 = value_11.invoke(value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208(state, local_t2p_l79_e582939d8a_0):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208, unit_84ec445782d0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208 = True
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l79_e582939d8a_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4(state, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885, unit_84ec445782d0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885 = True
    with state._heap.frame(state, (local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l81_ac80d6242e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17(state, value_11)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_3.value = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e(state, local_t2p_l82_620cd159b2_0):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e, unit_84ec445782d0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e = True
    with state._heap.frame(state, (local_t2p_l82_620cd159b2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l82_620cd159b2_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478(state, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420 = True
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l85_d19e62c43f_2.get()
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = local_t2p_l83_8862fa430a_0.get()
                            _stmt_stack[-1].append(value_8)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            _stmt_stack[-1].append(value_9)
                            value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                            _stmt_stack[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_14 = local_t2p_l84_b80febd6a6_1.get()
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _roots.keep(_Vector([value_17], 1))
                                    local_t2p_l86_e42fdd540d_18 = _roots.bind(_Cell(value_18))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_20 = _roots.keep(local_t2p_l86_e42fdd540d_18)
                                value_21 = value_20
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_7, value_13, value_22)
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
                    except _Thrown as value_5:
                        if value_5.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l87_b8501ed3b0_23 = _roots.bind(_Cell(value_5.value))
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l83_8862fa430a_0.get()
                                    _stmt_stack[-1].append(value_25)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                                    _stmt_stack[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l87_b8501ed3b0_23.get()
                                    _stmt_stack[-1].append(value_30)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_29.invoke(value_30)
                                except (_Return, _Thrown) as _stmt_error:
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
                            raise
                except BaseException as value_5:
                    value_4 = value_5
                if not isinstance(value_4, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_4):
                            pass
                    except BaseException as value_5:
                        value_4 = value_5
                if value_4 is not None:
                    raise value_4
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_32)
                raise _Return(value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, local_t2p_l91_73f9084c56_3):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e, unit_232313f05355, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e = True
    with state._heap.frame(state, (local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, local_t2p_l91_73f9084c56_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l90_7eadb0def4_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l89_8ab40717a2_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_6, value_8)
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
                        _stmt_stack[-1].append(value_12)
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
                value_13 = local_t2p_l88_53a4f681e3_0.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11(state, local_t2p_l92_887e886a3b_0, local_t2p_l93_bae8f70828_1, local_t2p_l94_457d2acd90_2, local_t2p_l95_83189293b8_3, local_t2p_l96_15cb31a92e_4, local_t2p_l97_710aa6b62f_5):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11, unit_232313f05355, unit_302496467c1c, unit_7b3fe7ddb961, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11 = True
    with state._heap.frame(state, (local_t2p_l92_887e886a3b_0, local_t2p_l93_bae8f70828_1, local_t2p_l94_457d2acd90_2, local_t2p_l95_83189293b8_3, local_t2p_l96_15cb31a92e_4, local_t2p_l97_710aa6b62f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l96_15cb31a92e_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l95_83189293b8_3.get()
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
                value_15 = local_t2p_l93_bae8f70828_1.get()
                value_16 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                value_17 = value_15 - value_16
                local_t2p_l98_fb80d8a83a_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l94_457d2acd90_2.get()
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l92_887e886a3b_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[7].get() if value_22._addressed & (1 << 7) else value_22._fields[7])
                    value_20 = value_23
                value_24 = value_20
                if not value_20:
                    value_25 = local_t2p_l98_fb80d8a83a_17
                    value_26 = value_25 <= 0.0
                    value_24 = value_26
                if value_24:
                    value_27 = 0.0
                else:
                    value_28 = local_t2p_l98_fb80d8a83a_17
                    value_27 = value_28
                value_29 = _Cell(value_27)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_29)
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6 = True
    with state._heap.frame(state, (local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l100_b145b592de_1.get()
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = local_t2p_l101_11840e347f_2.get()
                                    value_11 = _Cell(value_10)
                                    value_12 = _Vector([value_11], 1)
                                    local_t2p_l102_cfdbf1cea5_12 = _roots.bind(_Cell(value_12))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_14 = _roots.keep(local_t2p_l102_cfdbf1cea5_12)
                                value_15 = value_14
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_7, value_9, value_16)
                            _stmt_stack[-1].append(value_17)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_5:
                        if value_5.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l103_c6600a5705_17 = _roots.bind(_Cell(value_5.value))
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l99_92f082e013_0.get()
                                    _stmt_stack[-1].append(value_19)
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                                    _stmt_stack[-1].append(value_21)
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = local_t2p_l103_c6600a5705_17.get()
                                    _stmt_stack[-1].append(value_24)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_23.invoke(value_24)
                                except (_Return, _Thrown) as _stmt_error:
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
                            raise
                except BaseException as value_5:
                    value_4 = value_5
                if not isinstance(value_4, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_4):
                            pass
                    except BaseException as value_5:
                        value_4 = value_5
                if value_4 is not None:
                    raise value_4
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_26)
                raise _Return(value_26)
            except (_Return, _Thrown) as _stmt_error:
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
