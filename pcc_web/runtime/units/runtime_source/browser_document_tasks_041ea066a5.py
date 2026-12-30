# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_document_tasks_ts_IdleReq_2df845c45b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363436663633373536643635366537343566373436313733366237333566373437335f73343936343663363535323635373137353635373337343566333833343333"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363436663633373536643635366537343566373436313733366237333566373437335f733436373236313664363535323635373137353635373337343566333933323337"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363436663633373536643635366537343566373436313733366237333566373437335f7334613733343237323666373737333635373234343666363337353664363536653734353436313733366237333566333933393335"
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
def fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, local_t2p_l8681_e4548cf0e8_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39 = True
    with state._heap.frame(state, (local_t2p_l8681_e4548cf0e8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8681_e4548cf0e8_0.get()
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
                        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5)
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
                value_7 = local_t2p_l8681_e4548cf0e8_0.get()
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
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11)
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
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5(state, local_t2p_l8682_447a7005e2_0, local_t2p_l8683_9cad1d0f22_1):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5, unit_978244ecfe9e, unit_ac2a4879f67a, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5 = True
    with state._heap.frame(state, (local_t2p_l8682_447a7005e2_0, local_t2p_l8683_9cad1d0f22_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l8682_447a7005e2_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = local_t2p_l8683_9cad1d0f22_1.get()
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l8684_8af792d79b_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l8684_8af792d79b_5)
                            value_8 = value_7
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l8685_d076e74253_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l8685_d076e74253_9)
                            value_12 = value_11
                        value_13 = _roots.keep(Type_t2p_rt_browser_document_tasks_ts_JsBrows_252c6eedb4(0.0, value_8, 0.0, value_12, value_3, value_4, False, False))
                        local_t2p_l8686_7786e5ba05_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l8686_7786e5ba05_13)
                    value_16 = value_15
                local_t2p_l8687_8115c9b34a_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l8682_447a7005e2_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                local_t2p_l8688_3c4b655048_21 = _roots.bind(_Cell(value_21))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_23 = local_t2p_l8682_447a7005e2_0.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                local_t2p_l8689_327d988a54_25 = _roots.bind(_Cell(value_25))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l8688_3c4b655048_21.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                value_29 = value_28 != 7
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("t2p: document task owner requires its original Window")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_30)
                        _stmt_stack[-1].append(value_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_32 = local_t2p_l8687_8115c9b34a_16.get()
                        _roots.operands[0].append(value_32)
                        return value_32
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
                    local_t2p_l8690_6255b5092b_32 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_34 = local_t2p_l8690_6255b5092b_32
                            value_35 = local_t2p_l8688_3c4b655048_21.get()
                            if value_35.tag != 7:
                                raise PortableFault(1, None)
                            value_36 = value_35._read(0)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = len(value_39.cells)
                            value_41 = int(value_40) & ((1 << 64) - 1)
                            value_42 = float(value_41)
                            value_43 = value_34 < value_42
                            value_44 = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_44:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_45 = local_t2p_l8688_3c4b655048_21.get()
                                    if value_45.tag != 7:
                                        raise PortableFault(1, None)
                                    value_46 = value_45._read(0)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    value_50 = local_t2p_l8690_6255b5092b_32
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
                                    local_t2p_l8691_62e7f74b7f_53 = _roots.bind(_Cell(value_53))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l8691_62e7f74b7f_53.get()
                                    _stmt_stack[-1].append(value_55)
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _storage._read_tag_722c8d56560652(value_57, _roots.operands[-1])
                                    value_59 = value_58 == 4
                                    if value_59:
                                        def value_60():
                                            nonlocal local_t2p_l8690_6255b5092b_32
                                            try:
                                                value_61 = local_t2p_l8691_62e7f74b7f_53.get()
                                                if value_61 is None:
                                                    raise PortableFault(1, None)
                                                value_62 = value_61.get()
                                                value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                                                if value_63.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_64 = value_63._read(0)
                                                local_t2p_l8692_3a489c1c18_64 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_66 = local_t2p_l8692_3a489c1c18_64
                                                value_67 = value_66 == "setTimeout"
                                                value_68 = value_67
                                                if not value_67:
                                                    value_69 = local_t2p_l8692_3a489c1c18_64
                                                    value_70 = value_69 == "setInterval"
                                                    value_68 = value_70
                                                value_71 = value_68
                                                if not value_68:
                                                    value_72 = local_t2p_l8692_3a489c1c18_64
                                                    value_73 = value_72 == "queueMicrotask"
                                                    value_71 = value_73
                                                if value_71:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_74 = local_t2p_l8692_3a489c1c18_64
                                                            value_75 = value_74 == "setTimeout"
                                                            if value_75:
                                                                value_77 = local_t2p_l8689_327d988a54_25.get()
                                                                _stmt_stack[-1].append(value_77)
                                                                if value_77 is None:
                                                                    raise PortableFault(1, None)
                                                                value_78 = value_77.get()
                                                                _stmt_stack[-1].append(value_78)
                                                                value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
                                                                _stmt_stack[-1].append(value_79)
                                                                value_80 = _storage._copy_722c8d56560652(value_79, False)
                                                                _stmt_stack[-1].append(value_80)
                                                                value_76 = value_80
                                                            else:
                                                                value_81 = local_t2p_l8692_3a489c1c18_64
                                                                value_82 = value_81 == "setInterval"
                                                                if value_82:
                                                                    value_84 = local_t2p_l8689_327d988a54_25.get()
                                                                    _stmt_stack[-1].append(value_84)
                                                                    if value_84 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_85 = value_84.get()
                                                                    _stmt_stack[-1].append(value_85)
                                                                    value_86 = (value_85._fields[4].get() if value_85._addressed & (1 << 4) else value_85._fields[4])
                                                                    _stmt_stack[-1].append(value_86)
                                                                    value_87 = _storage._copy_722c8d56560652(value_86, False)
                                                                    _stmt_stack[-1].append(value_87)
                                                                    value_83 = value_87
                                                                else:
                                                                    value_88 = local_t2p_l8689_327d988a54_25.get()
                                                                    _stmt_stack[-1].append(value_88)
                                                                    if value_88 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_89 = value_88.get()
                                                                    _stmt_stack[-1].append(value_89)
                                                                    value_90 = (value_89._fields[6].get() if value_89._addressed & (1 << 6) else value_89._fields[6])
                                                                    _stmt_stack[-1].append(value_90)
                                                                    value_91 = _storage._copy_722c8d56560652(value_90, False)
                                                                    _stmt_stack[-1].append(value_91)
                                                                    value_83 = value_91
                                                                value_76 = value_83
                                                            local_t2p_l8693_6868e41c8a_91 = value_76
                                                            _roots.scopes[-1].append(local_t2p_l8693_6868e41c8a_91)
                                                        with _roots.heap.statement_context:
                                                            value_93 = None
                                                            try:
                                                                value_95 = local_t2p_l8691_62e7f74b7f_53.get()
                                                                _stmt_stack[-1].append(value_95)
                                                                if value_95 is None:
                                                                    raise PortableFault(1, None)
                                                                value_96 = value_95.get()
                                                                _stmt_stack[-1].append(value_96)
                                                                value_94 = value_96
                                                            except PortableFault as value_97:
                                                                value_93 = value_97
                                                                value_94 = None
                                                            value_98 = local_t2p_l8692_3a489c1c18_64
                                                            value_99 = _Cell(value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = local_t2p_l8692_3a489c1c18_64
                                                            value_102 = "function " + value_101
                                                            value_103 = value_102 + "() { [native code] }"
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = _Cell(False)
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = _Cell(True)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = local_t2p_l8687_8115c9b34a_16.get()
                                                            _stmt_stack[-1].append(value_107)
                                                            value_108 = _Cell(value_107)
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = local_t2p_l8693_6868e41c8a_91
                                                            value_110 = _storage._copy_722c8d56560652(value_109, False)
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = _Cell(value_110)
                                                            _stmt_stack[-1].append(value_111)
                                                            def value_112(capture0, capture1):
                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                    return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                def clone():
                                                                    value_113 = capture0.get()
                                                                    value_114 = _Cell(value_113)
                                                                    value_115 = capture1.get()
                                                                    value_116 = _storage._copy_722c8d56560652(value_115, True)
                                                                    value_117 = _Cell(value_116)
                                                                    return value_112(value_114, value_117)
                                                                return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf), (state, capture0, capture1,))
                                                            value_118 = _roots.keep(value_112(value_108, value_111))
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_99, value_100, value_104, value_105, value_106, value_119)
                                                            _stmt_stack[-1].append(value_120)
                                                            if value_93 is not None:
                                                                raise value_93
                                                            value_94._cell(1).value = _storage._store_722c8d56560652(value_94._cell(1).value, value_120)
                                                        try:
                                                            value_121 = None
                                                            try:
                                                                value_123 = local_t2p_l8691_62e7f74b7f_53.get()
                                                                if value_123 is None:
                                                                    raise PortableFault(1, None)
                                                                value_124 = value_123.get()
                                                                value_122 = value_124
                                                            except PortableFault as value_125:
                                                                value_121 = value_125
                                                                value_122 = None
                                                            if value_121 is not None:
                                                                raise value_121
                                                            value_122._cell(8).value = ""
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_126 = local_t2p_l8692_3a489c1c18_64
                                                        value_127 = value_126 == "requestAnimationFrame"
                                                        value_128 = value_127
                                                        if not value_127:
                                                            value_129 = local_t2p_l8692_3a489c1c18_64
                                                            value_130 = value_129 == "cancelAnimationFrame"
                                                            value_128 = value_130
                                                        value_131 = value_128
                                                        if not value_128:
                                                            value_132 = local_t2p_l8692_3a489c1c18_64
                                                            value_133 = value_132 == "reportError"
                                                            value_131 = value_133
                                                        value_134 = value_131
                                                        if not value_131:
                                                            value_135 = local_t2p_l8692_3a489c1c18_64
                                                            value_136 = value_135 == "requestIdleCallback"
                                                            value_134 = value_136
                                                        value_137 = value_134
                                                        if not value_134:
                                                            value_138 = local_t2p_l8692_3a489c1c18_64
                                                            value_139 = value_138 == "cancelIdleCallback"
                                                            value_137 = value_139
                                                        if value_137:
                                                            with _roots.heap.statement_context:
                                                                value_140 = None
                                                                try:
                                                                    value_142 = local_t2p_l8691_62e7f74b7f_53.get()
                                                                    _stmt_stack[-1].append(value_142)
                                                                    if value_142 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_143 = value_142.get()
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_141 = value_143
                                                                except PortableFault as value_144:
                                                                    value_140 = value_144
                                                                    value_141 = None
                                                                value_145 = local_t2p_l8692_3a489c1c18_64
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = local_t2p_l8692_3a489c1c18_64
                                                                value_149 = "function " + value_148
                                                                value_150 = value_149 + "() { [native code] }"
                                                                value_151 = _Cell(value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell(False)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell(True)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = local_t2p_l8683_9cad1d0f22_1.get()
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = _Cell(value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = local_t2p_l8687_8115c9b34a_16.get()
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = _Cell(value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = local_t2p_l8688_3c4b655048_21.get()
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = _storage._copy_722c8d56560652(value_158, False)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = _Cell(value_159)
                                                                _stmt_stack[-1].append(value_160)
                                                                value_161 = local_t2p_l8692_3a489c1c18_64
                                                                value_162 = _Cell(value_161)
                                                                _stmt_stack[-1].append(value_162)
                                                                def value_163(capture0, capture1, capture2, capture3):
                                                                    def invoke(argument4, argument5, argument6, argument7):
                                                                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                                                    def clone():
                                                                        value_164 = capture0.get()
                                                                        value_165 = _Cell(value_164)
                                                                        value_166 = capture1.get()
                                                                        value_167 = _Cell(value_166)
                                                                        value_168 = capture2.get()
                                                                        value_169 = _storage._copy_722c8d56560652(value_168, True)
                                                                        value_170 = _Cell(value_169)
                                                                        value_171 = capture3.get()
                                                                        value_172 = _Cell(value_171)
                                                                        return value_163(value_165, value_167, value_170, value_172)
                                                                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff), (state, capture0, capture1, capture2, capture3,))
                                                                value_173 = _roots.keep(value_163(value_155, value_157, value_160, value_162))
                                                                value_174 = _Cell(value_173)
                                                                _stmt_stack[-1].append(value_174)
                                                                value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_146, value_147, value_151, value_152, value_153, value_174)
                                                                _stmt_stack[-1].append(value_175)
                                                                if value_140 is not None:
                                                                    raise value_140
                                                                value_141._cell(1).value = _storage._store_722c8d56560652(value_141._cell(1).value, value_175)
                                                            try:
                                                                value_176 = None
                                                                try:
                                                                    value_178 = local_t2p_l8691_62e7f74b7f_53.get()
                                                                    if value_178 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_179 = value_178.get()
                                                                    value_177 = value_179
                                                                except PortableFault as value_180:
                                                                    value_176 = value_180
                                                                    value_177 = None
                                                                if value_176 is not None:
                                                                    raise value_176
                                                                value_177._cell(8).value = ""
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_181 = local_t2p_l8692_3a489c1c18_64
                                                                value_182 = value_181 == "closed"
                                                                if value_182:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_183 = _Cell("Window.global")
                                                                            _stmt_stack[-1].append(value_183)
                                                                            value_184 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_183)
                                                                            _stmt_stack[-1].append(value_184)
                                                                            local_t2p_l8694_07ccf5dffe_184 = _roots.bind(_Cell(value_184))
                                                                        with _roots.heap.statement_context:
                                                                            try:
                                                                                local_t2p_l8695_000974786d_185 = 0.0
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                while True:
                                                                                    try:
                                                                                        value_187 = local_t2p_l8695_000974786d_185
                                                                                        value_188 = local_t2p_l8694_07ccf5dffe_184.get()
                                                                                        if value_188 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_189 = value_188.get()
                                                                                        value_190 = len(value_189.cells)
                                                                                        value_191 = int(value_190) & ((1 << 64) - 1)
                                                                                        value_192 = float(value_191)
                                                                                        value_193 = value_187 < value_192
                                                                                        value_194 = value_193
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    if not value_194:
                                                                                        break
                                                                                    try:
                                                                                        def value_195():
                                                                                            nonlocal local_t2p_l8690_6255b5092b_32, local_t2p_l8692_3a489c1c18_64, local_t2p_l8695_000974786d_185
                                                                                            with _roots.heap.statement_context:
                                                                                                value_196 = local_t2p_l8694_07ccf5dffe_184.get()
                                                                                                _stmt_stack[-1].append(value_196)
                                                                                                if value_196 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_197 = value_196.get()
                                                                                                _stmt_stack[-1].append(value_197)
                                                                                                value_198 = local_t2p_l8695_000974786d_185
                                                                                                value_199 = value_198
                                                                                                if math.isnan(value_199):
                                                                                                    value_199 = 0
                                                                                                elif math.isinf(value_199):
                                                                                                    value_199 = ((1 << 64) - 1) if value_199 > 0 else 0
                                                                                                else:
                                                                                                    value_199 = int(value_199)
                                                                                                value_200 = int(value_199) & ((1 << 64) - 1)
                                                                                                if value_200 < 0 or value_200 >= len(value_197.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_201 = value_197.cells[value_200].get()
                                                                                                _stmt_stack[-1].append(value_201)
                                                                                                if value_201 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_202 = value_201.get()
                                                                                                _stmt_stack[-1].append(value_202)
                                                                                                value_203 = (value_202._fields[0].get() if value_202._addressed & (1 << 0) else value_202._fields[0])
                                                                                                value_204 = local_t2p_l8692_3a489c1c18_64
                                                                                                value_205 = value_203 == value_204
                                                                                                if value_205:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_206 = local_t2p_l8694_07ccf5dffe_184.get()
                                                                                                            if value_206 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_207 = value_206.get()
                                                                                                            value_208 = local_t2p_l8695_000974786d_185
                                                                                                            value_209 = value_208
                                                                                                            if math.isnan(value_209):
                                                                                                                value_209 = 0
                                                                                                            elif math.isinf(value_209):
                                                                                                                value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
                                                                                                            else:
                                                                                                                value_209 = int(value_209)
                                                                                                            value_210 = int(value_209) & ((1 << 64) - 1)
                                                                                                            if value_210 < 0 or value_210 >= len(value_207.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_211 = value_207.cells[value_210].get()
                                                                                                            local_t2p_l8696_af7e592c4f_211 = value_211
                                                                                                            _roots.scopes[-1].append(local_t2p_l8696_af7e592c4f_211)
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_213 = local_t2p_l8696_af7e592c4f_211
                                                                                                            if value_213 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_214 = value_213.get()
                                                                                                            _stmt_stack[-1].append(value_214)
                                                                                                            value_215 = (value_214._fields[5].get() if value_214._addressed & (1 << 5) else value_214._fields[5])
                                                                                                            value_216 = not (value_215)
                                                                                                            value_217 = value_216
                                                                                                            if not value_216:
                                                                                                                value_218 = local_t2p_l8696_af7e592c4f_211
                                                                                                                if value_218 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_219 = value_218.get()
                                                                                                                _stmt_stack[-1].append(value_219)
                                                                                                                value_220 = (value_219._fields[10].get() if value_219._addressed & (1 << 10) else value_219._fields[10])
                                                                                                                value_221 = value_220 == ""
                                                                                                                value_217 = value_221
                                                                                                            if value_217:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_222 = _Cell("t2p: original closed descriptor is missing")
                                                                                                                    _stmt_stack[-1].append(value_222)
                                                                                                                    value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_222)
                                                                                                                    _stmt_stack[-1].append(value_223)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_224 = local_t2p_l8687_8115c9b34a_16.get()
                                                                                                                    _stmt_stack[-1].append(value_224)
                                                                                                                    raise _Return(value_224)
                                                                                                            else:
                                                                                                                pass
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_225 = None
                                                                                                            try:
                                                                                                                value_227 = local_t2p_l8691_62e7f74b7f_53.get()
                                                                                                                _stmt_stack[-1].append(value_227)
                                                                                                                if value_227 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_228 = value_227.get()
                                                                                                                _stmt_stack[-1].append(value_228)
                                                                                                                value_226 = value_228
                                                                                                            except PortableFault as value_229:
                                                                                                                value_225 = value_229
                                                                                                                value_226 = None
                                                                                                            value_230 = local_t2p_l8696_af7e592c4f_211
                                                                                                            if value_230 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_231 = value_230.get()
                                                                                                            _stmt_stack[-1].append(value_231)
                                                                                                            value_232 = (value_231._fields[8].get() if value_231._addressed & (1 << 8) else value_231._fields[8])
                                                                                                            value_233 = _Cell(value_232)
                                                                                                            _stmt_stack[-1].append(value_233)
                                                                                                            value_234 = local_t2p_l8696_af7e592c4f_211
                                                                                                            if value_234 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_235 = value_234.get()
                                                                                                            _stmt_stack[-1].append(value_235)
                                                                                                            value_236 = (value_235._fields[9].get() if value_235._addressed & (1 << 9) else value_235._fields[9])
                                                                                                            value_237 = _Cell(value_236)
                                                                                                            _stmt_stack[-1].append(value_237)
                                                                                                            value_238 = local_t2p_l8696_af7e592c4f_211
                                                                                                            if value_238 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_239 = value_238.get()
                                                                                                            _stmt_stack[-1].append(value_239)
                                                                                                            value_240 = (value_239._fields[10].get() if value_239._addressed & (1 << 10) else value_239._fields[10])
                                                                                                            value_241 = _Cell(value_240)
                                                                                                            _stmt_stack[-1].append(value_241)
                                                                                                            value_242 = _Cell(False)
                                                                                                            _stmt_stack[-1].append(value_242)
                                                                                                            value_243 = _Cell(True)
                                                                                                            _stmt_stack[-1].append(value_243)
                                                                                                            value_244 = local_t2p_l8687_8115c9b34a_16.get()
                                                                                                            _stmt_stack[-1].append(value_244)
                                                                                                            value_245 = _Cell(value_244)
                                                                                                            _stmt_stack[-1].append(value_245)
                                                                                                            value_246 = local_t2p_l8688_3c4b655048_21.get()
                                                                                                            _stmt_stack[-1].append(value_246)
                                                                                                            value_247 = _storage._copy_722c8d56560652(value_246, False)
                                                                                                            _stmt_stack[-1].append(value_247)
                                                                                                            value_248 = _Cell(value_247)
                                                                                                            _stmt_stack[-1].append(value_248)
                                                                                                            def value_249(capture0, capture1):
                                                                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                                                                    return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                                                def clone():
                                                                                                                    value_250 = capture0.get()
                                                                                                                    value_251 = _Cell(value_250)
                                                                                                                    value_252 = capture1.get()
                                                                                                                    value_253 = _storage._copy_722c8d56560652(value_252, True)
                                                                                                                    value_254 = _Cell(value_253)
                                                                                                                    return value_249(value_251, value_254)
                                                                                                                return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f), (state, capture0, capture1,))
                                                                                                            value_255 = _roots.keep(value_249(value_245, value_248))
                                                                                                            value_256 = _Cell(value_255)
                                                                                                            _stmt_stack[-1].append(value_256)
                                                                                                            value_257 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_233, value_237, value_241, value_242, value_243, value_256)
                                                                                                            _stmt_stack[-1].append(value_257)
                                                                                                            if value_225 is not None:
                                                                                                                raise value_225
                                                                                                            value_226._cell(2).value = _storage._store_722c8d56560652(value_226._cell(2).value, value_257)
                                                                                                        try:
                                                                                                            value_258 = None
                                                                                                            try:
                                                                                                                value_260 = local_t2p_l8691_62e7f74b7f_53.get()
                                                                                                                if value_260 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_261 = value_260.get()
                                                                                                                value_259 = value_261
                                                                                                            except PortableFault as value_262:
                                                                                                                value_258 = value_262
                                                                                                                value_259 = None
                                                                                                            if value_258 is not None:
                                                                                                                raise value_258
                                                                                                            value_259._cell(8).value = ""
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                else:
                                                                                                    pass
                                                                                        value_195()
                                                                                    except _Continue:
                                                                                        pass
                                                                                    except _Break:
                                                                                        break
                                                                                    try:
                                                                                        def value_263():
                                                                                            nonlocal local_t2p_l8690_6255b5092b_32, local_t2p_l8692_3a489c1c18_64, local_t2p_l8695_000974786d_185
                                                                                            try:
                                                                                                value_264 = local_t2p_l8695_000974786d_185
                                                                                                value_265 = value_264 + 1.0
                                                                                                local_t2p_l8695_000974786d_185 = value_265
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_263()
                                                                                    except _Continue:
                                                                                        continue
                                                                                    except _Break:
                                                                                        break
                                                                else:
                                                                    pass
                                        value_60()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_266 = local_t2p_l8690_6255b5092b_32
                                value_267 = value_266 + 1.0
                                local_t2p_l8690_6255b5092b_32 = value_267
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
                value_268 = local_t2p_l8687_8115c9b34a_16.get()
                _roots.operands[0].append(value_268)
                return value_268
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
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d(state, local_t2p_l8697_3a3f90e50b_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d = True
    with state._heap.frame(state, (local_t2p_l8697_3a3f90e50b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8697_3a3f90e50b_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l8697_3a3f90e50b_0.get()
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
                        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_9)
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
                    value_13 = local_t2p_l8697_3a3f90e50b_0.get()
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
                value_22 = local_t2p_l8697_3a3f90e50b_0.get()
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
                    value_30 = local_t2p_l8697_3a3f90e50b_0.get()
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

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, local_t2p_l8698_2b1e758301_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d"
    with state._heap.frame(state, (local_t2p_l8698_2b1e758301_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8698_2b1e758301_0.get()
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
                value_5 = local_t2p_l8698_2b1e758301_0.get()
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
                value_10 = local_t2p_l8698_2b1e758301_0.get()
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

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_31040d44e5(state, local_t2p_l8699_26ba2071c2_0) -> bool:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_31040d44e5"
    with state._heap.frame(state, (local_t2p_l8699_26ba2071c2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8699_26ba2071c2_0.get()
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
                local_t2p_l8700_7a757944d4_4 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8699_26ba2071c2_0.get()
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
                value_11 = local_t2p_l8699_26ba2071c2_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _roots.keep(local_t2p_l8700_7a757944d4_4)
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
                value_22 = local_t2p_l8700_7a757944d4_4.get()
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

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_e89b73076f(state, local_t2p_l8701_9d8055f880_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_e89b73076f"
    with state._heap.frame(state, (local_t2p_l8701_9d8055f880_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8701_9d8055f880_0.get()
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
                value_5 = local_t2p_l8701_9d8055f880_0.get()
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
                value_10 = local_t2p_l8701_9d8055f880_0.get()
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
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d(state, local_t2p_l8702_9d0df49432_0, local_t2p_l8703_d3192f230a_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d = True
    with state._heap.frame(state, (local_t2p_l8702_9d0df49432_0, local_t2p_l8703_d3192f230a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8702_9d0df49432_0.get()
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
                value_6 = local_t2p_l8702_9d0df49432_0.get()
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
                local_t2p_l8704_9dae639a52_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l8705_dbb9c6301a_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_15 = local_t2p_l8705_dbb9c6301a_13
                            value_16 = local_t2p_l8704_9dae639a52_12
                            value_17 = value_15 < value_16
                            value_18 = value_17
                            if value_17:
                                value_19 = local_t2p_l8702_9d0df49432_0.get()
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
                                    value_24 = local_t2p_l8702_9d0df49432_0.get()
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    value_28 = local_t2p_l8705_dbb9c6301a_13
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
                                    local_t2p_l8706_b0ec3e86d5_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l8706_b0ec3e86d5_31)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_33 = local_t2p_l8706_b0ec3e86d5_31
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                                    local_t2p_l8707_e1e054b221_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l8707_e1e054b221_36)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = None
                                    try:
                                        value_40 = local_t2p_l8706_b0ec3e86d5_31
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_39 = value_41
                                    except PortableFault as value_42:
                                        value_38 = value_42
                                        value_39 = None
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_43)
                                    if value_38 is not None:
                                        raise value_38
                                    value_39._cell(1).value = _storage._store_722c8d56560652(value_39._cell(1).value, value_43)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_44 = local_t2p_l8707_e1e054b221_36
                                    value_45 = _storage._read_tag_722c8d56560652(value_44, _roots.operands[-1])
                                    value_46 = value_45 == 0
                                    if value_46:
                                        def value_47():
                                            nonlocal local_t2p_l8704_9dae639a52_12, local_t2p_l8705_dbb9c6301a_13
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_47()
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
                                    value_48 = local_t2p_l8702_9d0df49432_0.get()
                                    _stmt_stack[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = (value_49._fields[5].get() if value_49._addressed & (1 << 5) else value_49._fields[5])
                                    _stmt_stack[-1].append(value_50)
                                    if value_50 is None:
                                        raise PortableFault(1, None)
                                    value_51 = value_50.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = (value_51._fields[6].get() if value_51._addressed & (1 << 6) else value_51._fields[6])
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l8702_9d0df49432_0.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l8703_d3192f230a_1.get()
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l8707_e1e054b221_36
                                    value_58 = _storage._copy_722c8d56560652(value_57, False)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    def value_60(capture0, capture1, capture2):
                                        def invoke():
                                            return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420(state, capture0, capture1, capture2)
                                        def clone():
                                            value_61 = capture0.get()
                                            value_62 = _Cell(value_61)
                                            value_63 = capture1.get()
                                            value_64 = _Cell(value_63)
                                            value_65 = capture2.get()
                                            value_66 = _storage._copy_722c8d56560652(value_65, True)
                                            value_67 = _Cell(value_66)
                                            return value_60(value_62, value_64, value_67)
                                        return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420), (state, capture0, capture1, capture2,))
                                    value_68 = _roots.keep(value_60(value_54, value_56, value_59))
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_52.invoke(value_68)
                                    _stmt_stack[-1].append(value_69)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_70 = local_t2p_l8702_9d0df49432_0.get()
                                    _stmt_stack[-1].append(value_70)
                                    if value_70 is None:
                                        raise PortableFault(1, None)
                                    value_71 = value_70.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = (value_71._fields[7].get() if value_71._addressed & (1 << 7) else value_71._fields[7])
                                    value_73 = not (value_72)
                                    if value_73:
                                        def value_74():
                                            nonlocal local_t2p_l8704_9dae639a52_12, local_t2p_l8705_dbb9c6301a_13
                                            with _roots.heap.statement_context:
                                                value_75 = local_t2p_l8702_9d0df49432_0.get()
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell(value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_76)
                                        value_74()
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
                                value_78 = local_t2p_l8705_dbb9c6301a_13
                                value_79 = value_78 + 1.0
                                local_t2p_l8705_dbb9c6301a_13 = value_79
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
                        value_80 = _Vector([], 0)
                        local_t2p_l8708_5b9435a855_80 = _roots.bind(_Cell(value_80))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = _roots.keep(local_t2p_l8708_5b9435a855_80)
                    value_83 = value_82
                local_t2p_l8709_be236dc978_83 = value_83
                _roots.scopes[-1].append(local_t2p_l8709_be236dc978_83)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_85 = local_t2p_l8704_9dae639a52_12
                    local_t2p_l8710_4e11fcf149_85 = value_85
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_87 = local_t2p_l8710_4e11fcf149_85
                            value_88 = local_t2p_l8702_9d0df49432_0.get()
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88.get()
                            value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            value_92 = len(value_91.cells)
                            value_93 = int(value_92) & ((1 << 64) - 1)
                            value_94 = float(value_93)
                            value_95 = value_87 < value_94
                            value_96 = value_95
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_96:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l8702_9d0df49432_0.get()
                                _stmt_stack[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = (value_98._fields[3].get() if value_98._addressed & (1 << 3) else value_98._fields[3])
                                _stmt_stack[-1].append(value_99)
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l8710_4e11fcf149_85
                                value_102 = value_101
                                if math.isnan(value_102):
                                    value_102 = 0
                                elif math.isinf(value_102):
                                    value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                                else:
                                    value_102 = int(value_102)
                                value_103 = int(value_102) & ((1 << 64) - 1)
                                if value_103 < 0 or value_103 >= len(value_100.cells):
                                    raise PortableFault(1, None)
                                value_104 = value_100.cells[value_103].get()
                                _stmt_stack[-1].append(value_104)
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                _stmt_stack[-1].append(value_105)
                                value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                                _stmt_stack[-1].append(value_106)
                                value_107 = _storage._read_tag_722c8d56560652(value_106, _roots.operands[-1])
                                value_108 = value_107 != 0
                                if value_108:
                                    with _roots.heap.statement_context:
                                        value_109 = local_t2p_l8709_be236dc978_83
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = local_t2p_l8702_9d0df49432_0.get()
                                        _stmt_stack[-1].append(value_111)
                                        if value_111 is None:
                                            raise PortableFault(1, None)
                                        value_112 = value_111.get()
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = (value_112._fields[3].get() if value_112._addressed & (1 << 3) else value_112._fields[3])
                                        _stmt_stack[-1].append(value_113)
                                        if value_113 is None:
                                            raise PortableFault(1, None)
                                        value_114 = value_113.get()
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = local_t2p_l8710_4e11fcf149_85
                                        value_116 = value_115
                                        if math.isnan(value_116):
                                            value_116 = 0
                                        elif math.isinf(value_116):
                                            value_116 = ((1 << 64) - 1) if value_116 > 0 else 0
                                        else:
                                            value_116 = int(value_116)
                                        value_117 = int(value_116) & ((1 << 64) - 1)
                                        if value_117 < 0 or value_117 >= len(value_114.cells):
                                            raise PortableFault(1, None)
                                        value_118 = value_114.cells[value_117].get()
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = value_110.capacity
                                        try:
                                            value_110.cells.append(_Cell(value_118))
                                            value_120 = len(value_110.cells)
                                            value_110.capacity = value_119 if value_120 <= value_119 else max(value_120, max(1, value_119 * 2))
                                            if value_110.capacity != value_119:
                                                value_110.owner = object()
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
                                value_121 = local_t2p_l8710_4e11fcf149_85
                                value_122 = value_121 + 1.0
                                local_t2p_l8710_4e11fcf149_85 = value_122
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
                value_123 = None
                try:
                    value_125 = local_t2p_l8702_9d0df49432_0.get()
                    if value_125 is None:
                        raise PortableFault(1, None)
                    value_126 = value_125.get()
                    value_124 = value_126
                except PortableFault as value_127:
                    value_123 = value_127
                    value_124 = None
                value_128 = local_t2p_l8709_be236dc978_83
                if value_123 is not None:
                    raise value_123
                value_124._cell(3).value = value_128
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694 = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, local_t2p_l8711_03a0159d96_0, local_t2p_l8712_4f99a7ad0c_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694, unit_232313f05355, unit_302496467c1c, unit_51fda80c043a, unit_73e301235121, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694 = True
    with state._heap.frame(state, (local_t2p_l8711_03a0159d96_0, local_t2p_l8712_4f99a7ad0c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8711_03a0159d96_0.get()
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
                local_t2p_l8713_a06c5b02fa_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l8713_a06c5b02fa_6
                value_9 = local_t2p_l8712_4f99a7ad0c_1.get()
                value_10 = value_9 > 50.0
                if value_10:
                    value_11 = 50.0
                else:
                    value_12 = local_t2p_l8712_4f99a7ad0c_1.get()
                    value_11 = value_12
                value_13 = value_8 + value_11
                local_t2p_l8714_527c0f9454_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l8711_03a0159d96_0.get()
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
                local_t2p_l8715_db4f7bef7c_21 = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l8716_4586440cd7_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_24 = local_t2p_l8716_4586440cd7_22
                            value_25 = local_t2p_l8715_db4f7bef7c_21
                            value_26 = value_24 < value_25
                            value_27 = value_26
                            if value_26:
                                value_28 = local_t2p_l8711_03a0159d96_0.get()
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
                                    value_33 = local_t2p_l8711_03a0159d96_0.get()
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_37 = local_t2p_l8716_4586440cd7_22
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
                                    local_t2p_l8717_bc2f2c87c9_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l8717_bc2f2c87c9_40)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_42 = local_t2p_l8717_bc2f2c87c9_40
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                                    value_45 = _storage._copy_722c8d56560652(value_44, False)
                                    local_t2p_l8718_ecfa66af74_45 = value_45
                                    _roots.scopes[-1].append(local_t2p_l8718_ecfa66af74_45)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l8718_ecfa66af74_45
                                    value_48 = _storage._read_tag_722c8d56560652(value_47, _roots.operands[-1])
                                    value_49 = value_48 == 0
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l8713_a06c5b02fa_6, local_t2p_l8714_527c0f9454_13, local_t2p_l8715_db4f7bef7c_21, local_t2p_l8716_4586440cd7_22
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_50()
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
                                    value_51 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                                    local_t2p_l8719_d69d713e25_51 = value_51
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_53 = local_t2p_l8717_bc2f2c87c9_40
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                                    value_56 = value_55 >= 0.0
                                    value_57 = value_56
                                    if value_56:
                                        value_58 = local_t2p_l8719_d69d713e25_51
                                        value_59 = local_t2p_l8717_bc2f2c87c9_40
                                        if value_59 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_59.get()
                                        value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                                        value_62 = value_58 >= value_61
                                        value_57 = value_62
                                    local_t2p_l8720_26aba180d9_62 = value_57
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l8720_26aba180d9_62
                                    value_65 = not (value_64)
                                    value_66 = value_65
                                    if value_65:
                                        value_67 = local_t2p_l8719_d69d713e25_51
                                        value_68 = local_t2p_l8714_527c0f9454_13
                                        value_69 = value_67 >= value_68
                                        value_66 = value_69
                                    if value_66:
                                        def value_70():
                                            nonlocal local_t2p_l8713_a06c5b02fa_6, local_t2p_l8714_527c0f9454_13, local_t2p_l8715_db4f7bef7c_21, local_t2p_l8716_4586440cd7_22, local_t2p_l8719_d69d713e25_51, local_t2p_l8720_26aba180d9_62
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_70()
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
                                    value_71 = None
                                    try:
                                        value_73 = local_t2p_l8717_bc2f2c87c9_40
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_72 = value_74
                                    except PortableFault as value_75:
                                        value_71 = value_75
                                        value_72 = None
                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_76)
                                    if value_71 is not None:
                                        raise value_71
                                    value_72._cell(2).value = _storage._store_722c8d56560652(value_72._cell(2).value, value_76)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_77)
                                    local_t2p_l8721_7f3bcd0eba_77 = value_77
                                    _roots.scopes[-1].append(local_t2p_l8721_7f3bcd0eba_77)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_79 = local_t2p_l8721_7f3bcd0eba_77
                                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell("didTimeout")
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("get didTimeout")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l8720_26aba180d9_62
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l8721_7f3bcd0eba_77
                                    value_88 = _storage._copy_722c8d56560652(value_87, False)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    def value_90(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_91 = capture0.get()
                                            value_92 = _Cell(value_91)
                                            value_93 = capture1.get()
                                            value_94 = _storage._copy_722c8d56560652(value_93, True)
                                            value_95 = _Cell(value_94)
                                            return value_90(value_92, value_95)
                                        return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e), (state, capture0, capture1,))
                                    value_96 = _roots.keep(value_90(value_86, value_89))
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_83, value_84, value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(True)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_81, value_82, value_99, value_101, value_102)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_104 = local_t2p_l8721_7f3bcd0eba_77
                                    value_105 = _storage._copy_722c8d56560652(value_104, False)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell("timeRemaining")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("timeRemaining")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = local_t2p_l8711_03a0159d96_0.get()
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = local_t2p_l8714_527c0f9454_13
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l8720_26aba180d9_62
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l8721_7f3bcd0eba_77
                                    value_117 = _storage._copy_722c8d56560652(value_116, False)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    def value_119(capture0, capture1, capture2, capture3):
                                        def invoke(argument4, argument5):
                                            return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_120 = capture0.get()
                                            value_121 = _Cell(value_120)
                                            value_122 = capture1.get()
                                            value_123 = _Cell(value_122)
                                            value_124 = capture2.get()
                                            value_125 = _Cell(value_124)
                                            value_126 = capture3.get()
                                            value_127 = _storage._copy_722c8d56560652(value_126, True)
                                            value_128 = _Cell(value_127)
                                            return value_119(value_121, value_123, value_125, value_128)
                                        return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11), (state, capture0, capture1, capture2, capture3,))
                                    value_129 = _roots.keep(value_119(value_111, value_113, value_115, value_118))
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_108, value_109, value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_106, value_107, value_132)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_134 = local_t2p_l8711_03a0159d96_0.get()
                                    _stmt_stack[-1].append(value_134)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = (value_135._fields[5].get() if value_135._addressed & (1 << 5) else value_135._fields[5])
                                    _stmt_stack[-1].append(value_136)
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = (value_137._fields[6].get() if value_137._addressed & (1 << 6) else value_137._fields[6])
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = local_t2p_l8711_03a0159d96_0.get()
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = local_t2p_l8718_ecfa66af74_45
                                    value_142 = _storage._copy_722c8d56560652(value_141, False)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = local_t2p_l8721_7f3bcd0eba_77
                                    value_145 = _storage._copy_722c8d56560652(value_144, False)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    def value_147(capture0, capture1, capture2):
                                        def invoke():
                                            return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6(state, capture0, capture1, capture2)
                                        def clone():
                                            value_148 = capture0.get()
                                            value_149 = _Cell(value_148)
                                            value_150 = capture1.get()
                                            value_151 = _storage._copy_722c8d56560652(value_150, True)
                                            value_152 = _Cell(value_151)
                                            value_153 = capture2.get()
                                            value_154 = _storage._copy_722c8d56560652(value_153, True)
                                            value_155 = _Cell(value_154)
                                            return value_147(value_149, value_152, value_155)
                                        return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6), (state, capture0, capture1, capture2,))
                                    value_156 = _roots.keep(value_147(value_140, value_143, value_146))
                                    if value_138 is None:
                                        raise PortableFault(1, None)
                                    value_157 = value_138.invoke(value_156)
                                    _stmt_stack[-1].append(value_157)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_158 = local_t2p_l8711_03a0159d96_0.get()
                                    _stmt_stack[-1].append(value_158)
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = (value_159._fields[7].get() if value_159._addressed & (1 << 7) else value_159._fields[7])
                                    value_161 = not (value_160)
                                    if value_161:
                                        def value_162():
                                            nonlocal local_t2p_l8713_a06c5b02fa_6, local_t2p_l8714_527c0f9454_13, local_t2p_l8715_db4f7bef7c_21, local_t2p_l8716_4586440cd7_22, local_t2p_l8719_d69d713e25_51, local_t2p_l8720_26aba180d9_62
                                            with _roots.heap.statement_context:
                                                value_163 = local_t2p_l8711_03a0159d96_0.get()
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = _Cell(value_163)
                                                _stmt_stack[-1].append(value_164)
                                                value_165 = fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_164)
                                        value_162()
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
                                value_166 = local_t2p_l8716_4586440cd7_22
                                value_167 = value_166 + 1.0
                                local_t2p_l8716_4586440cd7_22 = value_167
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
                        value_168 = _Vector([], 0)
                        local_t2p_l8722_878e1483db_168 = _roots.bind(_Cell(value_168))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_170 = _roots.keep(local_t2p_l8722_878e1483db_168)
                    value_171 = value_170
                local_t2p_l8723_5e5442b228_171 = value_171
                _roots.scopes[-1].append(local_t2p_l8723_5e5442b228_171)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l8724_6c2283a21c_172 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_174 = local_t2p_l8724_6c2283a21c_172
                            value_175 = local_t2p_l8711_03a0159d96_0.get()
                            if value_175 is None:
                                raise PortableFault(1, None)
                            value_176 = value_175.get()
                            value_177 = (value_176._fields[1].get() if value_176._addressed & (1 << 1) else value_176._fields[1])
                            if value_177 is None:
                                raise PortableFault(1, None)
                            value_178 = value_177.get()
                            value_179 = len(value_178.cells)
                            value_180 = int(value_179) & ((1 << 64) - 1)
                            value_181 = float(value_180)
                            value_182 = value_174 < value_181
                            value_183 = value_182
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_183:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_184 = local_t2p_l8711_03a0159d96_0.get()
                                _stmt_stack[-1].append(value_184)
                                if value_184 is None:
                                    raise PortableFault(1, None)
                                value_185 = value_184.get()
                                _stmt_stack[-1].append(value_185)
                                value_186 = (value_185._fields[1].get() if value_185._addressed & (1 << 1) else value_185._fields[1])
                                _stmt_stack[-1].append(value_186)
                                if value_186 is None:
                                    raise PortableFault(1, None)
                                value_187 = value_186.get()
                                _stmt_stack[-1].append(value_187)
                                value_188 = local_t2p_l8724_6c2283a21c_172
                                value_189 = value_188
                                if math.isnan(value_189):
                                    value_189 = 0
                                elif math.isinf(value_189):
                                    value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                                else:
                                    value_189 = int(value_189)
                                value_190 = int(value_189) & ((1 << 64) - 1)
                                if value_190 < 0 or value_190 >= len(value_187.cells):
                                    raise PortableFault(1, None)
                                value_191 = value_187.cells[value_190].get()
                                _stmt_stack[-1].append(value_191)
                                if value_191 is None:
                                    raise PortableFault(1, None)
                                value_192 = value_191.get()
                                _stmt_stack[-1].append(value_192)
                                value_193 = (value_192._fields[2].get() if value_192._addressed & (1 << 2) else value_192._fields[2])
                                _stmt_stack[-1].append(value_193)
                                value_194 = _storage._read_tag_722c8d56560652(value_193, _roots.operands[-1])
                                value_195 = value_194 != 0
                                if value_195:
                                    with _roots.heap.statement_context:
                                        value_196 = local_t2p_l8723_5e5442b228_171
                                        if value_196 is None:
                                            raise PortableFault(1, None)
                                        value_197 = value_196.get()
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = local_t2p_l8711_03a0159d96_0.get()
                                        _stmt_stack[-1].append(value_198)
                                        if value_198 is None:
                                            raise PortableFault(1, None)
                                        value_199 = value_198.get()
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = (value_199._fields[1].get() if value_199._addressed & (1 << 1) else value_199._fields[1])
                                        _stmt_stack[-1].append(value_200)
                                        if value_200 is None:
                                            raise PortableFault(1, None)
                                        value_201 = value_200.get()
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = local_t2p_l8724_6c2283a21c_172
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
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = value_197.capacity
                                        try:
                                            value_197.cells.append(_Cell(value_205))
                                            value_207 = len(value_197.cells)
                                            value_197.capacity = value_206 if value_207 <= value_206 else max(value_207, max(1, value_206 * 2))
                                            if value_197.capacity != value_206:
                                                value_197.owner = object()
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
                                value_208 = local_t2p_l8724_6c2283a21c_172
                                value_209 = value_208 + 1.0
                                local_t2p_l8724_6c2283a21c_172 = value_209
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
                value_210 = None
                try:
                    value_212 = local_t2p_l8711_03a0159d96_0.get()
                    if value_212 is None:
                        raise PortableFault(1, None)
                    value_213 = value_212.get()
                    value_211 = value_213
                except PortableFault as value_214:
                    value_210 = value_214
                    value_211 = None
                value_215 = local_t2p_l8723_5e5442b228_171
                if value_210 is not None:
                    raise value_210
                value_211._cell(1).value = value_215
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b(state, local_t2p_l8725_4990b0625e_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b, unit_c5781308b4b8
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b:
        from pcc_web.runtime.units.runtime_source import browser_timers_d7ba4cf44c as unit_c5781308b4b8
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b = True
    with state._heap.frame(state, (local_t2p_l8725_4990b0625e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8725_4990b0625e_0.get()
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
                    value_7 = local_t2p_l8725_4990b0625e_0.get()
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
                        local_t2p_l8726_2b9c578e26_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l8726_2b9c578e26_10)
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
                    value_16 = local_t2p_l8725_4990b0625e_0.get()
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
                        local_t2p_l8727_7af17a8973_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l8727_7af17a8973_19)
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
                    value_25 = local_t2p_l8725_4990b0625e_0.get()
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
                    value_30 = local_t2p_l8725_4990b0625e_0.get()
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
                value_33 = local_t2p_l8725_4990b0625e_0.get()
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
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf(state, local_t2p_l8728_1ecf453490_0, local_t2p_l8729_755e1fabb9_1, local_t2p_l8730_33cd55f557_2, local_t2p_l8731_10b6729d1d_3, local_t2p_l8732_40301847bc_4, local_t2p_l8733_5cd5a7f06f_5):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf = True
    with state._heap.frame(state, (local_t2p_l8728_1ecf453490_0, local_t2p_l8729_755e1fabb9_1, local_t2p_l8730_33cd55f557_2, local_t2p_l8731_10b6729d1d_3, local_t2p_l8732_40301847bc_4, local_t2p_l8733_5cd5a7f06f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8728_1ecf453490_0.get()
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
                        value_11 = local_t2p_l8728_1ecf453490_0.get()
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
                value_14 = local_t2p_l8729_755e1fabb9_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l8732_40301847bc_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8733_5cd5a7f06f_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_16, value_19, value_21)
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
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff(state, local_t2p_l8734_e1801fa09b_0, local_t2p_l8735_a060289ae4_1, local_t2p_l8736_df3ac8bea4_2, local_t2p_l8737_6cfdc998f5_3, local_t2p_l8738_e747ce99f1_4, local_t2p_l8739_fe1b6ceafc_5, local_t2p_l8740_a9349cbb85_6, local_t2p_l8741_c682f6fd0a_7):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff, unit_302496467c1c, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff = True
    with state._heap.frame(state, (local_t2p_l8734_e1801fa09b_0, local_t2p_l8735_a060289ae4_1, local_t2p_l8736_df3ac8bea4_2, local_t2p_l8737_6cfdc998f5_3, local_t2p_l8738_e747ce99f1_4, local_t2p_l8739_fe1b6ceafc_5, local_t2p_l8740_a9349cbb85_6, local_t2p_l8741_c682f6fd0a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8740_a9349cbb85_6.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 != 0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l8740_a9349cbb85_6.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                    value_15 = value_14 != 1
                    value_12 = value_15
                value_16 = value_12
                if value_12:
                    value_17 = local_t2p_l8740_a9349cbb85_6.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l8736_df3ac8bea4_2.get()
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
                value_27 = local_t2p_l8741_c682f6fd0a_7.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = len(value_28.cells)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = float(value_30)
                value_32 = value_31 == 0.0
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l8737_6cfdc998f5_3.get()
                        value_34 = "Failed to execute '" + value_33
                        value_35 = value_34 + "' on 'Window': 1 argument required, but only 0 present."
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_36)
                        _stmt_stack[-1].append(value_37)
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
                value_38 = local_t2p_l8735_a060289ae4_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l8737_6cfdc998f5_3.get()
                value_42 = value_41 == "reportError"
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l8734_e1801fa09b_0.get()
                        _stmt_stack[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l8741_c682f6fd0a_7.get()
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = 0.0
                        if math.isnan(value_48):
                            value_48 = 0
                        elif math.isinf(value_48):
                            value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                        else:
                            value_48 = int(value_48)
                        value_49 = int(value_48) & ((1 << 64) - 1)
                        if value_49 < 0 or value_49 >= len(value_47.cells):
                            raise PortableFault(1, None)
                        value_50 = value_47.cells[value_49].get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _storage._copy_722c8d56560652(value_50, False)
                        _stmt_stack[-1].append(value_51)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_52 = value_45.invoke(value_51)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_53)
                        _roots.operands[0].append(value_53)
                        return value_53
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l8737_6cfdc998f5_3.get()
                value_55 = value_54 == "cancelIdleCallback"
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l8741_c682f6fd0a_7.get()
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = 0.0
                        if math.isnan(value_58):
                            value_58 = 0
                        elif math.isinf(value_58):
                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                        else:
                            value_58 = int(value_58)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        if value_59 < 0 or value_59 >= len(value_57.cells):
                            raise PortableFault(1, None)
                        value_60 = value_57.cells[value_59].get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _storage._copy_722c8d56560652(value_60, False)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_62)
                        local_t2p_l8742_12b33aade4_63 = value_63
                    except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l8743_54dff6cfb7_64 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_66 = local_t2p_l8743_54dff6cfb7_64
                                    value_67 = local_t2p_l8735_a060289ae4_1.get()
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_71 = len(value_70.cells)
                                    value_72 = int(value_71) & ((1 << 64) - 1)
                                    value_73 = float(value_72)
                                    value_74 = value_66 < value_73
                                    value_75 = value_74
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_75:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_76 = local_t2p_l8735_a060289ae4_1.get()
                                        _stmt_stack[-1].append(value_76)
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                                        _stmt_stack[-1].append(value_78)
                                        if value_78 is None:
                                            raise PortableFault(1, None)
                                        value_79 = value_78.get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = local_t2p_l8743_54dff6cfb7_64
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
                                        value_86 = local_t2p_l8742_12b33aade4_63
                                        value_87 = value_85 == value_86
                                        if value_87:
                                            def value_88():
                                                nonlocal local_t2p_l8742_12b33aade4_63, local_t2p_l8743_54dff6cfb7_64
                                                with _roots.heap.statement_context:
                                                    value_89 = None
                                                    try:
                                                        value_91 = local_t2p_l8735_a060289ae4_1.get()
                                                        _stmt_stack[-1].append(value_91)
                                                        if value_91 is None:
                                                            raise PortableFault(1, None)
                                                        value_92 = value_91.get()
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                                                        _stmt_stack[-1].append(value_93)
                                                        if value_93 is None:
                                                            raise PortableFault(1, None)
                                                        value_94 = value_93.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = local_t2p_l8743_54dff6cfb7_64
                                                        value_96 = value_95
                                                        if math.isnan(value_96):
                                                            value_96 = 0
                                                        elif math.isinf(value_96):
                                                            value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                                        else:
                                                            value_96 = int(value_96)
                                                        value_97 = int(value_96) & ((1 << 64) - 1)
                                                        if value_97 < 0 or value_97 >= len(value_94.cells):
                                                            raise PortableFault(1, None)
                                                        value_98 = value_94.cells[value_97].get()
                                                        _stmt_stack[-1].append(value_98)
                                                        if value_98 is None:
                                                            raise PortableFault(1, None)
                                                        value_99 = value_98.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        value_90 = value_99
                                                    except PortableFault as value_100:
                                                        value_89 = value_100
                                                        value_90 = None
                                                    value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                    _stmt_stack[-1].append(value_101)
                                                    if value_89 is not None:
                                                        raise value_89
                                                    value_90._cell(2).value = _storage._store_722c8d56560652(value_90._cell(2).value, value_101)
                                            value_88()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_102 = local_t2p_l8743_54dff6cfb7_64
                                        value_103 = value_102 + 1.0
                                        local_t2p_l8743_54dff6cfb7_64 = value_103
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
                        value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_104)
                        _roots.operands[0].append(value_104)
                        return value_104
                    except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l8737_6cfdc998f5_3.get()
                value_106 = value_105 == "requestIdleCallback"
                if value_106:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l8741_c682f6fd0a_7.get()
                        _stmt_stack[-1].append(value_107)
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = 0.0
                        if math.isnan(value_109):
                            value_109 = 0
                        elif math.isinf(value_109):
                            value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                        else:
                            value_109 = int(value_109)
                        value_110 = int(value_109) & ((1 << 64) - 1)
                        if value_110 < 0 or value_110 >= len(value_108.cells):
                            raise PortableFault(1, None)
                        value_111 = value_108.cells[value_110].get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _storage._copy_722c8d56560652(value_111, False)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_113)
                        value_115 = not (value_114)
                        if value_115:
                            _stmt_stack.append([])
                            try:
                                value_116 = _Cell("Failed to execute 'requestIdleCallback' on 'Window': The callback provided as parameter 1 is not a function.")
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_116)
                                _stmt_stack[-1].append(value_117)
                                _roots.operands[0].append(value_117)
                                return value_117
                            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l8744_604ecafb06_117 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l8741_c682f6fd0a_7.get()
                        _stmt_stack[-1].append(value_119)
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = len(value_120.cells)
                        value_122 = int(value_121) & ((1 << 64) - 1)
                        value_123 = float(value_122)
                        value_124 = value_123 > 1.0
                        value_125 = value_124
                        if value_124:
                            value_126 = local_t2p_l8741_c682f6fd0a_7.get()
                            _stmt_stack[-1].append(value_126)
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126.get()
                            _stmt_stack[-1].append(value_127)
                            value_128 = 1.0
                            if math.isnan(value_128):
                                value_128 = 0
                            elif math.isinf(value_128):
                                value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                            else:
                                value_128 = int(value_128)
                            value_129 = int(value_128) & ((1 << 64) - 1)
                            if value_129 < 0 or value_129 >= len(value_127.cells):
                                raise PortableFault(1, None)
                            value_130 = value_127.cells[value_129].get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = _storage._read_tag_722c8d56560652(value_130, _roots.operands[-1])
                            value_132 = value_131 != 0
                            value_125 = value_132
                        value_133 = value_125
                        if value_125:
                            value_134 = local_t2p_l8741_c682f6fd0a_7.get()
                            _stmt_stack[-1].append(value_134)
                            if value_134 is None:
                                raise PortableFault(1, None)
                            value_135 = value_134.get()
                            _stmt_stack[-1].append(value_135)
                            value_136 = 1.0
                            if math.isnan(value_136):
                                value_136 = 0
                            elif math.isinf(value_136):
                                value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                            else:
                                value_136 = int(value_136)
                            value_137 = int(value_136) & ((1 << 64) - 1)
                            if value_137 < 0 or value_137 >= len(value_135.cells):
                                raise PortableFault(1, None)
                            value_138 = value_135.cells[value_137].get()
                            _stmt_stack[-1].append(value_138)
                            value_139 = _storage._read_tag_722c8d56560652(value_138, _roots.operands[-1])
                            value_140 = value_139 != 1
                            value_133 = value_140
                        if value_133:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_141 = local_t2p_l8741_c682f6fd0a_7.get()
                                    _stmt_stack[-1].append(value_141)
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = 1.0
                                    if math.isnan(value_143):
                                        value_143 = 0
                                    elif math.isinf(value_143):
                                        value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                                    else:
                                        value_143 = int(value_143)
                                    value_144 = int(value_143) & ((1 << 64) - 1)
                                    if value_144 < 0 or value_144 >= len(value_142.cells):
                                        raise PortableFault(1, None)
                                    value_145 = value_142.cells[value_144].get()
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _storage._read_tag_722c8d56560652(value_145, _roots.operands[-1])
                                    value_147 = value_146 != 7
                                    if value_147:
                                        def value_148():
                                            nonlocal local_t2p_l8744_604ecafb06_117
                                            with _roots.heap.statement_context:
                                                value_149 = _Cell("Failed to execute 'requestIdleCallback' on 'Window': The provided value is not of type 'IdleRequestOptions'.")
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_149)
                                                _stmt_stack[-1].append(value_150)
                                                _roots.operands[0].append(value_150)
                                                return (value_150,)
                                        _forwarded = value_148()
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
                                    value_151 = local_t2p_l8741_c682f6fd0a_7.get()
                                    _stmt_stack[-1].append(value_151)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_152 = value_151.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = 1.0
                                    if math.isnan(value_153):
                                        value_153 = 0
                                    elif math.isinf(value_153):
                                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                    else:
                                        value_153 = int(value_153)
                                    value_154 = int(value_153) & ((1 << 64) - 1)
                                    if value_154 < 0 or value_154 >= len(value_152.cells):
                                        raise PortableFault(1, None)
                                    value_155 = value_152.cells[value_154].get()
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _storage._copy_722c8d56560652(value_155, False)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell("timeout")
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_157, value_158)
                                    _stmt_stack[-1].append(value_159)
                                    local_t2p_l8745_cb9fec00b0_159 = _roots.bind(_Cell(value_159))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_161 = local_t2p_l8745_cb9fec00b0_159.get()
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _storage._read_tag_722c8d56560652(value_161, _roots.operands[-1])
                                    value_163 = value_162 != 0
                                    if value_163:
                                        def value_164():
                                            nonlocal local_t2p_l8744_604ecafb06_117
                                            with _roots.heap.statement_context:
                                                value_165 = local_t2p_l8745_cb9fec00b0_159.get()
                                                _stmt_stack[-1].append(value_165)
                                                value_166 = _storage._copy_722c8d56560652(value_165, False)
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = _Cell(value_166)
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_167)
                                                local_t2p_l8744_604ecafb06_117 = value_168
                                        value_164()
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
                        value_169 = local_t2p_l8735_a060289ae4_1.get()
                        if value_169 is None:
                            raise PortableFault(1, None)
                        value_170 = value_169.get()
                        value_171 = (value_170._fields[0].get() if value_170._addressed & (1 << 0) else value_170._fields[0])
                        value_172 = value_171 + 1.0
                        local_t2p_l8746_821b6fdf1d_172 = value_172
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_174 = None
                        try:
                            value_176 = local_t2p_l8735_a060289ae4_1.get()
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            value_175 = value_177
                        except PortableFault as value_178:
                            value_174 = value_178
                            value_175 = None
                        value_179 = local_t2p_l8746_821b6fdf1d_172
                        if value_174 is not None:
                            raise value_174
                        value_175._cell(0).value = value_179
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_180 = local_t2p_l8735_a060289ae4_1.get()
                        _stmt_stack[-1].append(value_180)
                        if value_180 is None:
                            raise PortableFault(1, None)
                        value_181 = value_180.get()
                        _stmt_stack[-1].append(value_181)
                        value_182 = (value_181._fields[7].get() if value_181._addressed & (1 << 7) else value_181._fields[7])
                        value_183 = not (value_182)
                        if value_183:
                            _stmt_stack.append([])
                            try:
                                value_184 = local_t2p_l8735_a060289ae4_1.get()
                                _stmt_stack[-1].append(value_184)
                                if value_184 is None:
                                    raise PortableFault(1, None)
                                value_185 = value_184.get()
                                _stmt_stack[-1].append(value_185)
                                value_186 = (value_185._fields[1].get() if value_185._addressed & (1 << 1) else value_185._fields[1])
                                _stmt_stack[-1].append(value_186)
                                if value_186 is None:
                                    raise PortableFault(1, None)
                                value_187 = value_186.get()
                                _stmt_stack[-1].append(value_187)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_188 = local_t2p_l8746_821b6fdf1d_172
                                        value_189 = local_t2p_l8741_c682f6fd0a_7.get()
                                        _stmt_stack[-1].append(value_189)
                                        if value_189 is None:
                                            raise PortableFault(1, None)
                                        value_190 = value_189.get()
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = 0.0
                                        if math.isnan(value_191):
                                            value_191 = 0
                                        elif math.isinf(value_191):
                                            value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                                        else:
                                            value_191 = int(value_191)
                                        value_192 = int(value_191) & ((1 << 64) - 1)
                                        if value_192 < 0 or value_192 >= len(value_190.cells):
                                            raise PortableFault(1, None)
                                        value_193 = value_190.cells[value_192].get()
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = _storage._copy_722c8d56560652(value_193, False)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = local_t2p_l8744_604ecafb06_117
                                        value_196 = value_195 == 0.0
                                        if value_196:
                                            value_198 = -(1.0)
                                            value_197 = value_198
                                        else:
                                            value_199 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                                            value_200 = local_t2p_l8744_604ecafb06_117
                                            value_201 = value_199 + value_200
                                            value_197 = value_201
                                        value_202 = _roots.keep(Type_t2p_rt_browser_document_tasks_ts_IdleReq_2df845c45b(value_188, value_197, value_194))
                                        local_t2p_l8747_1559ea37e8_202 = _roots.bind(_Cell(value_202))
                                    value_204 = _roots.keep(local_t2p_l8747_1559ea37e8_202)
                                    value_205 = value_204
                                value_206 = value_187.capacity
                                try:
                                    value_187.cells.append(_Cell(value_205))
                                    value_207 = len(value_187.cells)
                                    value_187.capacity = value_206 if value_207 <= value_206 else max(value_207, max(1, value_206 * 2))
                                    if value_187.capacity != value_206:
                                        value_187.owner = object()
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
                        value_208 = local_t2p_l8746_821b6fdf1d_172
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_209)
                        _stmt_stack[-1].append(value_210)
                        _roots.operands[0].append(value_210)
                        return value_210
                    except (_Return, _Thrown) as _stmt_error:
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
                value_211 = local_t2p_l8737_6cfdc998f5_3.get()
                value_212 = value_211 == "cancelAnimationFrame"
                if value_212:
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l8741_c682f6fd0a_7.get()
                        _stmt_stack[-1].append(value_213)
                        if value_213 is None:
                            raise PortableFault(1, None)
                        value_214 = value_213.get()
                        _stmt_stack[-1].append(value_214)
                        value_215 = 0.0
                        if math.isnan(value_215):
                            value_215 = 0
                        elif math.isinf(value_215):
                            value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                        else:
                            value_215 = int(value_215)
                        value_216 = int(value_215) & ((1 << 64) - 1)
                        if value_216 < 0 or value_216 >= len(value_214.cells):
                            raise PortableFault(1, None)
                        value_217 = value_214.cells[value_216].get()
                        _stmt_stack[-1].append(value_217)
                        value_218 = _storage._copy_722c8d56560652(value_217, False)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_219)
                        local_t2p_l8748_253cfdd8d5_220 = value_220
                    except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l8749_e485fa4e72_221 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_223 = local_t2p_l8749_e485fa4e72_221
                                    value_224 = local_t2p_l8735_a060289ae4_1.get()
                                    if value_224 is None:
                                        raise PortableFault(1, None)
                                    value_225 = value_224.get()
                                    value_226 = (value_225._fields[3].get() if value_225._addressed & (1 << 3) else value_225._fields[3])
                                    if value_226 is None:
                                        raise PortableFault(1, None)
                                    value_227 = value_226.get()
                                    value_228 = len(value_227.cells)
                                    value_229 = int(value_228) & ((1 << 64) - 1)
                                    value_230 = float(value_229)
                                    value_231 = value_223 < value_230
                                    value_232 = value_231
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_232:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_233 = local_t2p_l8735_a060289ae4_1.get()
                                        _stmt_stack[-1].append(value_233)
                                        if value_233 is None:
                                            raise PortableFault(1, None)
                                        value_234 = value_233.get()
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = (value_234._fields[3].get() if value_234._addressed & (1 << 3) else value_234._fields[3])
                                        _stmt_stack[-1].append(value_235)
                                        if value_235 is None:
                                            raise PortableFault(1, None)
                                        value_236 = value_235.get()
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = local_t2p_l8749_e485fa4e72_221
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
                                        _stmt_stack[-1].append(value_240)
                                        if value_240 is None:
                                            raise PortableFault(1, None)
                                        value_241 = value_240.get()
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = (value_241._fields[0].get() if value_241._addressed & (1 << 0) else value_241._fields[0])
                                        value_243 = local_t2p_l8748_253cfdd8d5_220
                                        value_244 = value_242 == value_243
                                        if value_244:
                                            def value_245():
                                                nonlocal local_t2p_l8748_253cfdd8d5_220, local_t2p_l8749_e485fa4e72_221
                                                with _roots.heap.statement_context:
                                                    value_246 = None
                                                    try:
                                                        value_248 = local_t2p_l8735_a060289ae4_1.get()
                                                        _stmt_stack[-1].append(value_248)
                                                        if value_248 is None:
                                                            raise PortableFault(1, None)
                                                        value_249 = value_248.get()
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = (value_249._fields[3].get() if value_249._addressed & (1 << 3) else value_249._fields[3])
                                                        _stmt_stack[-1].append(value_250)
                                                        if value_250 is None:
                                                            raise PortableFault(1, None)
                                                        value_251 = value_250.get()
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = local_t2p_l8749_e485fa4e72_221
                                                        value_253 = value_252
                                                        if math.isnan(value_253):
                                                            value_253 = 0
                                                        elif math.isinf(value_253):
                                                            value_253 = ((1 << 64) - 1) if value_253 > 0 else 0
                                                        else:
                                                            value_253 = int(value_253)
                                                        value_254 = int(value_253) & ((1 << 64) - 1)
                                                        if value_254 < 0 or value_254 >= len(value_251.cells):
                                                            raise PortableFault(1, None)
                                                        value_255 = value_251.cells[value_254].get()
                                                        _stmt_stack[-1].append(value_255)
                                                        if value_255 is None:
                                                            raise PortableFault(1, None)
                                                        value_256 = value_255.get()
                                                        _stmt_stack[-1].append(value_256)
                                                        value_247 = value_256
                                                    except PortableFault as value_257:
                                                        value_246 = value_257
                                                        value_247 = None
                                                    value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                    _stmt_stack[-1].append(value_258)
                                                    if value_246 is not None:
                                                        raise value_246
                                                    value_247._cell(1).value = _storage._store_722c8d56560652(value_247._cell(1).value, value_258)
                                            value_245()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_259 = local_t2p_l8749_e485fa4e72_221
                                        value_260 = value_259 + 1.0
                                        local_t2p_l8749_e485fa4e72_221 = value_260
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
                        value_261 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_261)
                        _roots.operands[0].append(value_261)
                        return value_261
                    except (_Return, _Thrown) as _stmt_error:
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
                value_262 = local_t2p_l8741_c682f6fd0a_7.get()
                _stmt_stack[-1].append(value_262)
                if value_262 is None:
                    raise PortableFault(1, None)
                value_263 = value_262.get()
                _stmt_stack[-1].append(value_263)
                value_264 = 0.0
                if math.isnan(value_264):
                    value_264 = 0
                elif math.isinf(value_264):
                    value_264 = ((1 << 64) - 1) if value_264 > 0 else 0
                else:
                    value_264 = int(value_264)
                value_265 = int(value_264) & ((1 << 64) - 1)
                if value_265 < 0 or value_265 >= len(value_263.cells):
                    raise PortableFault(1, None)
                value_266 = value_263.cells[value_265].get()
                _stmt_stack[-1].append(value_266)
                value_267 = _storage._copy_722c8d56560652(value_266, False)
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_268)
                value_270 = not (value_269)
                if value_270:
                    _stmt_stack.append([])
                    try:
                        value_271 = _Cell("Failed to execute 'requestAnimationFrame' on 'Window': The callback provided as parameter 1 is not a function.")
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_271)
                        _stmt_stack[-1].append(value_272)
                        _roots.operands[0].append(value_272)
                        return value_272
                    except (_Return, _Thrown) as _stmt_error:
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
                value_273 = local_t2p_l8735_a060289ae4_1.get()
                if value_273 is None:
                    raise PortableFault(1, None)
                value_274 = value_273.get()
                value_275 = (value_274._fields[2].get() if value_274._addressed & (1 << 2) else value_274._fields[2])
                value_276 = value_275 + 1.0
                local_t2p_l8750_05a98f7005_276 = value_276
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_278 = None
                try:
                    value_280 = local_t2p_l8735_a060289ae4_1.get()
                    if value_280 is None:
                        raise PortableFault(1, None)
                    value_281 = value_280.get()
                    value_279 = value_281
                except PortableFault as value_282:
                    value_278 = value_282
                    value_279 = None
                value_283 = local_t2p_l8750_05a98f7005_276
                if value_278 is not None:
                    raise value_278
                value_279._cell(2).value = value_283
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_284 = local_t2p_l8735_a060289ae4_1.get()
                _stmt_stack[-1].append(value_284)
                if value_284 is None:
                    raise PortableFault(1, None)
                value_285 = value_284.get()
                _stmt_stack[-1].append(value_285)
                value_286 = (value_285._fields[3].get() if value_285._addressed & (1 << 3) else value_285._fields[3])
                _stmt_stack[-1].append(value_286)
                if value_286 is None:
                    raise PortableFault(1, None)
                value_287 = value_286.get()
                _stmt_stack[-1].append(value_287)
                with _roots.heap.scope_context:
                    try:
                        value_288 = local_t2p_l8750_05a98f7005_276
                        value_289 = local_t2p_l8741_c682f6fd0a_7.get()
                        if value_289 is None:
                            raise PortableFault(1, None)
                        value_290 = value_289.get()
                        value_291 = 0.0
                        if math.isnan(value_291):
                            value_291 = 0
                        elif math.isinf(value_291):
                            value_291 = ((1 << 64) - 1) if value_291 > 0 else 0
                        else:
                            value_291 = int(value_291)
                        value_292 = int(value_291) & ((1 << 64) - 1)
                        if value_292 < 0 or value_292 >= len(value_290.cells):
                            raise PortableFault(1, None)
                        value_293 = value_290.cells[value_292].get()
                        value_294 = _storage._copy_722c8d56560652(value_293, False)
                        value_295 = Type_t2p_rt_browser_document_tasks_ts_FrameRe_c701bfcabd(value_288, value_294)
                        local_t2p_l8751_e0ae23d8f0_295 = _roots.bind(_Cell(value_295))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_297 = _roots.keep(local_t2p_l8751_e0ae23d8f0_295)
                    value_298 = value_297
                value_299 = value_287.capacity
                try:
                    value_287.cells.append(_Cell(value_298))
                    value_300 = len(value_287.cells)
                    value_287.capacity = value_299 if value_300 <= value_299 else max(value_300, max(1, value_299 * 2))
                    if value_287.capacity != value_299:
                        value_287.owner = object()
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
                value_301 = local_t2p_l8750_05a98f7005_276
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_302)
                _stmt_stack[-1].append(value_303)
                _roots.operands[0].append(value_303)
                return value_303
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f(state, local_t2p_l8752_18c6dd821a_0, local_t2p_l8753_5775f67800_1, local_t2p_l8754_987a6f7f3e_2, local_t2p_l8755_fed4b14062_3, local_t2p_l8756_21e839c747_4, local_t2p_l8757_d61e198881_5):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f = True
    with state._heap.frame(state, (local_t2p_l8752_18c6dd821a_0, local_t2p_l8753_5775f67800_1, local_t2p_l8754_987a6f7f3e_2, local_t2p_l8755_fed4b14062_3, local_t2p_l8756_21e839c747_4, local_t2p_l8757_d61e198881_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8756_21e839c747_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l8756_21e839c747_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l8756_21e839c747_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l8753_5775f67800_1.get()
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
                value_25 = local_t2p_l8752_18c6dd821a_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[7].get() if value_26._addressed & (1 << 7) else value_26._fields[7])
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_28)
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09(state, local_t2p_l8758_b11165f2d0_0, local_t2p_l8759_2722f4b8c3_1):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09 = True
    with state._heap.frame(state, (local_t2p_l8758_b11165f2d0_0, local_t2p_l8759_2722f4b8c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8758_b11165f2d0_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[7].get() if value_4._addressed & (1 << 7) else value_4._fields[7])
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                value_7 = local_t2p_l8758_b11165f2d0_0.get()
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
                value_12 = local_t2p_l8759_2722f4b8c3_1.get()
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
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208(state, local_t2p_l8760_ca7b1a03dc_0):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208, unit_84ec445782d0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208 = True
    with state._heap.frame(state, (local_t2p_l8760_ca7b1a03dc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8760_ca7b1a03dc_0.get()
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
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885(state, local_t2p_l8761_f1b130727e_0, local_t2p_l8762_9d3a826c04_1):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885, unit_84ec445782d0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885 = True
    with state._heap.frame(state, (local_t2p_l8761_f1b130727e_0, local_t2p_l8762_9d3a826c04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8762_9d3a826c04_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l8761_f1b130727e_0.get()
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
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e(state, local_t2p_l8763_35bac3c1d2_0):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e, unit_84ec445782d0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e = True
    with state._heap.frame(state, (local_t2p_l8763_35bac3c1d2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8763_35bac3c1d2_0.get()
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
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420(state, local_t2p_l8764_4dc6049984_0, local_t2p_l8765_2f689e6d97_1, local_t2p_l8766_ec5aa64155_2):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420 = True
    with state._heap.frame(state, (local_t2p_l8764_4dc6049984_0, local_t2p_l8765_2f689e6d97_1, local_t2p_l8766_ec5aa64155_2,)) as _roots:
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
                            value_6 = local_t2p_l8766_ec5aa64155_2.get()
                            _stmt_stack[-1].append(value_6)
                            value_7 = _storage._copy_722c8d56560652(value_6, False)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = local_t2p_l8764_4dc6049984_0.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
                            _stmt_stack[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                            _stmt_stack[-1].append(value_13)
                            value_14 = _storage._copy_722c8d56560652(value_13, False)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l8765_2f689e6d97_1.get()
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _roots.keep(_Vector([value_19], 1))
                                    local_t2p_l8767_38fd11a020_20 = _roots.bind(_Cell(value_20))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_22 = _roots.keep(local_t2p_l8767_38fd11a020_20)
                                value_23 = value_22
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_8, value_15, value_24)
                            _stmt_stack[-1].append(value_25)
                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_5.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l8768_4805cb197e_25 = _roots.bind(_Cell(value_5.value))
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l8764_4dc6049984_0.get()
                                    _stmt_stack[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                                    _stmt_stack[-1].append(value_29)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = (value_30._fields[5].get() if value_30._addressed & (1 << 5) else value_30._fields[5])
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l8768_4805cb197e_25.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                                    _stmt_stack[-1].append(value_33)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_31.invoke(value_33)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_35)
                raise _Return(value_35)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e(state, local_t2p_l8769_02b681d60d_0, local_t2p_l8770_c028cf8748_1, local_t2p_l8771_a8ad6c7763_2, local_t2p_l8772_edab25611b_3):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e = True
    with state._heap.frame(state, (local_t2p_l8769_02b681d60d_0, local_t2p_l8770_c028cf8748_1, local_t2p_l8771_a8ad6c7763_2, local_t2p_l8772_edab25611b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8771_a8ad6c7763_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l8770_c028cf8748_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13)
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
                value_15 = local_t2p_l8769_02b681d60d_0.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_16)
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

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11(state, local_t2p_l8773_0b09336c51_0, local_t2p_l8774_e28e3d427b_1, local_t2p_l8775_66d7bb3d53_2, local_t2p_l8776_10bc432c85_3, local_t2p_l8777_6511fa25d9_4, local_t2p_l8778_0c50f752ff_5):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11, unit_302496467c1c, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11 = True
    with state._heap.frame(state, (local_t2p_l8773_0b09336c51_0, local_t2p_l8774_e28e3d427b_1, local_t2p_l8775_66d7bb3d53_2, local_t2p_l8776_10bc432c85_3, local_t2p_l8777_6511fa25d9_4, local_t2p_l8778_0c50f752ff_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8777_6511fa25d9_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8776_10bc432c85_3.get()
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
                value_17 = local_t2p_l8774_e28e3d427b_1.get()
                value_18 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                value_19 = value_17 - value_18
                local_t2p_l8779_32f4ffaaa0_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l8775_66d7bb3d53_2.get()
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l8773_0b09336c51_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[7].get() if value_24._addressed & (1 << 7) else value_24._fields[7])
                    value_22 = value_25
                value_26 = value_22
                if not value_22:
                    value_27 = local_t2p_l8779_32f4ffaaa0_19
                    value_28 = value_27 <= 0.0
                    value_26 = value_28
                if value_26:
                    value_29 = 0.0
                else:
                    value_30 = local_t2p_l8779_32f4ffaaa0_19
                    value_29 = value_30
                value_31 = _Cell(value_29)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_31)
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
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6(state, local_t2p_l8780_cd74f7e78a_0, local_t2p_l8781_4763d9eb55_1, local_t2p_l8782_4caa2b869c_2):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6 = True
    with state._heap.frame(state, (local_t2p_l8780_cd74f7e78a_0, local_t2p_l8781_4763d9eb55_1, local_t2p_l8782_4caa2b869c_2,)) as _roots:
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
                            value_6 = local_t2p_l8781_4763d9eb55_1.get()
                            _stmt_stack[-1].append(value_6)
                            value_7 = _storage._copy_722c8d56560652(value_6, False)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            with _roots.heap.scope_context:
                                try:
                                    value_11 = local_t2p_l8782_4caa2b869c_2.get()
                                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                                    value_13 = _Cell(value_12)
                                    value_14 = _Vector([value_13], 1)
                                    local_t2p_l8783_4d73cd5608_14 = _roots.bind(_Cell(value_14))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_16 = _roots.keep(local_t2p_l8783_4d73cd5608_14)
                                value_17 = value_16
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_8, value_10, value_18)
                            _stmt_stack[-1].append(value_19)
                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_5.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l8784_e5b7e1e596_19 = _roots.bind(_Cell(value_5.value))
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l8780_cd74f7e78a_0.get()
                                    _stmt_stack[-1].append(value_21)
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
                                    _stmt_stack[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l8784_e5b7e1e596_19.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                                    _stmt_stack[-1].append(value_27)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_25.invoke(value_27)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_29)
                raise _Return(value_29)
            except (_Return, _Thrown) as _stmt_error:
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
