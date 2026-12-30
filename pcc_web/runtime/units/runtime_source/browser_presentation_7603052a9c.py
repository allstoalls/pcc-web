# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_presentation_ts_RuleText__ba0ce9df17(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663730373236353733363536653734363137343639366636653566373437335f733532373536633635353436353738373435663334333433343338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_weight_0844df8fee(self):
        return self._cell(0)

    @property
    def _slot_json_02bd175f32(self):
        return self._cell(1)

    @property
    def _slot_pseudo_e0b714bf90(self):
        return self._cell(2)

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(3)

    @property
    def _slot_conditionsKnown_4d06e87c8f(self):
        return self._cell(4)

    @property
    def _slot_enabled_fb9cf75606(self):
        return self._cell(5)

    @property
    def _slot_specificities_bfa22cc7a8(self):
        return self._cell(6)

class Type_t2p_rt_browser_presentation_ts_SheetFram_61e1780a8e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663730373236353733363536653734363137343639366636653566373437335f73353336383635363537343436373236313664363535663334333533393332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_program_1310ca2c89(self):
        return self._cell(0)

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(1)

    @property
    def _slot_reduced_c454a45591(self):
        return self._cell(2)

    @property
    def _slot_rules_6c621d1a05(self):
        return self._cell(3)

class Type_t2p_rt_browser_presentation_ts_NodeFrame_2d847bc762(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663730373236353733363536653734363137343639366636653566373437335f7334653666363436353436373236313664363535663334333833333336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(0)

    @property
    def _slot_reads_3566cf23ec(self):
        return self._cell(1)

    @property
    def _slot_json_02bd175f32(self):
        return self._cell(2)

    @property
    def _slot_parent_e47125968b(self):
        return self._cell(3)

    @property
    def _slot_children_10910087de(self):
        return self._cell(4)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(5)

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_1bf4c08309 = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_1bf4c08309(state, local_t2p_l11734_758109556e_0) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_1bf4c08309"
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_1bf4c08309, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_1bf4c08309:
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_1bf4c08309 = True
    with state._heap.frame(state, (local_t2p_l11734_758109556e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l11734_758109556e_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                local_t2p_l11735_9ac09ed33f_4 = value_4
                _roots.scopes[-1].append(local_t2p_l11735_9ac09ed33f_4)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l11735_9ac09ed33f_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = not (value_8)
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l11735_9ac09ed33f_4
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
                    value_14 = not (value_13)
                    value_10 = value_14
                value_15 = value_10
                if not value_10:
                    value_16 = local_t2p_l11735_9ac09ed33f_4
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                    value_19 = value_18 < 0.0
                    value_15 = value_19
                if value_15:
                    try:
                        return ""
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
                value_20 = local_t2p_l11734_758109556e_0.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11735_9ac09ed33f_4
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8(state, value_23, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l11736_096a68ef96_28 = value_28
                _roots.scopes[-1].append(local_t2p_l11736_096a68ef96_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l11736_096a68ef96_28
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = len(value_31.cells)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = float(value_33)
                value_35 = value_34 != 2.0
                if value_35:
                    try:
                        return ""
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
                with _roots.heap.scope_context:
                    try:
                        value_36 = local_t2p_l11735_9ac09ed33f_4
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        local_t2p_l11737_05a4e575a6_38 = value_38
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l11737_05a4e575a6_38
                    value_41 = value_40 == 0.0
                    if value_41:
                        value_42 = "0"
                    else:
                        value_43 = local_t2p_l11737_05a4e575a6_38
                        value_44 = _roots.keep(_t2p_float_text(value_43, 64, "Decimal"))
                        value_42 = value_44
                    value_45 = _roots.keep(value_42)
                value_46 = ",\"caret\":{\"host\":" + value_45
                value_47 = value_46 + ",\"node\":"
                with _roots.heap.scope_context:
                    try:
                        value_48 = local_t2p_l11736_096a68ef96_28
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        value_50 = 0.0
                        if math.isnan(value_50):
                            value_50 = 0
                        elif math.isinf(value_50):
                            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                        else:
                            value_50 = int(value_50)
                        value_51 = int(value_50) & ((1 << 64) - 1)
                        if value_51 < 0 or value_51 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_52 = value_49.cells[value_51].get()
                        local_t2p_l11738_729b9bb760_52 = value_52
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = local_t2p_l11738_729b9bb760_52
                    value_55 = value_54 == 0.0
                    if value_55:
                        value_56 = "0"
                    else:
                        value_57 = local_t2p_l11738_729b9bb760_52
                        value_58 = _roots.keep(_t2p_float_text(value_57, 64, "Decimal"))
                        value_56 = value_58
                    value_59 = _roots.keep(value_56)
                value_60 = value_47 + value_59
                value_61 = value_60 + ",\"offset\":"
                with _roots.heap.scope_context:
                    try:
                        value_62 = local_t2p_l11736_096a68ef96_28
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        value_64 = 1.0
                        if math.isnan(value_64):
                            value_64 = 0
                        elif math.isinf(value_64):
                            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                        else:
                            value_64 = int(value_64)
                        value_65 = int(value_64) & ((1 << 64) - 1)
                        if value_65 < 0 or value_65 >= len(value_63.cells):
                            raise PortableFault(1, None)
                        value_66 = value_63.cells[value_65].get()
                        local_t2p_l11739_589a7a1eea_66 = value_66
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = local_t2p_l11739_589a7a1eea_66
                    value_69 = value_68 == 0.0
                    if value_69:
                        value_70 = "0"
                    else:
                        value_71 = local_t2p_l11739_589a7a1eea_66
                        value_72 = _roots.keep(_t2p_float_text(value_71, 64, "Decimal"))
                        value_70 = value_72
                    value_73 = _roots.keep(value_70)
                value_74 = value_61 + value_73
                value_75 = value_74 + ",\"active\":"
                value_76 = local_t2p_l11735_9ac09ed33f_4
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[2].get() if value_77._addressed & (1 << 2) else value_77._fields[2])
                if value_78:
                    value_79 = "true"
                else:
                    value_79 = "false"
                value_80 = value_75 + value_79
                value_81 = value_80 + "}"
                return value_81
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_presentation_ts_active_16_114853d245 = False
def fn_t2p_rt_browser_presentation_ts_active_16_114853d245(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_active_16_114853d245"
    global _linked_fn_t2p_rt_browser_presentation_ts_active_16_114853d245, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_presentation_ts_active_16_114853d245:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_presentation_ts_active_16_114853d245 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_browser_presentation_ts_checked_1_b6eca16969.get()
                value_2 = not (value_1)
                if value_2:
                    with _roots.heap.scope_context:
                        try:
                            state.global_t2p_rt_browser_presentation_ts_checked_1_b6eca16969.value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_3 = _Cell("TAGC_PRESENTATION")
                            _stmt_stack[-1].append(value_3)
                            value_4 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_3)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l11740_5204d19faf_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l11740_5204d19faf_4)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_6 = local_t2p_l11740_5204d19faf_4
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                            value_9 = value_8
                            if value_8:
                                value_10 = local_t2p_l11740_5204d19faf_4
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                                value_13 = value_12 == "1"
                                value_9 = value_13
                            state.global_t2p_rt_browser_presentation_ts_enabled_1_b8d0c27954.value = value_9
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
                value_14 = state.global_t2p_rt_browser_presentation_ts_enabled_1_b8d0c27954.get()
                return value_14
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

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_3ed6c02f79 = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_3ed6c02f79(state, local_t2p_l11741_42f5e94d36_0) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_3ed6c02f79"
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_3ed6c02f79, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_3ed6c02f79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_3ed6c02f79 = True
    with state._heap.frame(state, (local_t2p_l11741_42f5e94d36_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_browser_presentation_ts_active_16_114853d245(state)
                value_3 = not (value_2)
                if value_3:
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
                value_4 = local_t2p_l11741_42f5e94d36_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("width")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l11742_38c54be1aa_8 = value_8
                _roots.scopes[-1].append(local_t2p_l11742_38c54be1aa_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l11741_42f5e94d36_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("height")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l11743_94e03da00c_14 = value_14
                _roots.scopes[-1].append(local_t2p_l11743_94e03da00c_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l11741_42f5e94d36_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("title")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l11744_5090c5855d_20 = value_20
                _roots.scopes[-1].append(local_t2p_l11744_5090c5855d_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l11742_38c54be1aa_8
                value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                value_24 = value_23 == 3
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l11743_94e03da00c_14
                    value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                    value_28 = value_27 == 3
                    value_25 = value_28
                value_29 = value_25
                if value_25:
                    value_30 = local_t2p_l11742_38c54be1aa_8
                    if value_30.tag != 3:
                        raise PortableFault(1, None)
                    value_31 = value_30._read(0)
                    value_32 = value_31 > 0.0
                    value_29 = value_32
                value_33 = value_29
                if value_29:
                    value_34 = local_t2p_l11743_94e03da00c_14
                    if value_34.tag != 3:
                        raise PortableFault(1, None)
                    value_35 = value_34._read(0)
                    value_36 = value_35 > 0.0
                    value_33 = value_36
                if value_33:
                    try:
                        value_37 = local_t2p_l11742_38c54be1aa_8
                        if value_37.tag != 3:
                            raise PortableFault(1, None)
                        value_38 = value_37._read(0)
                        state.global_t2p_rt_browser_presentation_ts_windowWid_5298829126.value = value_38
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_39 = local_t2p_l11743_94e03da00c_14
                        if value_39.tag != 3:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        state.global_t2p_rt_browser_presentation_ts_windowHei_5e20ebc55f.value = value_40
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
                value_41 = local_t2p_l11744_5090c5855d_20
                value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                value_43 = value_42 == 4
                if value_43:
                    try:
                        value_44 = local_t2p_l11744_5090c5855d_20
                        if value_44.tag != 4:
                            raise PortableFault(1, None)
                        value_45 = value_44._read(0)
                        state.global_t2p_rt_browser_presentation_ts_title_164_2b7e2ae643.value = value_45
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_text_2137_34c21e4a28 = False
def fn_t2p_rt_browser_presentation_ts_text_2137_34c21e4a28(state, local_t2p_l11745_7d6ed9b898_0, local_t2p_l11746_d65f321db9_1) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_text_2137_34c21e4a28"
    global _linked_fn_t2p_rt_browser_presentation_ts_text_2137_34c21e4a28, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_presentation_ts_text_2137_34c21e4a28:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_presentation_ts_text_2137_34c21e4a28 = True
    with state._heap.frame(state, (local_t2p_l11745_7d6ed9b898_0, local_t2p_l11746_d65f321db9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11745_7d6ed9b898_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l11746_d65f321db9_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("type")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_4, value_6, value_7)
                local_t2p_l11747_8467e3a249_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l11747_8467e3a249_8
                value_11 = value_10 == "Raw"
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l11747_8467e3a249_8
                    value_14 = value_13 == "Number"
                    value_12 = value_14
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l11745_7d6ed9b898_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l11746_d65f321db9_1.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("value")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_16, value_18, value_19)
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
                value_21 = local_t2p_l11747_8467e3a249_8
                value_22 = value_21 == "Identifier"
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l11745_7d6ed9b898_0.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l11746_d65f321db9_1.get()
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("name")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_24, value_26, value_27)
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
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l11747_8467e3a249_8
                value_30 = value_29 == "Dimension"
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l11745_7d6ed9b898_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l11746_d65f321db9_1.get()
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("value")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_32, value_34, value_35)
                        value_37 = local_t2p_l11745_7d6ed9b898_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l11746_d65f321db9_1.get()
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("unit")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_38, value_40, value_41)
                        value_43 = value_36 + value_42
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
                value_44 = local_t2p_l11747_8467e3a249_8
                value_45 = value_44 == "Percentage"
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l11745_7d6ed9b898_0.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l11746_d65f321db9_1.get()
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("value")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_47, value_49, value_50)
                        value_52 = value_51 + "%"
                        return value_52
                    except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l11747_8467e3a249_8
                value_54 = value_53 == "Hash"
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l11745_7d6ed9b898_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l11746_d65f321db9_1.get()
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("value")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_56, value_58, value_59)
                        value_61 = "#" + value_60
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l11747_8467e3a249_8
                value_63 = value_62 == "Operator"
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l11745_7d6ed9b898_0.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l11746_d65f321db9_1.get()
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("value")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_65, value_67, value_68)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l11747_8467e3a249_8
                value_71 = value_70 == "String"
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l11745_7d6ed9b898_0.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l11746_d65f321db9_1.get()
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("value")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_73, value_75, value_76)
                        value_78 = "\"" + value_77
                        value_79 = value_78 + "\""
                        return value_79
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l11747_8467e3a249_8
                value_81 = value_80 == "Url"
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l11745_7d6ed9b898_0.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l11746_d65f321db9_1.get()
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("value")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_83, value_85, value_86)
                        value_88 = "url(\"" + value_87
                        value_89 = value_88 + "\")"
                        return value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l11747_8467e3a249_8
                value_91 = value_90 == "Value"
                value_92 = value_91
                if not value_91:
                    value_93 = local_t2p_l11747_8467e3a249_8
                    value_94 = value_93 == "Function"
                    value_92 = value_94
                value_95 = value_92
                if not value_92:
                    value_96 = local_t2p_l11747_8467e3a249_8
                    value_97 = value_96 == "Parentheses"
                    value_95 = value_97
                if value_95:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l11745_7d6ed9b898_0.get()
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l11745_7d6ed9b898_0.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l11746_d65f321db9_1.get()
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell("children")
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_101, value_103, value_104)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_99, value_106)
                            _stmt_stack[-1].append(value_107)
                            local_t2p_l11748_ae13cda7d0_107 = _roots.bind(_Cell(value_107))
                        except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l11749_e23c0d85bd_108 = ""
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l11750_a31fbb56f6_109 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_111 = local_t2p_l11750_a31fbb56f6_109
                                        value_112 = local_t2p_l11748_ae13cda7d0_107.get()
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        value_114 = len(value_113.cells)
                                        value_115 = int(value_114) & ((1 << 64) - 1)
                                        value_116 = float(value_115)
                                        value_117 = value_111 < value_116
                                        value_118 = value_117
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_118:
                                        break
                                    try:
                                        def value_119():
                                            nonlocal local_t2p_l11747_8467e3a249_8, local_t2p_l11749_e23c0d85bd_108, local_t2p_l11750_a31fbb56f6_109
                                            with _roots.heap.statement_context:
                                                value_120 = local_t2p_l11750_a31fbb56f6_109
                                                value_121 = value_120 != 0.0
                                                if value_121:
                                                    try:
                                                        value_122 = local_t2p_l11749_e23c0d85bd_108
                                                        value_123 = value_122 + " "
                                                        local_t2p_l11749_e23c0d85bd_108 = value_123
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_124 = local_t2p_l11749_e23c0d85bd_108
                                                value_125 = local_t2p_l11745_7d6ed9b898_0.get()
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = _Cell(value_125)
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = local_t2p_l11748_ae13cda7d0_107.get()
                                                _stmt_stack[-1].append(value_127)
                                                if value_127 is None:
                                                    raise PortableFault(1, None)
                                                value_128 = value_127.get()
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = local_t2p_l11750_a31fbb56f6_109
                                                value_130 = value_129
                                                if math.isnan(value_130):
                                                    value_130 = 0
                                                elif math.isinf(value_130):
                                                    value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                                else:
                                                    value_130 = int(value_130)
                                                value_131 = int(value_130) & ((1 << 64) - 1)
                                                if value_131 < 0 or value_131 >= len(value_128.cells):
                                                    raise PortableFault(1, None)
                                                value_132 = value_128.cells[value_131].get()
                                                value_133 = _Cell(value_132)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = fn_t2p_rt_browser_presentation_ts_text_2137_34c21e4a28(state, value_126, value_133)
                                                value_135 = value_124 + value_134
                                                local_t2p_l11749_e23c0d85bd_108 = value_135
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_119()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_136():
                                            nonlocal local_t2p_l11747_8467e3a249_8, local_t2p_l11749_e23c0d85bd_108, local_t2p_l11750_a31fbb56f6_109
                                            try:
                                                value_137 = local_t2p_l11750_a31fbb56f6_109
                                                value_138 = value_137 + 1.0
                                                local_t2p_l11750_a31fbb56f6_109 = value_138
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_136()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_139 = local_t2p_l11747_8467e3a249_8
                            value_140 = value_139 == "Value"
                            if value_140:
                                value_142 = local_t2p_l11749_e23c0d85bd_108
                                value_141 = value_142
                            else:
                                value_143 = local_t2p_l11747_8467e3a249_8
                                value_144 = value_143 == "Function"
                                if value_144:
                                    value_146 = local_t2p_l11745_7d6ed9b898_0.get()
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = local_t2p_l11746_d65f321db9_1.get()
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell("name")
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_147, value_149, value_150)
                                    value_152 = value_151 + "("
                                    value_153 = local_t2p_l11749_e23c0d85bd_108
                                    value_154 = value_152 + value_153
                                    value_155 = value_154 + ")"
                                    value_145 = value_155
                                else:
                                    value_156 = local_t2p_l11749_e23c0d85bd_108
                                    value_157 = "(" + value_156
                                    value_158 = value_157 + ")"
                                    value_145 = value_158
                                value_141 = value_145
                            return value_141
                        except (_Return, _Thrown) as _stmt_error:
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
                value_159 = local_t2p_l11747_8467e3a249_8
                value_160 = "t2p: presentation CSS token requires admission: " + value_159
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_161)
                _stmt_stack[-1].append(value_162)
            except (_Return, _Thrown) as _stmt_error:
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
                return ""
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

def fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, local_t2p_l11751_4fce9a757e_0) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73"
    with state._heap.frame(state, (local_t2p_l11751_4fce9a757e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l11751_4fce9a757e_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l11752_a02598972d_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l11752_a02598972d_5)
                    value_8 = value_7
                local_t2p_l11753_b76b637645_8 = value_8
                _roots.scopes[-1].append(local_t2p_l11753_b76b637645_8)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l11754_db52e48ad1_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l11755_0a7eb3679c_10 = "\""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11756_5ab27e6150_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l11756_5ab27e6150_11
                            value_14 = local_t2p_l11753_b76b637645_8
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            try:
                                value_21 = local_t2p_l11753_b76b637645_8
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                value_23 = local_t2p_l11756_5ab27e6150_11
                                value_24 = value_23
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_22.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_22.cells[value_25].get()
                                local_t2p_l11757_b2d9734ad6_26 = value_26
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l11757_b2d9734ad6_26
                                value_29 = value_28 >= 32.0
                                value_30 = value_29
                                if value_29:
                                    value_31 = local_t2p_l11757_b2d9734ad6_26
                                    value_32 = value_31 != 34.0
                                    value_30 = value_32
                                value_33 = value_30
                                if value_30:
                                    value_34 = local_t2p_l11757_b2d9734ad6_26
                                    value_35 = value_34 != 92.0
                                    value_33 = value_35
                                if value_33:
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
                                value_36 = local_t2p_l11755_0a7eb3679c_10
                                value_37 = local_t2p_l11753_b76b637645_8
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l11754_db52e48ad1_9
                                value_40 = value_39
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                value_42 = local_t2p_l11756_5ab27e6150_11
                                value_43 = value_42
                                if math.isnan(value_43):
                                    value_43 = 0
                                elif math.isinf(value_43):
                                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                else:
                                    value_43 = int(value_43)
                                value_44 = int(value_43) & ((1 << 64) - 1)
                                if value_41 < 0 or value_44 < value_41 or value_44 > len(value_38.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_45 = _roots.keep(bytearray())
                                for value_46 in range(value_41, value_44):
                                    value_47 = _roots.keep(value_38.cells[value_46].get())
                                    if not (0 <= value_47 <= 65535) or int(value_47) != value_47:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_48 = int(value_47)
                                    value_45.append(value_48 & 255)
                                    value_45.append(value_48 >> 8)
                                try:
                                    value_49 = value_45.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_50 = value_36 + value_49
                                local_t2p_l11755_0a7eb3679c_10 = value_50
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_51 = local_t2p_l11757_b2d9734ad6_26
                                value_52 = value_51 == 34.0
                                if value_52:
                                    try:
                                        value_53 = local_t2p_l11755_0a7eb3679c_10
                                        value_54 = value_53 + "\\\""
                                        local_t2p_l11755_0a7eb3679c_10 = value_54
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l11757_b2d9734ad6_26
                                        value_56 = value_55 == 92.0
                                        if value_56:
                                            def value_57():
                                                nonlocal local_t2p_l11754_db52e48ad1_9, local_t2p_l11755_0a7eb3679c_10, local_t2p_l11756_5ab27e6150_11, local_t2p_l11757_b2d9734ad6_26
                                                try:
                                                    value_58 = local_t2p_l11755_0a7eb3679c_10
                                                    value_59 = value_58 + "\\\\"
                                                    local_t2p_l11755_0a7eb3679c_10 = value_59
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_57()
                                        else:
                                            def value_60():
                                                nonlocal local_t2p_l11754_db52e48ad1_9, local_t2p_l11755_0a7eb3679c_10, local_t2p_l11756_5ab27e6150_11, local_t2p_l11757_b2d9734ad6_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_61 = "0123456789abcdef".encode('utf-16-le')
                                                                def value_62(raw):
                                                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                value_63 = value_62(value_61)
                                                                local_t2p_l11758_b275832fca_63 = _roots.bind(_Cell(value_63))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_65 = _roots.keep(local_t2p_l11758_b275832fca_63)
                                                            value_66 = value_65
                                                        local_t2p_l11759_2667832a34_66 = value_66
                                                        _roots.scopes[-1].append(local_t2p_l11759_2667832a34_66)
                                                    try:
                                                        value_68 = local_t2p_l11757_b2d9734ad6_26
                                                        value_69 = local_t2p_l11757_b2d9734ad6_26
                                                        if 16.0 == 0.0:
                                                            value_70 = float('nan')
                                                        else:
                                                            try:
                                                                value_70 = math.fmod(value_69, 16.0)
                                                            except ValueError:
                                                                value_70 = float('nan')
                                                        value_71 = value_68 - value_70
                                                        if 16.0 == 0.0:
                                                            value_72 = float('nan') if value_71 == 0.0 or math.isnan(value_71) else math.copysign(float('inf'), value_71 * math.copysign(1.0, 16.0))
                                                        else:
                                                            value_72 = value_71 / 16.0
                                                        local_t2p_l11760_73683e5559_72 = value_72
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_74 = local_t2p_l11757_b2d9734ad6_26
                                                        if 16.0 == 0.0:
                                                            value_75 = float('nan')
                                                        else:
                                                            try:
                                                                value_75 = math.fmod(value_74, 16.0)
                                                            except ValueError:
                                                                value_75 = float('nan')
                                                        local_t2p_l11761_78411b57c9_75 = value_75
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_77 = local_t2p_l11755_0a7eb3679c_10
                                                        value_78 = local_t2p_l11759_2667832a34_66
                                                        if value_78 is None:
                                                            raise PortableFault(1, None)
                                                        value_79 = value_78.get()
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l11760_73683e5559_72
                                                        value_81 = value_80
                                                        if math.isnan(value_81):
                                                            value_81 = 0
                                                        elif math.isinf(value_81):
                                                            value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                                        else:
                                                            value_81 = int(value_81)
                                                        value_82 = int(value_81) & ((1 << 64) - 1)
                                                        value_83 = local_t2p_l11760_73683e5559_72
                                                        value_84 = value_83 + 1.0
                                                        value_85 = value_84
                                                        if math.isnan(value_85):
                                                            value_85 = 0
                                                        elif math.isinf(value_85):
                                                            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                                        else:
                                                            value_85 = int(value_85)
                                                        value_86 = int(value_85) & ((1 << 64) - 1)
                                                        if value_82 < 0 or value_86 < value_82 or value_86 > len(value_79.cells):
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_87 = _roots.keep(bytearray())
                                                        for value_88 in range(value_82, value_86):
                                                            value_89 = _roots.keep(value_79.cells[value_88].get())
                                                            if not (0 <= value_89 <= 65535) or int(value_89) != value_89:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_90 = int(value_89)
                                                            value_87.append(value_90 & 255)
                                                            value_87.append(value_90 >> 8)
                                                        try:
                                                            value_91 = value_87.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_92 = "\\u00" + value_91
                                                        value_93 = local_t2p_l11759_2667832a34_66
                                                        if value_93 is None:
                                                            raise PortableFault(1, None)
                                                        value_94 = value_93.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = local_t2p_l11761_78411b57c9_75
                                                        value_96 = value_95
                                                        if math.isnan(value_96):
                                                            value_96 = 0
                                                        elif math.isinf(value_96):
                                                            value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                                        else:
                                                            value_96 = int(value_96)
                                                        value_97 = int(value_96) & ((1 << 64) - 1)
                                                        value_98 = local_t2p_l11761_78411b57c9_75
                                                        value_99 = value_98 + 1.0
                                                        value_100 = value_99
                                                        if math.isnan(value_100):
                                                            value_100 = 0
                                                        elif math.isinf(value_100):
                                                            value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                                        else:
                                                            value_100 = int(value_100)
                                                        value_101 = int(value_100) & ((1 << 64) - 1)
                                                        if value_97 < 0 or value_101 < value_97 or value_101 > len(value_94.cells):
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_102 = _roots.keep(bytearray())
                                                        for value_103 in range(value_97, value_101):
                                                            value_104 = _roots.keep(value_94.cells[value_103].get())
                                                            if not (0 <= value_104 <= 65535) or int(value_104) != value_104:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_105 = int(value_104)
                                                            value_102.append(value_105 & 255)
                                                            value_102.append(value_105 >> 8)
                                                        try:
                                                            value_106 = value_102.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_107 = value_92 + value_106
                                                        value_108 = value_77 + value_107
                                                        local_t2p_l11755_0a7eb3679c_10 = value_108
                                            value_60()
                            try:
                                value_109 = local_t2p_l11756_5ab27e6150_11
                                value_110 = value_109 + 1.0
                                local_t2p_l11754_db52e48ad1_9 = value_110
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
                                value_111 = local_t2p_l11756_5ab27e6150_11
                                value_112 = value_111 + 1.0
                                local_t2p_l11756_5ab27e6150_11 = value_112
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
                value_113 = local_t2p_l11754_db52e48ad1_9
                value_114 = value_113 == 0.0
                if value_114:
                    try:
                        value_115 = local_t2p_l11751_4fce9a757e_0.get()
                        value_116 = "\"" + value_115
                        value_117 = value_116 + "\""
                        return value_117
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
                value_118 = local_t2p_l11755_0a7eb3679c_10
                value_119 = local_t2p_l11753_b76b637645_8
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l11754_db52e48ad1_9
                value_122 = value_121
                if math.isnan(value_122):
                    value_122 = 0
                elif math.isinf(value_122):
                    value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                else:
                    value_122 = int(value_122)
                value_123 = int(value_122) & ((1 << 64) - 1)
                value_124 = local_t2p_l11753_b76b637645_8
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124.get()
                _stmt_stack[-1].append(value_125)
                value_126 = len(value_125.cells)
                value_127 = int(value_126) & ((1 << 64) - 1)
                value_128 = float(value_127)
                value_129 = value_128
                if math.isnan(value_129):
                    value_129 = 0
                elif math.isinf(value_129):
                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                else:
                    value_129 = int(value_129)
                value_130 = int(value_129) & ((1 << 64) - 1)
                if value_123 < 0 or value_130 < value_123 or value_130 > len(value_120.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_131 = _roots.keep(bytearray())
                for value_132 in range(value_123, value_130):
                    value_133 = _roots.keep(value_120.cells[value_132].get())
                    if not (0 <= value_133 <= 65535) or int(value_133) != value_133:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_134 = int(value_133)
                    value_131.append(value_134 & 255)
                    value_131.append(value_134 >> 8)
                try:
                    value_135 = value_131.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_136 = value_118 + value_135
                value_137 = value_136 + "\""
                return value_137
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_presentation_ts_imageRefe_3549d448f7 = False
def fn_t2p_rt_browser_presentation_ts_imageRefe_3549d448f7(state, local_t2p_l11762_be953b1f9d_0) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_imageRefe_3549d448f7"
    global _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_3549d448f7, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_3549d448f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_3549d448f7 = True
    with state._heap.frame(state, (local_t2p_l11762_be953b1f9d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l11763_0171720246_1 = "["
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l11764_4939b354bb_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_4 = local_t2p_l11764_4939b354bb_2
                            value_5 = local_t2p_l11762_be953b1f9d_0.get()
                            _stmt_stack[-1].append(value_5)
                            value_6 = _storage._copy_722c8d56560652(value_5, False)
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_7)
                            value_9 = value_4 < value_8
                            value_10 = value_9
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_11 = local_t2p_l11762_be953b1f9d_0.get()
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = local_t2p_l11764_4939b354bb_2
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_13, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    local_t2p_l11765_3667eab9e3_16 = value_16
                                    _roots.scopes[-1].append(local_t2p_l11765_3667eab9e3_16)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l11765_3667eab9e3_16
                                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell("sha256")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, value_21)
                                    _stmt_stack[-1].append(value_22)
                                    local_t2p_l11766_12cf1a1773_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l11766_12cf1a1773_22)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l11765_3667eab9e3_16
                                    value_25 = _storage._copy_722c8d56560652(value_24, False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell("pixels_sha256")
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, value_27)
                                    _stmt_stack[-1].append(value_28)
                                    local_t2p_l11767_ab31f6b101_28 = value_28
                                    _roots.scopes[-1].append(local_t2p_l11767_ab31f6b101_28)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l11766_12cf1a1773_22
                                    value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                                    value_32 = value_31 != 4
                                    value_33 = value_32
                                    if not value_32:
                                        value_34 = local_t2p_l11767_ab31f6b101_28
                                        value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                                        value_36 = value_35 != 4
                                        value_33 = value_36
                                    if value_33:
                                        def value_37():
                                            nonlocal local_t2p_l11763_0171720246_1, local_t2p_l11764_4939b354bb_2
                                            with _roots.heap.statement_context:
                                                value_38 = _Cell("t2p: native image catalog requires verified image digests")
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_38)
                                                _stmt_stack[-1].append(value_39)
                                            with _roots.heap.statement_context:
                                                return ("",)
                                        _forwarded = value_37()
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
                                    value_40 = local_t2p_l11764_4939b354bb_2
                                    value_41 = value_40 != 0.0
                                    if value_41:
                                        def value_42():
                                            nonlocal local_t2p_l11763_0171720246_1, local_t2p_l11764_4939b354bb_2
                                            try:
                                                value_43 = local_t2p_l11763_0171720246_1
                                                value_44 = value_43 + ","
                                                local_t2p_l11763_0171720246_1 = value_44
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_42()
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
                                    value_45 = local_t2p_l11763_0171720246_1
                                    value_46 = local_t2p_l11766_12cf1a1773_22
                                    if value_46.tag != 4:
                                        raise PortableFault(1, None)
                                    value_47 = value_46._read(0)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_48)
                                    value_50 = "[" + value_49
                                    value_51 = value_50 + ","
                                    value_52 = local_t2p_l11767_ab31f6b101_28
                                    if value_52.tag != 4:
                                        raise PortableFault(1, None)
                                    value_53 = value_52._read(0)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_54)
                                    value_56 = value_51 + value_55
                                    value_57 = value_56 + "]"
                                    value_58 = value_45 + value_57
                                    local_t2p_l11763_0171720246_1 = value_58
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_59 = local_t2p_l11764_4939b354bb_2
                                value_60 = value_59 + 1.0
                                local_t2p_l11764_4939b354bb_2 = value_60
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
                value_61 = local_t2p_l11763_0171720246_1
                value_62 = value_61 + "]"
                return value_62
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

def fn_t2p_rt_browser_presentation_ts_sameShape_6f56f2b29d(state, local_t2p_l11768_2653aaa8cd_0, local_t2p_l11769_62489120df_1) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_sameShape_6f56f2b29d"
    with state._heap.frame(state, (local_t2p_l11768_2653aaa8cd_0, local_t2p_l11769_62489120df_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11768_2653aaa8cd_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                value_6 = local_t2p_l11769_62489120df_1.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = value_5 != value_8
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l11768_2653aaa8cd_0.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                    value_14 = local_t2p_l11769_62489120df_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                    value_17 = value_13 != value_16
                    value_10 = value_17
                value_18 = value_10
                if not value_10:
                    value_19 = local_t2p_l11768_2653aaa8cd_0.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = len(value_22.cells)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    value_25 = float(value_24)
                    value_26 = local_t2p_l11769_62489120df_1.get()
                    _stmt_stack[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = len(value_29.cells)
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    value_32 = float(value_31)
                    value_33 = value_25 != value_32
                    value_18 = value_33
                if value_18:
                    try:
                        return False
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
                    local_t2p_l11770_ac81a7ecb6_33 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_35 = local_t2p_l11770_ac81a7ecb6_33
                            value_36 = local_t2p_l11768_2653aaa8cd_0.get()
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = len(value_39.cells)
                            value_41 = int(value_40) & ((1 << 64) - 1)
                            value_42 = float(value_41)
                            value_43 = value_35 < value_42
                            value_44 = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_44:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l11768_2653aaa8cd_0.get()
                                _stmt_stack[-1].append(value_45)
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l11770_ac81a7ecb6_33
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
                                value_53 = local_t2p_l11769_62489120df_1.get()
                                _stmt_stack[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = (value_54._fields[6].get() if value_54._addressed & (1 << 6) else value_54._fields[6])
                                _stmt_stack[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l11770_ac81a7ecb6_33
                                value_58 = value_57
                                if math.isnan(value_58):
                                    value_58 = 0
                                elif math.isinf(value_58):
                                    value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                else:
                                    value_58 = int(value_58)
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                if value_59 < 0 or value_59 >= len(value_56.cells):
                                    raise PortableFault(1, None)
                                value_60 = value_56.cells[value_59].get()
                                value_61 = value_52 != value_60
                                if value_61:
                                    try:
                                        return False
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_62 = local_t2p_l11770_ac81a7ecb6_33
                                value_63 = value_62 + 1.0
                                local_t2p_l11770_ac81a7ecb6_33 = value_63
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
                return True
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

def fn_t2p_rt_browser_presentation_ts_sameRules_036ed0b08a(state, local_t2p_l11771_b7a69b58c1_0, local_t2p_l11772_6296b0c41d_1) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_sameRules_036ed0b08a"
    with state._heap.frame(state, (local_t2p_l11771_b7a69b58c1_0, local_t2p_l11772_6296b0c41d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11771_b7a69b58c1_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = local_t2p_l11772_6296b0c41d_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_7 != value_12
                if value_13:
                    try:
                        return False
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
                    local_t2p_l11773_2f753c13c7_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_15 = local_t2p_l11773_2f753c13c7_13
                            value_16 = local_t2p_l11771_b7a69b58c1_0.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l11771_b7a69b58c1_0.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = local_t2p_l11773_2f753c13c7_13
                                    value_26 = value_25
                                    if math.isnan(value_26):
                                        value_26 = 0
                                    elif math.isinf(value_26):
                                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                    else:
                                        value_26 = int(value_26)
                                    value_27 = int(value_26) & ((1 << 64) - 1)
                                    if value_27 < 0 or value_27 >= len(value_24.cells):
                                        raise PortableFault(1, None)
                                    value_28 = value_24.cells[value_27].get()
                                    local_t2p_l11774_851101518c_28 = _roots.bind(_Cell(value_28))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_30 = local_t2p_l11772_6296b0c41d_1.get()
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    value_32 = local_t2p_l11773_2f753c13c7_13
                                    value_33 = value_32
                                    if math.isnan(value_33):
                                        value_33 = 0
                                    elif math.isinf(value_33):
                                        value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                    else:
                                        value_33 = int(value_33)
                                    value_34 = int(value_33) & ((1 << 64) - 1)
                                    if value_34 < 0 or value_34 >= len(value_31.cells):
                                        raise PortableFault(1, None)
                                    value_35 = value_31.cells[value_34].get()
                                    local_t2p_l11775_39465fdbef_35 = _roots.bind(_Cell(value_35))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l11774_851101518c_28.get()
                                    _stmt_stack[-1].append(value_37)
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                    value_40 = local_t2p_l11775_39465fdbef_35.get()
                                    _stmt_stack[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                    value_43 = value_39 != value_42
                                    value_44 = value_43
                                    if not value_43:
                                        value_45 = local_t2p_l11774_851101518c_28.get()
                                        _stmt_stack[-1].append(value_45)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                                        value_48 = local_t2p_l11775_39465fdbef_35.get()
                                        _stmt_stack[-1].append(value_48)
                                        if value_48 is None:
                                            raise PortableFault(1, None)
                                        value_49 = value_48.get()
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                        value_51 = value_47 != value_50
                                        value_44 = value_51
                                    value_52 = value_44
                                    if not value_44:
                                        value_53 = local_t2p_l11774_851101518c_28.get()
                                        _stmt_stack[-1].append(value_53)
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = len(value_56.cells)
                                        value_58 = int(value_57) & ((1 << 64) - 1)
                                        value_59 = float(value_58)
                                        value_60 = local_t2p_l11775_39465fdbef_35.get()
                                        _stmt_stack[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                                        _stmt_stack[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = len(value_63.cells)
                                        value_65 = int(value_64) & ((1 << 64) - 1)
                                        value_66 = float(value_65)
                                        value_67 = value_59 != value_66
                                        value_52 = value_67
                                    if value_52:
                                        def value_68():
                                            nonlocal local_t2p_l11773_2f753c13c7_13
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(False)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l11776_c02fdaac9d_68 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_70 = local_t2p_l11776_c02fdaac9d_68
                                                value_71 = local_t2p_l11774_851101518c_28.get()
                                                if value_71 is None:
                                                    raise PortableFault(1, None)
                                                value_72 = value_71.get()
                                                value_73 = (value_72._fields[2].get() if value_72._addressed & (1 << 2) else value_72._fields[2])
                                                if value_73 is None:
                                                    raise PortableFault(1, None)
                                                value_74 = value_73.get()
                                                value_75 = len(value_74.cells)
                                                value_76 = int(value_75) & ((1 << 64) - 1)
                                                value_77 = float(value_76)
                                                value_78 = value_70 < value_77
                                                value_79 = value_78
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_79:
                                                break
                                            try:
                                                def value_80():
                                                    nonlocal local_t2p_l11773_2f753c13c7_13, local_t2p_l11776_c02fdaac9d_68
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_81 = local_t2p_l11774_851101518c_28.get()
                                                            if value_81 is None:
                                                                raise PortableFault(1, None)
                                                            value_82 = value_81.get()
                                                            value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                                                            if value_83 is None:
                                                                raise PortableFault(1, None)
                                                            value_84 = value_83.get()
                                                            value_85 = local_t2p_l11776_c02fdaac9d_68
                                                            value_86 = value_85
                                                            if math.isnan(value_86):
                                                                value_86 = 0
                                                            elif math.isinf(value_86):
                                                                value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                                            else:
                                                                value_86 = int(value_86)
                                                            value_87 = int(value_86) & ((1 << 64) - 1)
                                                            if value_87 < 0 or value_87 >= len(value_84.cells):
                                                                raise PortableFault(1, None)
                                                            value_88 = value_84.cells[value_87].get()
                                                            local_t2p_l11777_f01623f02c_88 = value_88
                                                            _roots.scopes[-1].append(local_t2p_l11777_f01623f02c_88)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_90 = local_t2p_l11775_39465fdbef_35.get()
                                                            if value_90 is None:
                                                                raise PortableFault(1, None)
                                                            value_91 = value_90.get()
                                                            value_92 = (value_91._fields[2].get() if value_91._addressed & (1 << 2) else value_91._fields[2])
                                                            if value_92 is None:
                                                                raise PortableFault(1, None)
                                                            value_93 = value_92.get()
                                                            value_94 = local_t2p_l11776_c02fdaac9d_68
                                                            value_95 = value_94
                                                            if math.isnan(value_95):
                                                                value_95 = 0
                                                            elif math.isinf(value_95):
                                                                value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                                            else:
                                                                value_95 = int(value_95)
                                                            value_96 = int(value_95) & ((1 << 64) - 1)
                                                            if value_96 < 0 or value_96 >= len(value_93.cells):
                                                                raise PortableFault(1, None)
                                                            value_97 = value_93.cells[value_96].get()
                                                            local_t2p_l11778_96f2d9a28e_97 = value_97
                                                            _roots.scopes[-1].append(local_t2p_l11778_96f2d9a28e_97)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_99 = local_t2p_l11777_f01623f02c_88
                                                            if value_99 is None:
                                                                raise PortableFault(1, None)
                                                            value_100 = value_99.get()
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                                                            value_102 = local_t2p_l11778_96f2d9a28e_97
                                                            if value_102 is None:
                                                                raise PortableFault(1, None)
                                                            value_103 = value_102.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
                                                            value_105 = value_101 != value_104
                                                            value_106 = value_105
                                                            if not value_105:
                                                                value_107 = local_t2p_l11777_f01623f02c_88
                                                                if value_107 is None:
                                                                    raise PortableFault(1, None)
                                                                value_108 = value_107.get()
                                                                _stmt_stack[-1].append(value_108)
                                                                value_109 = (value_108._fields[1].get() if value_108._addressed & (1 << 1) else value_108._fields[1])
                                                                value_110 = local_t2p_l11778_96f2d9a28e_97
                                                                if value_110 is None:
                                                                    raise PortableFault(1, None)
                                                                value_111 = value_110.get()
                                                                _stmt_stack[-1].append(value_111)
                                                                value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
                                                                value_113 = value_109 != value_112
                                                                value_106 = value_113
                                                            value_114 = value_106
                                                            if not value_106:
                                                                value_115 = local_t2p_l11777_f01623f02c_88
                                                                if value_115 is None:
                                                                    raise PortableFault(1, None)
                                                                value_116 = value_115.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = (value_116._fields[2].get() if value_116._addressed & (1 << 2) else value_116._fields[2])
                                                                value_118 = local_t2p_l11778_96f2d9a28e_97
                                                                if value_118 is None:
                                                                    raise PortableFault(1, None)
                                                                value_119 = value_118.get()
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = (value_119._fields[2].get() if value_119._addressed & (1 << 2) else value_119._fields[2])
                                                                value_121 = value_117 != value_120
                                                                value_114 = value_121
                                                            if value_114:
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(False)
                                                            else:
                                                                pass
                                                value_80()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_122():
                                                    nonlocal local_t2p_l11773_2f753c13c7_13, local_t2p_l11776_c02fdaac9d_68
                                                    try:
                                                        value_123 = local_t2p_l11776_c02fdaac9d_68
                                                        value_124 = value_123 + 1.0
                                                        local_t2p_l11776_c02fdaac9d_68 = value_124
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_122()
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
                                value_125 = local_t2p_l11773_2f753c13c7_13
                                value_126 = value_125 + 1.0
                                local_t2p_l11773_2f753c13c7_13 = value_126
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
                return True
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

_linked_fn_t2p_rt_browser_presentation_ts_renderNod_e7456bc1eb = False
def fn_t2p_rt_browser_presentation_ts_renderNod_e7456bc1eb(state, local_t2p_l11779_4b5f01160e_0, local_t2p_l11780_ac9d2ca167_1, local_t2p_l11781_5b8894d9c3_2, local_t2p_l11782_397410beda_3, local_t2p_l11783_322d4d56c2_4, local_t2p_l11784_6ae9d8ab0d_5, local_t2p_l11785_7e6f81bfa4_6) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_renderNod_e7456bc1eb"
    global _linked_fn_t2p_rt_browser_presentation_ts_renderNod_e7456bc1eb, unit_0e067794d24b, unit_3aedb8bf3be5, unit_79b938eedb28
    if not _linked_fn_t2p_rt_browser_presentation_ts_renderNod_e7456bc1eb:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        _linked_fn_t2p_rt_browser_presentation_ts_renderNod_e7456bc1eb = True
    with state._heap.frame(state, (local_t2p_l11779_4b5f01160e_0, local_t2p_l11780_ac9d2ca167_1, local_t2p_l11781_5b8894d9c3_2, local_t2p_l11782_397410beda_3, local_t2p_l11783_322d4d56c2_4, local_t2p_l11784_6ae9d8ab0d_5, local_t2p_l11785_7e6f81bfa4_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_8 = local_t2p_l11779_4b5f01160e_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                local_t2p_l11786_640d954d9c_12 = _roots.bind(_Cell(value_12))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_14 = local_t2p_l11786_640d954d9c_12.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = local_t2p_l11780_ac9d2ca167_1.get()
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20].get()
                local_t2p_l11787_c7c7157d43_21 = _roots.bind(_Cell(value_21))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l11788_25b8a3800d_22 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l11788_25b8a3800d_22
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l11780_ac9d2ca167_1.get()
                        local_t2p_l11789_ea81691d0d_25 = value_25
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l11789_ea81691d0d_25
                    value_28 = value_27 == 0.0
                    if value_28:
                        value_29 = "0"
                    else:
                        value_30 = local_t2p_l11789_ea81691d0d_25
                        value_31 = _roots.keep(_t2p_float_text(value_30, 64, "Decimal"))
                        value_29 = value_31
                    value_32 = _roots.keep(value_29)
                value_33 = "{\"index\":" + value_32
                value_34 = value_33 + ",\"parent\":"
                with _roots.heap.scope_context:
                    try:
                        value_35 = local_t2p_l11787_c7c7157d43_21.get()
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                        local_t2p_l11790_4a62e3a67c_37 = value_37
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l11790_4a62e3a67c_37
                    value_40 = value_39 == 0.0
                    if value_40:
                        value_41 = "0"
                    else:
                        value_42 = local_t2p_l11790_4a62e3a67c_37
                        value_43 = _roots.keep(_t2p_float_text(value_42, 64, "Decimal"))
                        value_41 = value_43
                    value_44 = _roots.keep(value_41)
                value_45 = value_34 + value_44
                value_46 = value_45 + ",\"tag\":"
                value_47 = local_t2p_l11787_c7c7157d43_21.get()
                _stmt_stack[-1].append(value_47)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_50)
                value_52 = value_46 + value_51
                value_53 = value_52 + ",\"name\":"
                value_54 = local_t2p_l11787_c7c7157d43_21.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_57)
                value_59 = value_53 + value_58
                value_60 = value_59 + ",\"text\":"
                value_61 = local_t2p_l11787_c7c7157d43_21.get()
                _stmt_stack[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_64)
                value_66 = value_60 + value_65
                value_67 = value_66 + ",\"attributes\":{"
                value_68 = value_24 + value_67
                local_t2p_l11788_25b8a3800d_22 = value_68
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l11791_b16f6cc93b_68 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l11792_67cfcf73b2_69 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_71 = local_t2p_l11792_67cfcf73b2_69
                            value_72 = local_t2p_l11787_c7c7157d43_21.get()
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            value_74 = (value_73._fields[8].get() if value_73._addressed & (1 << 8) else value_73._fields[8])
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_76 = len(value_75.cells)
                            value_77 = int(value_76) & ((1 << 64) - 1)
                            value_78 = float(value_77)
                            value_79 = value_71 < value_78
                            value_80 = value_79
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_80:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_81 = local_t2p_l11787_c7c7157d43_21.get()
                                _stmt_stack[-1].append(value_81)
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                                value_84 = value_83 == "input"
                                value_85 = value_84
                                if value_84:
                                    value_86 = local_t2p_l11787_c7c7157d43_21.get()
                                    _stmt_stack[-1].append(value_86)
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = (value_87._fields[8].get() if value_87._addressed & (1 << 8) else value_87._fields[8])
                                    _stmt_stack[-1].append(value_88)
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l11792_67cfcf73b2_69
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
                                    _stmt_stack[-1].append(value_93)
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93.get()
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                                    value_96 = value_95 == "type"
                                    value_85 = value_96
                                value_97 = value_85
                                if value_85:
                                    value_98 = local_t2p_l11787_c7c7157d43_21.get()
                                    _stmt_stack[-1].append(value_98)
                                    if value_98 is None:
                                        raise PortableFault(1, None)
                                    value_99 = value_98.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = (value_99._fields[8].get() if value_99._addressed & (1 << 8) else value_99._fields[8])
                                    _stmt_stack[-1].append(value_100)
                                    if value_100 is None:
                                        raise PortableFault(1, None)
                                    value_101 = value_100.get()
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = local_t2p_l11792_67cfcf73b2_69
                                    value_103 = value_102
                                    if math.isnan(value_103):
                                        value_103 = 0
                                    elif math.isinf(value_103):
                                        value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                                    else:
                                        value_103 = int(value_103)
                                    value_104 = int(value_103) & ((1 << 64) - 1)
                                    if value_104 < 0 or value_104 >= len(value_101.cells):
                                        raise PortableFault(1, None)
                                    value_105 = value_101.cells[value_104].get()
                                    _stmt_stack[-1].append(value_105)
                                    if value_105 is None:
                                        raise PortableFault(1, None)
                                    value_106 = value_105.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                                    value_108 = value_107 == "password"
                                    value_97 = value_108
                                if value_97:
                                    try:
                                        local_t2p_l11791_b16f6cc93b_68 = True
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_109 = local_t2p_l11792_67cfcf73b2_69
                                value_110 = value_109 + 1.0
                                local_t2p_l11792_67cfcf73b2_69 = value_110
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
                try:
                    local_t2p_l11793_bccc67d03f_110 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_112 = local_t2p_l11793_bccc67d03f_110
                            value_113 = local_t2p_l11787_c7c7157d43_21.get()
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113.get()
                            value_115 = (value_114._fields[8].get() if value_114._addressed & (1 << 8) else value_114._fields[8])
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            value_117 = len(value_116.cells)
                            value_118 = int(value_117) & ((1 << 64) - 1)
                            value_119 = float(value_118)
                            value_120 = value_112 < value_119
                            value_121 = value_120
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_121:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_122 = local_t2p_l11787_c7c7157d43_21.get()
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_123 = value_122.get()
                                    value_124 = (value_123._fields[8].get() if value_123._addressed & (1 << 8) else value_123._fields[8])
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    value_126 = local_t2p_l11793_bccc67d03f_110
                                    value_127 = value_126
                                    if math.isnan(value_127):
                                        value_127 = 0
                                    elif math.isinf(value_127):
                                        value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                    else:
                                        value_127 = int(value_127)
                                    value_128 = int(value_127) & ((1 << 64) - 1)
                                    if value_128 < 0 or value_128 >= len(value_125.cells):
                                        raise PortableFault(1, None)
                                    value_129 = value_125.cells[value_128].get()
                                    local_t2p_l11794_63eedbd9b8_129 = value_129
                                    _roots.scopes[-1].append(local_t2p_l11794_63eedbd9b8_129)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_131 = local_t2p_l11793_bccc67d03f_110
                                    value_132 = value_131 != 0.0
                                    if value_132:
                                        def value_133():
                                            nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11793_bccc67d03f_110
                                            try:
                                                value_134 = local_t2p_l11788_25b8a3800d_22
                                                value_135 = value_134 + ","
                                                local_t2p_l11788_25b8a3800d_22 = value_135
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_133()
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
                                    value_136 = local_t2p_l11788_25b8a3800d_22
                                    value_137 = local_t2p_l11794_63eedbd9b8_129
                                    if value_137 is None:
                                        raise PortableFault(1, None)
                                    value_138 = value_137.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_140)
                                    value_142 = value_141 + ":"
                                    value_143 = local_t2p_l11791_b16f6cc93b_68
                                    value_144 = value_143
                                    if value_143:
                                        value_145 = local_t2p_l11794_63eedbd9b8_129
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = (value_146._fields[0].get() if value_146._addressed & (1 << 0) else value_146._fields[0])
                                        value_148 = value_147 == "value"
                                        value_144 = value_148
                                    if value_144:
                                        value_149 = ""
                                    else:
                                        value_150 = local_t2p_l11794_63eedbd9b8_129
                                        if value_150 is None:
                                            raise PortableFault(1, None)
                                        value_151 = value_150.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = (value_151._fields[1].get() if value_151._addressed & (1 << 1) else value_151._fields[1])
                                        value_149 = value_152
                                    value_153 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_153)
                                    value_155 = value_142 + value_154
                                    value_156 = value_136 + value_155
                                    local_t2p_l11788_25b8a3800d_22 = value_156
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_157 = local_t2p_l11793_bccc67d03f_110
                                value_158 = value_157 + 1.0
                                local_t2p_l11793_bccc67d03f_110 = value_158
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
                value_159 = local_t2p_l11788_25b8a3800d_22
                value_160 = value_159 + "},\"children\":["
                local_t2p_l11788_25b8a3800d_22 = value_160
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l11795_ca9dc8c319_160 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_162 = local_t2p_l11795_ca9dc8c319_160
                            value_163 = local_t2p_l11787_c7c7157d43_21.get()
                            if value_163 is None:
                                raise PortableFault(1, None)
                            value_164 = value_163.get()
                            value_165 = (value_164._fields[6].get() if value_164._addressed & (1 << 6) else value_164._fields[6])
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            value_167 = len(value_166.cells)
                            value_168 = int(value_167) & ((1 << 64) - 1)
                            value_169 = float(value_168)
                            value_170 = value_162 < value_169
                            value_171 = value_170
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_171:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_172 = local_t2p_l11795_ca9dc8c319_160
                                value_173 = value_172 != 0.0
                                if value_173:
                                    try:
                                        value_174 = local_t2p_l11788_25b8a3800d_22
                                        value_175 = value_174 + ","
                                        local_t2p_l11788_25b8a3800d_22 = value_175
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
                                value_176 = local_t2p_l11788_25b8a3800d_22
                                with _roots.heap.scope_context:
                                    try:
                                        value_177 = local_t2p_l11787_c7c7157d43_21.get()
                                        if value_177 is None:
                                            raise PortableFault(1, None)
                                        value_178 = value_177.get()
                                        value_179 = (value_178._fields[6].get() if value_178._addressed & (1 << 6) else value_178._fields[6])
                                        if value_179 is None:
                                            raise PortableFault(1, None)
                                        value_180 = value_179.get()
                                        value_181 = local_t2p_l11795_ca9dc8c319_160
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
                                        local_t2p_l11796_85142cdc64_184 = value_184
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_186 = local_t2p_l11796_85142cdc64_184
                                    value_187 = value_186 == 0.0
                                    if value_187:
                                        value_188 = "0"
                                    else:
                                        value_189 = local_t2p_l11796_85142cdc64_184
                                        value_190 = _roots.keep(_t2p_float_text(value_189, 64, "Decimal"))
                                        value_188 = value_190
                                    value_191 = _roots.keep(value_188)
                                value_192 = value_176 + value_191
                                local_t2p_l11788_25b8a3800d_22 = value_192
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_193 = local_t2p_l11795_ca9dc8c319_160
                                value_194 = value_193 + 1.0
                                local_t2p_l11795_ca9dc8c319_160 = value_194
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
                value_195 = local_t2p_l11788_25b8a3800d_22
                value_196 = value_195 + "],\"styles\":["
                local_t2p_l11788_25b8a3800d_22 = value_196
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l11797_6d095153a3_196 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_198 = local_t2p_l11787_c7c7157d43_21.get()
                _stmt_stack[-1].append(value_198)
                if value_198 is None:
                    raise PortableFault(1, None)
                value_199 = value_198.get()
                _stmt_stack[-1].append(value_199)
                value_200 = (value_199._fields[2].get() if value_199._addressed & (1 << 2) else value_199._fields[2])
                value_201 = value_200 != ""
                if value_201:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l11798_ad1a3a7123_201 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_203 = local_t2p_l11798_ad1a3a7123_201
                                    value_204 = local_t2p_l11779_4b5f01160e_0.get()
                                    if value_204 is None:
                                        raise PortableFault(1, None)
                                    value_205 = value_204.get()
                                    value_206 = (value_205._fields[12].get() if value_205._addressed & (1 << 12) else value_205._fields[12])
                                    if value_206 is None:
                                        raise PortableFault(1, None)
                                    value_207 = value_206.get()
                                    value_208 = len(value_207.cells)
                                    value_209 = int(value_208) & ((1 << 64) - 1)
                                    value_210 = float(value_209)
                                    value_211 = value_203 < value_210
                                    value_212 = value_211
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_212:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_213 = local_t2p_l11779_4b5f01160e_0.get()
                                            if value_213 is None:
                                                raise PortableFault(1, None)
                                            value_214 = value_213.get()
                                            value_215 = (value_214._fields[12].get() if value_214._addressed & (1 << 12) else value_214._fields[12])
                                            if value_215 is None:
                                                raise PortableFault(1, None)
                                            value_216 = value_215.get()
                                            value_217 = local_t2p_l11798_ad1a3a7123_201
                                            value_218 = value_217
                                            if math.isnan(value_218):
                                                value_218 = 0
                                            elif math.isinf(value_218):
                                                value_218 = ((1 << 64) - 1) if value_218 > 0 else 0
                                            else:
                                                value_218 = int(value_218)
                                            value_219 = int(value_218) & ((1 << 64) - 1)
                                            if value_219 < 0 or value_219 >= len(value_216.cells):
                                                raise PortableFault(1, None)
                                            value_220 = value_216.cells[value_219].get()
                                            local_t2p_l11799_471508e44c_220 = _roots.bind(_Cell(value_220))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_222():
                                                nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11798_ad1a3a7123_201
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_223 = local_t2p_l11799_471508e44c_220.get()
                                                        if value_223 is None:
                                                            raise PortableFault(1, None)
                                                        value_224 = value_223.get()
                                                        value_225 = (value_224._fields[2].get() if value_224._addressed & (1 << 2) else value_224._fields[2])
                                                        if value_225 is None:
                                                            raise PortableFault(1, None)
                                                        value_226 = value_225.get()
                                                        value_227 = (value_226._fields[0].get() if value_226._addressed & (1 << 0) else value_226._fields[0])
                                                        value_228 = local_t2p_l11799_471508e44c_220.get()
                                                        if value_228 is None:
                                                            raise PortableFault(1, None)
                                                        value_229 = value_228.get()
                                                        value_230 = (value_229._fields[2].get() if value_229._addressed & (1 << 2) else value_229._fields[2])
                                                        if value_230 is None:
                                                            raise PortableFault(1, None)
                                                        value_231 = value_230.get()
                                                        value_232 = (value_231._fields[1].get() if value_231._addressed & (1 << 1) else value_231._fields[1])
                                                        value_233 = local_t2p_l11783_322d4d56c2_4.get()
                                                        value_234 = local_t2p_l11784_6ae9d8ab0d_5.get()
                                                        value_235 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_782_763c25e2c9(value_227, value_232, value_233, value_234)
                                                        local_t2p_l11800_98f664125c_235 = _roots.bind(_Cell(value_235))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_237 = _roots.keep(local_t2p_l11800_98f664125c_235)
                                                    value_238 = value_237
                                                return value_238
                                            value_239 = _roots.keep(value_222())
                                            local_t2p_l11801_df7b21a43c_239 = _roots.bind(_Cell(value_239))
                                        with _roots.heap.statement_context:
                                            def value_241():
                                                nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11798_ad1a3a7123_201
                                                try:
                                                    local_t2p_l11802_d3bbd5617b_241 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_243 = local_t2p_l11802_d3bbd5617b_241
                                                            value_244 = local_t2p_l11799_471508e44c_220.get()
                                                            if value_244 is None:
                                                                raise PortableFault(1, None)
                                                            value_245 = value_244.get()
                                                            value_246 = (value_245._fields[1].get() if value_245._addressed & (1 << 1) else value_245._fields[1])
                                                            if value_246 is None:
                                                                raise PortableFault(1, None)
                                                            value_247 = value_246.get()
                                                            value_248 = (value_247._fields[1].get() if value_247._addressed & (1 << 1) else value_247._fields[1])
                                                            if value_248 is None:
                                                                raise PortableFault(1, None)
                                                            value_249 = value_248.get()
                                                            value_250 = len(value_249.cells)
                                                            value_251 = int(value_250) & ((1 << 64) - 1)
                                                            value_252 = float(value_251)
                                                            value_253 = value_243 < value_252
                                                            value_254 = value_253
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_254:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_255 = local_t2p_l11799_471508e44c_220.get()
                                                                    if value_255 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_256 = value_255.get()
                                                                    value_257 = (value_256._fields[1].get() if value_256._addressed & (1 << 1) else value_256._fields[1])
                                                                    if value_257 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_258 = value_257.get()
                                                                    value_259 = (value_258._fields[1].get() if value_258._addressed & (1 << 1) else value_258._fields[1])
                                                                    if value_259 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_260 = value_259.get()
                                                                    value_261 = local_t2p_l11802_d3bbd5617b_241
                                                                    value_262 = value_261
                                                                    if math.isnan(value_262):
                                                                        value_262 = 0
                                                                    elif math.isinf(value_262):
                                                                        value_262 = ((1 << 64) - 1) if value_262 > 0 else 0
                                                                    else:
                                                                        value_262 = int(value_262)
                                                                    value_263 = int(value_262) & ((1 << 64) - 1)
                                                                    if value_263 < 0 or value_263 >= len(value_260.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_264 = value_260.cells[value_263].get()
                                                                    local_t2p_l11803_bbfd3270d9_264 = _roots.bind(_Cell(value_264))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    value_266 = local_t2p_l11782_397410beda_3.get()
                                                                    if value_266 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_267 = value_266.get()
                                                                    value_268 = local_t2p_l11798_ad1a3a7123_201
                                                                    value_269 = value_268
                                                                    if math.isnan(value_269):
                                                                        value_269 = 0
                                                                    elif math.isinf(value_269):
                                                                        value_269 = ((1 << 64) - 1) if value_269 > 0 else 0
                                                                    else:
                                                                        value_269 = int(value_269)
                                                                    value_270 = int(value_269) & ((1 << 64) - 1)
                                                                    if value_270 < 0 or value_270 >= len(value_267.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_271 = value_267.cells[value_270].get()
                                                                    if value_271 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_272 = value_271.get()
                                                                    value_273 = (value_272._fields[3].get() if value_272._addressed & (1 << 3) else value_272._fields[3])
                                                                    if value_273 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_274 = value_273.get()
                                                                    value_275 = local_t2p_l11802_d3bbd5617b_241
                                                                    value_276 = value_275
                                                                    if math.isnan(value_276):
                                                                        value_276 = 0
                                                                    elif math.isinf(value_276):
                                                                        value_276 = ((1 << 64) - 1) if value_276 > 0 else 0
                                                                    else:
                                                                        value_276 = int(value_276)
                                                                    value_277 = int(value_276) & ((1 << 64) - 1)
                                                                    if value_277 < 0 or value_277 >= len(value_274.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_278 = value_274.cells[value_277].get()
                                                                    local_t2p_l11804_0ce4db6789_278 = _roots.bind(_Cell(value_278))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_280 = local_t2p_l11804_0ce4db6789_278.get()
                                                                    _stmt_stack[-1].append(value_280)
                                                                    if value_280 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_281 = value_280.get()
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = (value_281._fields[4].get() if value_281._addressed & (1 << 4) else value_281._fields[4])
                                                                    value_283 = not (value_282)
                                                                    if value_283:
                                                                        with _roots.heap.statement_context:
                                                                            value_284 = None
                                                                            try:
                                                                                value_286 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                _stmt_stack[-1].append(value_286)
                                                                                if value_286 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_287 = value_286.get()
                                                                                _stmt_stack[-1].append(value_287)
                                                                                value_285 = value_287
                                                                            except PortableFault as value_288:
                                                                                value_284 = value_288
                                                                                value_285 = None
                                                                            value_289 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                            _stmt_stack[-1].append(value_289)
                                                                            if value_289 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_290 = value_289.get()
                                                                            _stmt_stack[-1].append(value_290)
                                                                            value_291 = (value_290._fields[3].get() if value_290._addressed & (1 << 3) else value_290._fields[3])
                                                                            _stmt_stack[-1].append(value_291)
                                                                            value_292 = _Cell(value_291)
                                                                            _stmt_stack[-1].append(value_292)
                                                                            value_293 = local_t2p_l11801_df7b21a43c_239.get()
                                                                            _stmt_stack[-1].append(value_293)
                                                                            value_294 = _Cell(value_293)
                                                                            _stmt_stack[-1].append(value_294)
                                                                            value_295 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssConditions_4672_55c0c746f0(state, value_292, value_294)
                                                                            if value_284 is not None:
                                                                                raise value_284
                                                                            value_285._cell(5).value = value_295
                                                                        try:
                                                                            value_296 = None
                                                                            try:
                                                                                value_298 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                if value_298 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_299 = value_298.get()
                                                                                value_297 = value_299
                                                                            except PortableFault as value_300:
                                                                                value_296 = value_300
                                                                                value_297 = None
                                                                            if value_296 is not None:
                                                                                raise value_296
                                                                            value_297._cell(4).value = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_301 = local_t2p_l11804_0ce4db6789_278.get()
                                                                    _stmt_stack[-1].append(value_301)
                                                                    if value_301 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_302 = value_301.get()
                                                                    _stmt_stack[-1].append(value_302)
                                                                    value_303 = (value_302._fields[5].get() if value_302._addressed & (1 << 5) else value_302._fields[5])
                                                                    value_304 = not (value_303)
                                                                    if value_304:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_305 = local_t2p_l11787_c7c7157d43_21.get()
                                                                    _stmt_stack[-1].append(value_305)
                                                                    if value_305 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_306 = value_305.get()
                                                                    _stmt_stack[-1].append(value_306)
                                                                    value_307 = (value_306._fields[2].get() if value_306._addressed & (1 << 2) else value_306._fields[2])
                                                                    value_308 = value_307 == "input"
                                                                    value_309 = value_308
                                                                    if not value_308:
                                                                        value_310 = local_t2p_l11787_c7c7157d43_21.get()
                                                                        _stmt_stack[-1].append(value_310)
                                                                        if value_310 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_311 = value_310.get()
                                                                        _stmt_stack[-1].append(value_311)
                                                                        value_312 = (value_311._fields[2].get() if value_311._addressed & (1 << 2) else value_311._fields[2])
                                                                        value_313 = value_312 == "textarea"
                                                                        value_309 = value_313
                                                                    if value_309:
                                                                        value_314 = 2.0
                                                                    else:
                                                                        value_314 = 1.0
                                                                    local_t2p_l11805_0d92c427dc_314 = value_314
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        local_t2p_l11806_cd43e1ee92_315 = 0.0
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_317 = local_t2p_l11806_cd43e1ee92_315
                                                                                value_318 = local_t2p_l11805_0d92c427dc_314
                                                                                value_319 = value_317 < value_318
                                                                                value_320 = value_319
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_320:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_321 = local_t2p_l11806_cd43e1ee92_315
                                                                                        value_322 = value_321 == 0.0
                                                                                        if value_322:
                                                                                            value_323 = ""
                                                                                        else:
                                                                                            value_323 = "::placeholder"
                                                                                        local_t2p_l11807_a1b672772d_323 = value_323
                                                                                    try:
                                                                                        local_t2p_l11808_1fc486353a_324 = False
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_326():
                                                                                            nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11798_ad1a3a7123_201, local_t2p_l11802_d3bbd5617b_241, local_t2p_l11805_0d92c427dc_314, local_t2p_l11806_cd43e1ee92_315, local_t2p_l11807_a1b672772d_323, local_t2p_l11808_1fc486353a_324
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_327 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
                                                                                                    local_t2p_l11809_72fd50c8f1_327 = _roots.bind(_Cell(value_327))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_329 = _roots.keep(local_t2p_l11809_72fd50c8f1_327)
                                                                                                value_330 = value_329
                                                                                            return value_330
                                                                                        value_331 = _roots.keep(value_326())
                                                                                        local_t2p_l11810_2cdfa60fbd_331 = _roots.bind(_Cell(value_331))
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_333():
                                                                                            nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11798_ad1a3a7123_201, local_t2p_l11802_d3bbd5617b_241, local_t2p_l11805_0d92c427dc_314, local_t2p_l11806_cd43e1ee92_315, local_t2p_l11807_a1b672772d_323, local_t2p_l11808_1fc486353a_324
                                                                                            try:
                                                                                                local_t2p_l11811_9d19cb074a_333 = 0.0
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            with _roots.heap.statement_context:
                                                                                                while True:
                                                                                                    try:
                                                                                                        value_335 = local_t2p_l11811_9d19cb074a_333
                                                                                                        value_336 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                        if value_336 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_337 = value_336.get()
                                                                                                        value_338 = (value_337._fields[1].get() if value_337._addressed & (1 << 1) else value_337._fields[1])
                                                                                                        if value_338 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_339 = value_338.get()
                                                                                                        value_340 = len(value_339.cells)
                                                                                                        value_341 = int(value_340) & ((1 << 64) - 1)
                                                                                                        value_342 = float(value_341)
                                                                                                        value_343 = value_335 < value_342
                                                                                                        value_344 = value_343
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    if not value_344:
                                                                                                        break
                                                                                                    try:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_345 = local_t2p_l11806_cd43e1ee92_315
                                                                                                                value_346 = value_345 == 0.0
                                                                                                                if value_346:
                                                                                                                    value_348 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    _stmt_stack[-1].append(value_348)
                                                                                                                    if value_348 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_349 = value_348.get()
                                                                                                                    _stmt_stack[-1].append(value_349)
                                                                                                                    value_350 = (value_349._fields[0].get() if value_349._addressed & (1 << 0) else value_349._fields[0])
                                                                                                                    _stmt_stack[-1].append(value_350)
                                                                                                                    value_351 = _Cell(value_350)
                                                                                                                    _stmt_stack[-1].append(value_351)
                                                                                                                    value_352 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    _stmt_stack[-1].append(value_352)
                                                                                                                    if value_352 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_353 = value_352.get()
                                                                                                                    _stmt_stack[-1].append(value_353)
                                                                                                                    value_354 = (value_353._fields[1].get() if value_353._addressed & (1 << 1) else value_353._fields[1])
                                                                                                                    _stmt_stack[-1].append(value_354)
                                                                                                                    if value_354 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_355 = value_354.get()
                                                                                                                    _stmt_stack[-1].append(value_355)
                                                                                                                    value_356 = local_t2p_l11811_9d19cb074a_333
                                                                                                                    value_357 = value_356
                                                                                                                    if math.isnan(value_357):
                                                                                                                        value_357 = 0
                                                                                                                    elif math.isinf(value_357):
                                                                                                                        value_357 = ((1 << 64) - 1) if value_357 > 0 else 0
                                                                                                                    else:
                                                                                                                        value_357 = int(value_357)
                                                                                                                    value_358 = int(value_357) & ((1 << 64) - 1)
                                                                                                                    if value_358 < 0 or value_358 >= len(value_355.cells):
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_359 = value_355.cells[value_358].get()
                                                                                                                    value_360 = _Cell(value_359)
                                                                                                                    _stmt_stack[-1].append(value_360)
                                                                                                                    value_361 = local_t2p_l11786_640d954d9c_12.get()
                                                                                                                    _stmt_stack[-1].append(value_361)
                                                                                                                    value_362 = _Cell(value_361)
                                                                                                                    _stmt_stack[-1].append(value_362)
                                                                                                                    value_363 = local_t2p_l11780_ac9d2ca167_1.get()
                                                                                                                    value_364 = _Cell(value_363)
                                                                                                                    _stmt_stack[-1].append(value_364)
                                                                                                                    value_365 = local_t2p_l11781_5b8894d9c3_2.get()
                                                                                                                    _stmt_stack[-1].append(value_365)
                                                                                                                    value_366 = _Cell(value_365)
                                                                                                                    _stmt_stack[-1].append(value_366)
                                                                                                                    value_367 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssMatchesObserv_ad8a4dd80e(state, value_351, value_360, value_362, value_364, value_366)
                                                                                                                    value_347 = value_367
                                                                                                                else:
                                                                                                                    value_368 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    _stmt_stack[-1].append(value_368)
                                                                                                                    if value_368 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_369 = value_368.get()
                                                                                                                    _stmt_stack[-1].append(value_369)
                                                                                                                    value_370 = (value_369._fields[0].get() if value_369._addressed & (1 << 0) else value_369._fields[0])
                                                                                                                    _stmt_stack[-1].append(value_370)
                                                                                                                    value_371 = _Cell(value_370)
                                                                                                                    _stmt_stack[-1].append(value_371)
                                                                                                                    value_372 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    _stmt_stack[-1].append(value_372)
                                                                                                                    if value_372 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_373 = value_372.get()
                                                                                                                    _stmt_stack[-1].append(value_373)
                                                                                                                    value_374 = (value_373._fields[1].get() if value_373._addressed & (1 << 1) else value_373._fields[1])
                                                                                                                    _stmt_stack[-1].append(value_374)
                                                                                                                    if value_374 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_375 = value_374.get()
                                                                                                                    _stmt_stack[-1].append(value_375)
                                                                                                                    value_376 = local_t2p_l11811_9d19cb074a_333
                                                                                                                    value_377 = value_376
                                                                                                                    if math.isnan(value_377):
                                                                                                                        value_377 = 0
                                                                                                                    elif math.isinf(value_377):
                                                                                                                        value_377 = ((1 << 64) - 1) if value_377 > 0 else 0
                                                                                                                    else:
                                                                                                                        value_377 = int(value_377)
                                                                                                                    value_378 = int(value_377) & ((1 << 64) - 1)
                                                                                                                    if value_378 < 0 or value_378 >= len(value_375.cells):
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_379 = value_375.cells[value_378].get()
                                                                                                                    value_380 = _Cell(value_379)
                                                                                                                    _stmt_stack[-1].append(value_380)
                                                                                                                    value_381 = local_t2p_l11786_640d954d9c_12.get()
                                                                                                                    _stmt_stack[-1].append(value_381)
                                                                                                                    value_382 = _Cell(value_381)
                                                                                                                    _stmt_stack[-1].append(value_382)
                                                                                                                    value_383 = local_t2p_l11780_ac9d2ca167_1.get()
                                                                                                                    value_384 = _Cell(value_383)
                                                                                                                    _stmt_stack[-1].append(value_384)
                                                                                                                    value_385 = local_t2p_l11781_5b8894d9c3_2.get()
                                                                                                                    _stmt_stack[-1].append(value_385)
                                                                                                                    value_386 = _Cell(value_385)
                                                                                                                    _stmt_stack[-1].append(value_386)
                                                                                                                    value_387 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssMatchesPlaceh_24c2b6e0bc(state, value_371, value_380, value_382, value_384, value_386)
                                                                                                                    value_347 = value_387
                                                                                                                local_t2p_l11812_cc85eaa0fe_387 = value_347
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_389 = local_t2p_l11812_cc85eaa0fe_387
                                                                                                                value_390 = not (value_389)
                                                                                                                if value_390:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        raise _Continue()
                                                                                                                else:
                                                                                                                    pass
                                                                                                            with _roots.heap.statement_context:
                                                                                                                while True:
                                                                                                                    try:
                                                                                                                        value_391 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                                                        if value_391 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_392 = value_391.get()
                                                                                                                        value_393 = (value_392._fields[6].get() if value_392._addressed & (1 << 6) else value_392._fields[6])
                                                                                                                        if value_393 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_394 = value_393.get()
                                                                                                                        value_395 = len(value_394.cells)
                                                                                                                        value_396 = int(value_395) & ((1 << 64) - 1)
                                                                                                                        value_397 = float(value_396)
                                                                                                                        value_398 = local_t2p_l11811_9d19cb074a_333
                                                                                                                        value_399 = value_397 <= value_398
                                                                                                                        value_400 = value_399
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                                    if not value_400:
                                                                                                                        break
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_401 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                                                            _stmt_stack[-1].append(value_401)
                                                                                                                            if value_401 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_402 = value_401.get()
                                                                                                                            _stmt_stack[-1].append(value_402)
                                                                                                                            value_403 = (value_402._fields[6].get() if value_402._addressed & (1 << 6) else value_402._fields[6])
                                                                                                                            _stmt_stack[-1].append(value_403)
                                                                                                                            if value_403 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_404 = value_403.get()
                                                                                                                            _stmt_stack[-1].append(value_404)
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                try:
                                                                                                                                    value_405 = -(1.0)
                                                                                                                                    value_406 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(value_405, 0.0, 0.0)
                                                                                                                                    local_t2p_l11813_98c3e41de6_406 = _roots.bind(_Cell(value_406))
                                                                                                                                finally:
                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                            _stmt_heap.collect()
                                                                                                                                value_408 = _roots.keep(local_t2p_l11813_98c3e41de6_406)
                                                                                                                                value_409 = value_408
                                                                                                                            value_410 = value_404.capacity
                                                                                                                            try:
                                                                                                                                value_404.cells.append(_Cell(value_409))
                                                                                                                                value_411 = len(value_404.cells)
                                                                                                                                value_404.capacity = value_410 if value_411 <= value_410 else max(value_411, max(1, value_410 * 2))
                                                                                                                                if value_404.capacity != value_410:
                                                                                                                                    value_404.owner = object()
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
                                                                                                                value_412 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                                                _stmt_stack[-1].append(value_412)
                                                                                                                if value_412 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_413 = value_412.get()
                                                                                                                _stmt_stack[-1].append(value_413)
                                                                                                                value_414 = (value_413._fields[6].get() if value_413._addressed & (1 << 6) else value_413._fields[6])
                                                                                                                _stmt_stack[-1].append(value_414)
                                                                                                                if value_414 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_415 = value_414.get()
                                                                                                                _stmt_stack[-1].append(value_415)
                                                                                                                value_416 = local_t2p_l11811_9d19cb074a_333
                                                                                                                value_417 = value_416
                                                                                                                if math.isnan(value_417):
                                                                                                                    value_417 = 0
                                                                                                                elif math.isinf(value_417):
                                                                                                                    value_417 = ((1 << 64) - 1) if value_417 > 0 else 0
                                                                                                                else:
                                                                                                                    value_417 = int(value_417)
                                                                                                                value_418 = int(value_417) & ((1 << 64) - 1)
                                                                                                                if value_418 < 0 or value_418 >= len(value_415.cells):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_419 = value_415.cells[value_418].get()
                                                                                                                _stmt_stack[-1].append(value_419)
                                                                                                                if value_419 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_420 = value_419.get()
                                                                                                                _stmt_stack[-1].append(value_420)
                                                                                                                value_421 = (value_420._fields[0].get() if value_420._addressed & (1 << 0) else value_420._fields[0])
                                                                                                                value_422 = value_421 < 0.0
                                                                                                                if value_422:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_423 = None
                                                                                                                        try:
                                                                                                                            value_425 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                                                            _stmt_stack[-1].append(value_425)
                                                                                                                            if value_425 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_426 = value_425.get()
                                                                                                                            _stmt_stack[-1].append(value_426)
                                                                                                                            value_427 = (value_426._fields[6].get() if value_426._addressed & (1 << 6) else value_426._fields[6])
                                                                                                                            _stmt_stack[-1].append(value_427)
                                                                                                                            if value_427 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_428 = value_427.get()
                                                                                                                            _stmt_stack[-1].append(value_428)
                                                                                                                            value_424 = value_428
                                                                                                                        except PortableFault as value_429:
                                                                                                                            value_423 = value_429
                                                                                                                            value_424 = None
                                                                                                                        value_430 = local_t2p_l11811_9d19cb074a_333
                                                                                                                        value_431 = value_430
                                                                                                                        if math.isnan(value_431):
                                                                                                                            value_431 = 0
                                                                                                                        elif math.isinf(value_431):
                                                                                                                            value_431 = ((1 << 64) - 1) if value_431 > 0 else 0
                                                                                                                        else:
                                                                                                                            value_431 = int(value_431)
                                                                                                                        value_432 = int(value_431) & ((1 << 64) - 1)
                                                                                                                        value_433 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                        _stmt_stack[-1].append(value_433)
                                                                                                                        if value_433 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_434 = value_433.get()
                                                                                                                        _stmt_stack[-1].append(value_434)
                                                                                                                        value_435 = (value_434._fields[0].get() if value_434._addressed & (1 << 0) else value_434._fields[0])
                                                                                                                        _stmt_stack[-1].append(value_435)
                                                                                                                        value_436 = _Cell(value_435)
                                                                                                                        _stmt_stack[-1].append(value_436)
                                                                                                                        value_437 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                        _stmt_stack[-1].append(value_437)
                                                                                                                        if value_437 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_438 = value_437.get()
                                                                                                                        _stmt_stack[-1].append(value_438)
                                                                                                                        value_439 = (value_438._fields[1].get() if value_438._addressed & (1 << 1) else value_438._fields[1])
                                                                                                                        _stmt_stack[-1].append(value_439)
                                                                                                                        if value_439 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_440 = value_439.get()
                                                                                                                        _stmt_stack[-1].append(value_440)
                                                                                                                        value_441 = local_t2p_l11811_9d19cb074a_333
                                                                                                                        value_442 = value_441
                                                                                                                        if math.isnan(value_442):
                                                                                                                            value_442 = 0
                                                                                                                        elif math.isinf(value_442):
                                                                                                                            value_442 = ((1 << 64) - 1) if value_442 > 0 else 0
                                                                                                                        else:
                                                                                                                            value_442 = int(value_442)
                                                                                                                        value_443 = int(value_442) & ((1 << 64) - 1)
                                                                                                                        if value_443 < 0 or value_443 >= len(value_440.cells):
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_444 = value_440.cells[value_443].get()
                                                                                                                        value_445 = _Cell(value_444)
                                                                                                                        _stmt_stack[-1].append(value_445)
                                                                                                                        value_446 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssSpecificity_1_09d3e44ff1(state, value_436, value_445)
                                                                                                                        _stmt_stack[-1].append(value_446)
                                                                                                                        if value_423 is not None:
                                                                                                                            raise value_423
                                                                                                                        if value_432 < 0 or value_432 >= len(value_424.cells):
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_424.cells[value_432].value = value_446
                                                                                                                else:
                                                                                                                    pass
                                                                                                            try:
                                                                                                                value_447 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                                                if value_447 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_448 = value_447.get()
                                                                                                                value_449 = (value_448._fields[6].get() if value_448._addressed & (1 << 6) else value_448._fields[6])
                                                                                                                if value_449 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_450 = value_449.get()
                                                                                                                value_451 = local_t2p_l11811_9d19cb074a_333
                                                                                                                value_452 = value_451
                                                                                                                if math.isnan(value_452):
                                                                                                                    value_452 = 0
                                                                                                                elif math.isinf(value_452):
                                                                                                                    value_452 = ((1 << 64) - 1) if value_452 > 0 else 0
                                                                                                                else:
                                                                                                                    value_452 = int(value_452)
                                                                                                                value_453 = int(value_452) & ((1 << 64) - 1)
                                                                                                                if value_453 < 0 or value_453 >= len(value_450.cells):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_454 = value_450.cells[value_453].get()
                                                                                                                local_t2p_l11814_66f4e4247c_454 = value_454
                                                                                                                _roots.scopes[-1].append(local_t2p_l11814_66f4e4247c_454)
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_456 = local_t2p_l11808_1fc486353a_324
                                                                                                                value_457 = not (value_456)
                                                                                                                value_458 = value_457
                                                                                                                if not value_457:
                                                                                                                    value_459 = local_t2p_l11814_66f4e4247c_454
                                                                                                                    value_460 = _Cell(value_459)
                                                                                                                    _stmt_stack[-1].append(value_460)
                                                                                                                    value_461 = local_t2p_l11810_2cdfa60fbd_331.get()
                                                                                                                    _stmt_stack[-1].append(value_461)
                                                                                                                    value_462 = _Cell(value_461)
                                                                                                                    _stmt_stack[-1].append(value_462)
                                                                                                                    value_463 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWeightGreater_cb7df98b4c(state, value_460, value_462)
                                                                                                                    value_458 = value_463
                                                                                                                if value_458:
                                                                                                                    try:
                                                                                                                        value_464 = local_t2p_l11814_66f4e4247c_454
                                                                                                                        local_t2p_l11810_2cdfa60fbd_331.value = value_464
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                                else:
                                                                                                                    pass
                                                                                                            try:
                                                                                                                local_t2p_l11808_1fc486353a_324 = True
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
                                                                                                            value_465 = local_t2p_l11811_9d19cb074a_333
                                                                                                            value_466 = value_465 + 1.0
                                                                                                            local_t2p_l11811_9d19cb074a_333 = value_466
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                    except _Continue:
                                                                                                        continue
                                                                                                    except _Break:
                                                                                                        break
                                                                                        value_333()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_467 = local_t2p_l11808_1fc486353a_324
                                                                                        value_468 = not (value_467)
                                                                                        if value_468:
                                                                                            def value_469():
                                                                                                nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11798_ad1a3a7123_201, local_t2p_l11802_d3bbd5617b_241, local_t2p_l11805_0d92c427dc_314, local_t2p_l11806_cd43e1ee92_315, local_t2p_l11807_a1b672772d_323, local_t2p_l11808_1fc486353a_324
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Continue()
                                                                                            value_469()
                                                                                        else:
                                                                                            pass
                                                                                    with _roots.heap.statement_context:
                                                                                        value_470 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                        _stmt_stack[-1].append(value_470)
                                                                                        if value_470 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_471 = value_470.get()
                                                                                        _stmt_stack[-1].append(value_471)
                                                                                        value_472 = (value_471._fields[2].get() if value_471._addressed & (1 << 2) else value_471._fields[2])
                                                                                        _stmt_stack[-1].append(value_472)
                                                                                        if value_472 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_473 = value_472.get()
                                                                                        _stmt_stack[-1].append(value_473)
                                                                                        value_474 = len(value_473.cells)
                                                                                        value_475 = int(value_474) & ((1 << 64) - 1)
                                                                                        value_476 = float(value_475)
                                                                                        value_477 = value_476 == 0.0
                                                                                        if value_477:
                                                                                            def value_478():
                                                                                                nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11798_ad1a3a7123_201, local_t2p_l11802_d3bbd5617b_241, local_t2p_l11805_0d92c427dc_314, local_t2p_l11806_cd43e1ee92_315, local_t2p_l11807_a1b672772d_323, local_t2p_l11808_1fc486353a_324
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Continue()
                                                                                            value_478()
                                                                                        else:
                                                                                            pass
                                                                                    with _roots.heap.statement_context:
                                                                                        value_479 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                        _stmt_stack[-1].append(value_479)
                                                                                        if value_479 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_480 = value_479.get()
                                                                                        _stmt_stack[-1].append(value_480)
                                                                                        value_481 = (value_480._fields[3].get() if value_480._addressed & (1 << 3) else value_480._fields[3])
                                                                                        value_482 = not (value_481)
                                                                                        value_483 = value_482
                                                                                        if not value_482:
                                                                                            value_484 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                            _stmt_stack[-1].append(value_484)
                                                                                            if value_484 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_485 = value_484.get()
                                                                                            _stmt_stack[-1].append(value_485)
                                                                                            value_486 = (value_485._fields[2].get() if value_485._addressed & (1 << 2) else value_485._fields[2])
                                                                                            value_487 = local_t2p_l11807_a1b672772d_323
                                                                                            value_488 = value_486 != value_487
                                                                                            value_483 = value_488
                                                                                        value_489 = value_483
                                                                                        if not value_483:
                                                                                            value_490 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                            _stmt_stack[-1].append(value_490)
                                                                                            if value_490 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_491 = value_490.get()
                                                                                            _stmt_stack[-1].append(value_491)
                                                                                            value_492 = (value_491._fields[0].get() if value_491._addressed & (1 << 0) else value_491._fields[0])
                                                                                            _stmt_stack[-1].append(value_492)
                                                                                            if value_492 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_493 = value_492.get()
                                                                                            _stmt_stack[-1].append(value_493)
                                                                                            value_494 = (value_493._fields[0].get() if value_493._addressed & (1 << 0) else value_493._fields[0])
                                                                                            value_495 = local_t2p_l11810_2cdfa60fbd_331.get()
                                                                                            _stmt_stack[-1].append(value_495)
                                                                                            if value_495 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_496 = value_495.get()
                                                                                            _stmt_stack[-1].append(value_496)
                                                                                            value_497 = (value_496._fields[0].get() if value_496._addressed & (1 << 0) else value_496._fields[0])
                                                                                            value_498 = value_494 != value_497
                                                                                            value_489 = value_498
                                                                                        value_499 = value_489
                                                                                        if not value_489:
                                                                                            value_500 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                            _stmt_stack[-1].append(value_500)
                                                                                            if value_500 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_501 = value_500.get()
                                                                                            _stmt_stack[-1].append(value_501)
                                                                                            value_502 = (value_501._fields[0].get() if value_501._addressed & (1 << 0) else value_501._fields[0])
                                                                                            _stmt_stack[-1].append(value_502)
                                                                                            if value_502 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_503 = value_502.get()
                                                                                            _stmt_stack[-1].append(value_503)
                                                                                            value_504 = (value_503._fields[1].get() if value_503._addressed & (1 << 1) else value_503._fields[1])
                                                                                            value_505 = local_t2p_l11810_2cdfa60fbd_331.get()
                                                                                            _stmt_stack[-1].append(value_505)
                                                                                            if value_505 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_506 = value_505.get()
                                                                                            _stmt_stack[-1].append(value_506)
                                                                                            value_507 = (value_506._fields[1].get() if value_506._addressed & (1 << 1) else value_506._fields[1])
                                                                                            value_508 = value_504 != value_507
                                                                                            value_499 = value_508
                                                                                        value_509 = value_499
                                                                                        if not value_499:
                                                                                            value_510 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                            _stmt_stack[-1].append(value_510)
                                                                                            if value_510 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_511 = value_510.get()
                                                                                            _stmt_stack[-1].append(value_511)
                                                                                            value_512 = (value_511._fields[0].get() if value_511._addressed & (1 << 0) else value_511._fields[0])
                                                                                            _stmt_stack[-1].append(value_512)
                                                                                            if value_512 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_513 = value_512.get()
                                                                                            _stmt_stack[-1].append(value_513)
                                                                                            value_514 = (value_513._fields[2].get() if value_513._addressed & (1 << 2) else value_513._fields[2])
                                                                                            value_515 = local_t2p_l11810_2cdfa60fbd_331.get()
                                                                                            _stmt_stack[-1].append(value_515)
                                                                                            if value_515 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_516 = value_515.get()
                                                                                            _stmt_stack[-1].append(value_516)
                                                                                            value_517 = (value_516._fields[2].get() if value_516._addressed & (1 << 2) else value_516._fields[2])
                                                                                            value_518 = value_514 != value_517
                                                                                            value_509 = value_518
                                                                                        if value_509:
                                                                                            def value_519():
                                                                                                nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11798_ad1a3a7123_201, local_t2p_l11802_d3bbd5617b_241, local_t2p_l11805_0d92c427dc_314, local_t2p_l11806_cd43e1ee92_315, local_t2p_l11807_a1b672772d_323, local_t2p_l11808_1fc486353a_324
                                                                                                try:
                                                                                                    local_t2p_l11815_404f463290_519 = ""
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    try:
                                                                                                        local_t2p_l11816_ee5cdd3659_520 = 0.0
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.statement_context:
                                                                                                        while True:
                                                                                                            try:
                                                                                                                value_522 = local_t2p_l11816_ee5cdd3659_520
                                                                                                                value_523 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                if value_523 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_524 = value_523.get()
                                                                                                                value_525 = (value_524._fields[2].get() if value_524._addressed & (1 << 2) else value_524._fields[2])
                                                                                                                if value_525 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_526 = value_525.get()
                                                                                                                value_527 = len(value_526.cells)
                                                                                                                value_528 = int(value_527) & ((1 << 64) - 1)
                                                                                                                value_529 = float(value_528)
                                                                                                                value_530 = value_522 < value_529
                                                                                                                value_531 = value_530
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                            if not value_531:
                                                                                                                break
                                                                                                            try:
                                                                                                                try:
                                                                                                                    value_532 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    if value_532 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_533 = value_532.get()
                                                                                                                    value_534 = (value_533._fields[2].get() if value_533._addressed & (1 << 2) else value_533._fields[2])
                                                                                                                    if value_534 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_535 = value_534.get()
                                                                                                                    value_536 = local_t2p_l11816_ee5cdd3659_520
                                                                                                                    value_537 = value_536
                                                                                                                    if math.isnan(value_537):
                                                                                                                        value_537 = 0
                                                                                                                    elif math.isinf(value_537):
                                                                                                                        value_537 = ((1 << 64) - 1) if value_537 > 0 else 0
                                                                                                                    else:
                                                                                                                        value_537 = int(value_537)
                                                                                                                    value_538 = int(value_537) & ((1 << 64) - 1)
                                                                                                                    if value_538 < 0 or value_538 >= len(value_535.cells):
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_539 = value_535.cells[value_538].get()
                                                                                                                    local_t2p_l11817_bc962d5692_539 = value_539
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_541 = local_t2p_l11816_ee5cdd3659_520
                                                                                                                    value_542 = value_541 != 0.0
                                                                                                                    if value_542:
                                                                                                                        try:
                                                                                                                            value_543 = local_t2p_l11815_404f463290_519
                                                                                                                            value_544 = value_543 + ","
                                                                                                                            local_t2p_l11815_404f463290_519 = value_544
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                    else:
                                                                                                                        pass
                                                                                                                try:
                                                                                                                    value_545 = local_t2p_l11815_404f463290_519
                                                                                                                    value_546 = value_545 + "{"
                                                                                                                    local_t2p_l11815_404f463290_519 = value_546
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_547 = local_t2p_l11807_a1b672772d_323
                                                                                                                    value_548 = value_547 != ""
                                                                                                                    if value_548:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_549 = local_t2p_l11815_404f463290_519
                                                                                                                            value_550 = local_t2p_l11807_a1b672772d_323
                                                                                                                            value_551 = _Cell(value_550)
                                                                                                                            _stmt_stack[-1].append(value_551)
                                                                                                                            value_552 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_551)
                                                                                                                            value_553 = "\"pseudo\":" + value_552
                                                                                                                            value_554 = value_553 + ","
                                                                                                                            value_555 = value_549 + value_554
                                                                                                                            local_t2p_l11815_404f463290_519 = value_555
                                                                                                                    else:
                                                                                                                        pass
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_556 = local_t2p_l11815_404f463290_519
                                                                                                                    value_557 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    _stmt_stack[-1].append(value_557)
                                                                                                                    if value_557 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_558 = value_557.get()
                                                                                                                    _stmt_stack[-1].append(value_558)
                                                                                                                    value_559 = (value_558._fields[0].get() if value_558._addressed & (1 << 0) else value_558._fields[0])
                                                                                                                    _stmt_stack[-1].append(value_559)
                                                                                                                    value_560 = _Cell(value_559)
                                                                                                                    _stmt_stack[-1].append(value_560)
                                                                                                                    value_561 = local_t2p_l11817_bc962d5692_539
                                                                                                                    value_562 = _Cell(value_561)
                                                                                                                    _stmt_stack[-1].append(value_562)
                                                                                                                    value_563 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssProperty_9042___eb8c94542d(state, value_560, value_562)
                                                                                                                    value_564 = _Cell(value_563)
                                                                                                                    _stmt_stack[-1].append(value_564)
                                                                                                                    value_565 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_564)
                                                                                                                    value_566 = "\"name\":" + value_565
                                                                                                                    value_567 = value_566 + ",\"value\":"
                                                                                                                    value_568 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    _stmt_stack[-1].append(value_568)
                                                                                                                    if value_568 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_569 = value_568.get()
                                                                                                                    _stmt_stack[-1].append(value_569)
                                                                                                                    value_570 = (value_569._fields[0].get() if value_569._addressed & (1 << 0) else value_569._fields[0])
                                                                                                                    _stmt_stack[-1].append(value_570)
                                                                                                                    value_571 = _Cell(value_570)
                                                                                                                    _stmt_stack[-1].append(value_571)
                                                                                                                    value_572 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    _stmt_stack[-1].append(value_572)
                                                                                                                    if value_572 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_573 = value_572.get()
                                                                                                                    _stmt_stack[-1].append(value_573)
                                                                                                                    value_574 = (value_573._fields[0].get() if value_573._addressed & (1 << 0) else value_573._fields[0])
                                                                                                                    _stmt_stack[-1].append(value_574)
                                                                                                                    value_575 = _Cell(value_574)
                                                                                                                    _stmt_stack[-1].append(value_575)
                                                                                                                    value_576 = local_t2p_l11817_bc962d5692_539
                                                                                                                    value_577 = _Cell(value_576)
                                                                                                                    _stmt_stack[-1].append(value_577)
                                                                                                                    value_578 = _Cell("value")
                                                                                                                    _stmt_stack[-1].append(value_578)
                                                                                                                    value_579 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_575, value_577, value_578)
                                                                                                                    value_580 = _Cell(value_579)
                                                                                                                    _stmt_stack[-1].append(value_580)
                                                                                                                    value_581 = fn_t2p_rt_browser_presentation_ts_text_2137_34c21e4a28(state, value_571, value_580)
                                                                                                                    value_582 = _Cell(value_581)
                                                                                                                    _stmt_stack[-1].append(value_582)
                                                                                                                    value_583 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_582)
                                                                                                                    value_584 = value_567 + value_583
                                                                                                                    value_585 = value_584 + ",\"important\":"
                                                                                                                    value_586 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    _stmt_stack[-1].append(value_586)
                                                                                                                    if value_586 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_587 = value_586.get()
                                                                                                                    _stmt_stack[-1].append(value_587)
                                                                                                                    value_588 = (value_587._fields[0].get() if value_587._addressed & (1 << 0) else value_587._fields[0])
                                                                                                                    _stmt_stack[-1].append(value_588)
                                                                                                                    value_589 = _Cell(value_588)
                                                                                                                    _stmt_stack[-1].append(value_589)
                                                                                                                    value_590 = local_t2p_l11803_bbfd3270d9_264.get()
                                                                                                                    _stmt_stack[-1].append(value_590)
                                                                                                                    if value_590 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_591 = value_590.get()
                                                                                                                    _stmt_stack[-1].append(value_591)
                                                                                                                    value_592 = (value_591._fields[0].get() if value_591._addressed & (1 << 0) else value_591._fields[0])
                                                                                                                    _stmt_stack[-1].append(value_592)
                                                                                                                    value_593 = _Cell(value_592)
                                                                                                                    _stmt_stack[-1].append(value_593)
                                                                                                                    value_594 = local_t2p_l11817_bc962d5692_539
                                                                                                                    value_595 = _Cell(value_594)
                                                                                                                    _stmt_stack[-1].append(value_595)
                                                                                                                    value_596 = _Cell("important")
                                                                                                                    _stmt_stack[-1].append(value_596)
                                                                                                                    value_597 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_593, value_595, value_596)
                                                                                                                    value_598 = _Cell(value_597)
                                                                                                                    _stmt_stack[-1].append(value_598)
                                                                                                                    value_599 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_589, value_598)
                                                                                                                    _stmt_stack[-1].append(value_599)
                                                                                                                    if value_599 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_600 = value_599.get()
                                                                                                                    _stmt_stack[-1].append(value_600)
                                                                                                                    value_601 = (value_600._fields[1].get() if value_600._addressed & (1 << 1) else value_600._fields[1])
                                                                                                                    value_602 = value_601 == "true"
                                                                                                                    if value_602:
                                                                                                                        value_603 = "true"
                                                                                                                    else:
                                                                                                                        value_603 = "false"
                                                                                                                    value_604 = value_585 + value_603
                                                                                                                    value_605 = value_604 + ",\"ids\":"
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        try:
                                                                                                                            value_606 = local_t2p_l11810_2cdfa60fbd_331.get()
                                                                                                                            if value_606 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_607 = value_606.get()
                                                                                                                            value_608 = (value_607._fields[0].get() if value_607._addressed & (1 << 0) else value_607._fields[0])
                                                                                                                            local_t2p_l11818_65d83ef787_608 = value_608
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        value_610 = local_t2p_l11818_65d83ef787_608
                                                                                                                        value_611 = value_610 == 0.0
                                                                                                                        if value_611:
                                                                                                                            value_612 = "0"
                                                                                                                        else:
                                                                                                                            value_613 = local_t2p_l11818_65d83ef787_608
                                                                                                                            value_614 = _roots.keep(_t2p_float_text(value_613, 64, "Decimal"))
                                                                                                                            value_612 = value_614
                                                                                                                        value_615 = _roots.keep(value_612)
                                                                                                                    value_616 = value_605 + value_615
                                                                                                                    value_617 = value_616 + ",\"classes\":"
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        try:
                                                                                                                            value_618 = local_t2p_l11810_2cdfa60fbd_331.get()
                                                                                                                            if value_618 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_619 = value_618.get()
                                                                                                                            value_620 = (value_619._fields[1].get() if value_619._addressed & (1 << 1) else value_619._fields[1])
                                                                                                                            local_t2p_l11819_50ca1f0397_620 = value_620
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        value_622 = local_t2p_l11819_50ca1f0397_620
                                                                                                                        value_623 = value_622 == 0.0
                                                                                                                        if value_623:
                                                                                                                            value_624 = "0"
                                                                                                                        else:
                                                                                                                            value_625 = local_t2p_l11819_50ca1f0397_620
                                                                                                                            value_626 = _roots.keep(_t2p_float_text(value_625, 64, "Decimal"))
                                                                                                                            value_624 = value_626
                                                                                                                        value_627 = _roots.keep(value_624)
                                                                                                                    value_628 = value_617 + value_627
                                                                                                                    value_629 = value_628 + ",\"types\":"
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        try:
                                                                                                                            value_630 = local_t2p_l11810_2cdfa60fbd_331.get()
                                                                                                                            if value_630 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_631 = value_630.get()
                                                                                                                            value_632 = (value_631._fields[2].get() if value_631._addressed & (1 << 2) else value_631._fields[2])
                                                                                                                            local_t2p_l11820_884d457d3c_632 = value_632
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        value_634 = local_t2p_l11820_884d457d3c_632
                                                                                                                        value_635 = value_634 == 0.0
                                                                                                                        if value_635:
                                                                                                                            value_636 = "0"
                                                                                                                        else:
                                                                                                                            value_637 = local_t2p_l11820_884d457d3c_632
                                                                                                                            value_638 = _roots.keep(_t2p_float_text(value_637, 64, "Decimal"))
                                                                                                                            value_636 = value_638
                                                                                                                        value_639 = _roots.keep(value_636)
                                                                                                                    value_640 = value_629 + value_639
                                                                                                                    value_641 = value_640 + "}"
                                                                                                                    value_642 = value_556 + value_641
                                                                                                                    local_t2p_l11815_404f463290_519 = value_642
                                                                                                            except _Continue:
                                                                                                                pass
                                                                                                            except _Break:
                                                                                                                break
                                                                                                            try:
                                                                                                                try:
                                                                                                                    value_643 = local_t2p_l11816_ee5cdd3659_520
                                                                                                                    value_644 = value_643 + 1.0
                                                                                                                    local_t2p_l11816_ee5cdd3659_520 = value_644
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
                                                                                                    value_645 = None
                                                                                                    try:
                                                                                                        value_647 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                                        if value_647 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_648 = value_647.get()
                                                                                                        value_646 = value_648
                                                                                                    except PortableFault as value_649:
                                                                                                        value_645 = value_649
                                                                                                        value_646 = None
                                                                                                    value_650 = local_t2p_l11810_2cdfa60fbd_331.get()
                                                                                                    if value_645 is not None:
                                                                                                        raise value_645
                                                                                                    value_646._cell(0).value = value_650
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                try:
                                                                                                    value_651 = None
                                                                                                    try:
                                                                                                        value_653 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                                        if value_653 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_654 = value_653.get()
                                                                                                        value_652 = value_654
                                                                                                    except PortableFault as value_655:
                                                                                                        value_651 = value_655
                                                                                                        value_652 = None
                                                                                                    value_656 = local_t2p_l11807_a1b672772d_323
                                                                                                    if value_651 is not None:
                                                                                                        raise value_651
                                                                                                    value_652._cell(2).value = value_656
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                try:
                                                                                                    value_657 = None
                                                                                                    try:
                                                                                                        value_659 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                                        if value_659 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_660 = value_659.get()
                                                                                                        value_658 = value_660
                                                                                                    except PortableFault as value_661:
                                                                                                        value_657 = value_661
                                                                                                        value_658 = None
                                                                                                    value_662 = local_t2p_l11815_404f463290_519
                                                                                                    if value_657 is not None:
                                                                                                        raise value_657
                                                                                                    value_658._cell(1).value = value_662
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                try:
                                                                                                    value_663 = None
                                                                                                    try:
                                                                                                        value_665 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                                        if value_665 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_666 = value_665.get()
                                                                                                        value_664 = value_666
                                                                                                    except PortableFault as value_667:
                                                                                                        value_663 = value_667
                                                                                                        value_664 = None
                                                                                                    if value_663 is not None:
                                                                                                        raise value_663
                                                                                                    value_664._cell(3).value = True
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_519()
                                                                                        else:
                                                                                            pass
                                                                                    with _roots.heap.statement_context:
                                                                                        value_668 = local_t2p_l11797_6d095153a3_196
                                                                                        value_669 = not (value_668)
                                                                                        if value_669:
                                                                                            def value_670():
                                                                                                nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11798_ad1a3a7123_201, local_t2p_l11802_d3bbd5617b_241, local_t2p_l11805_0d92c427dc_314, local_t2p_l11806_cd43e1ee92_315, local_t2p_l11807_a1b672772d_323, local_t2p_l11808_1fc486353a_324
                                                                                                try:
                                                                                                    value_671 = local_t2p_l11788_25b8a3800d_22
                                                                                                    value_672 = value_671 + ","
                                                                                                    local_t2p_l11788_25b8a3800d_22 = value_672
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_670()
                                                                                        else:
                                                                                            pass
                                                                                    try:
                                                                                        local_t2p_l11797_6d095153a3_196 = False
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    try:
                                                                                        value_673 = local_t2p_l11788_25b8a3800d_22
                                                                                        value_674 = local_t2p_l11804_0ce4db6789_278.get()
                                                                                        if value_674 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_675 = value_674.get()
                                                                                        value_676 = (value_675._fields[1].get() if value_675._addressed & (1 << 1) else value_675._fields[1])
                                                                                        value_677 = value_673 + value_676
                                                                                        local_t2p_l11788_25b8a3800d_22 = value_677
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
                                                                                    value_678 = local_t2p_l11806_cd43e1ee92_315
                                                                                    value_679 = value_678 + 1.0
                                                                                    local_t2p_l11806_cd43e1ee92_315 = value_679
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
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
                                                                value_680 = local_t2p_l11802_d3bbd5617b_241
                                                                value_681 = value_680 + 1.0
                                                                local_t2p_l11802_d3bbd5617b_241 = value_681
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_241()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_682 = local_t2p_l11798_ad1a3a7123_201
                                        value_683 = value_682 + 1.0
                                        local_t2p_l11798_ad1a3a7123_201 = value_683
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11821_dcc2b3b1ee_683 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_685 = local_t2p_l11821_dcc2b3b1ee_683
                            value_686 = local_t2p_l11785_7e6f81bfa4_6.get()
                            if value_686 is None:
                                raise PortableFault(1, None)
                            value_687 = value_686.get()
                            value_688 = len(value_687.cells)
                            value_689 = int(value_688) & ((1 << 64) - 1)
                            value_690 = float(value_689)
                            value_691 = value_685 < value_690
                            value_692 = value_691
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_692:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_693 = local_t2p_l11785_7e6f81bfa4_6.get()
                                    if value_693 is None:
                                        raise PortableFault(1, None)
                                    value_694 = value_693.get()
                                    value_695 = local_t2p_l11821_dcc2b3b1ee_683
                                    value_696 = value_695
                                    if math.isnan(value_696):
                                        value_696 = 0
                                    elif math.isinf(value_696):
                                        value_696 = ((1 << 64) - 1) if value_696 > 0 else 0
                                    else:
                                        value_696 = int(value_696)
                                    value_697 = int(value_696) & ((1 << 64) - 1)
                                    if value_697 < 0 or value_697 >= len(value_694.cells):
                                        raise PortableFault(1, None)
                                    value_698 = value_694.cells[value_697].get()
                                    local_t2p_l11822_f7ea99b7c9_698 = _roots.bind(_Cell(value_698))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_700 = local_t2p_l11822_f7ea99b7c9_698.get()
                                    if value_700 is None:
                                        raise PortableFault(1, None)
                                    value_701 = value_700.get()
                                    value_702 = (value_701._fields[1].get() if value_701._addressed & (1 << 1) else value_701._fields[1])
                                    local_t2p_l11823_0d91ea644b_702 = value_702
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_704 = local_t2p_l11823_0d91ea644b_702
                                    if 1024.0 == 0.0:
                                        value_705 = float('nan')
                                    else:
                                        try:
                                            value_705 = math.fmod(value_704, 1024.0)
                                        except ValueError:
                                            value_705 = float('nan')
                                    local_t2p_l11824_43678e99ac_705 = value_705
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_707 = local_t2p_l11823_0d91ea644b_702
                                    value_708 = local_t2p_l11824_43678e99ac_705
                                    value_709 = value_707 - value_708
                                    if 1024.0 == 0.0:
                                        value_710 = float('nan') if value_709 == 0.0 or math.isnan(value_709) else math.copysign(float('inf'), value_709 * math.copysign(1.0, 1024.0))
                                    else:
                                        value_710 = value_709 / 1024.0
                                    if 1024.0 == 0.0:
                                        value_711 = float('nan')
                                    else:
                                        try:
                                            value_711 = math.fmod(value_710, 1024.0)
                                        except ValueError:
                                            value_711 = float('nan')
                                    local_t2p_l11825_16d43dc705_711 = value_711
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_713 = local_t2p_l11823_0d91ea644b_702
                                    value_714 = local_t2p_l11824_43678e99ac_705
                                    value_715 = value_713 - value_714
                                    value_716 = local_t2p_l11825_16d43dc705_711
                                    value_717 = value_716 * 1024.0
                                    value_718 = value_715 - value_717
                                    if 1048576.0 == 0.0:
                                        value_719 = float('nan') if value_718 == 0.0 or math.isnan(value_718) else math.copysign(float('inf'), value_718 * math.copysign(1.0, 1048576.0))
                                    else:
                                        value_719 = value_718 / 1048576.0
                                    local_t2p_l11826_69de6043b1_719 = value_719
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l11827_5af7c70e72_720 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_722 = local_t2p_l11827_5af7c70e72_720
                                                value_723 = local_t2p_l11822_f7ea99b7c9_698.get()
                                                if value_723 is None:
                                                    raise PortableFault(1, None)
                                                value_724 = value_723.get()
                                                value_725 = (value_724._fields[2].get() if value_724._addressed & (1 << 2) else value_724._fields[2])
                                                if value_725 is None:
                                                    raise PortableFault(1, None)
                                                value_726 = value_725.get()
                                                value_727 = len(value_726.cells)
                                                value_728 = int(value_727) & ((1 << 64) - 1)
                                                value_729 = float(value_728)
                                                value_730 = value_722 < value_729
                                                value_731 = value_730
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_731:
                                                break
                                            try:
                                                def value_732():
                                                    nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11821_dcc2b3b1ee_683, local_t2p_l11823_0d91ea644b_702, local_t2p_l11824_43678e99ac_705, local_t2p_l11825_16d43dc705_711, local_t2p_l11826_69de6043b1_719, local_t2p_l11827_5af7c70e72_720
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_733 = local_t2p_l11822_f7ea99b7c9_698.get()
                                                            if value_733 is None:
                                                                raise PortableFault(1, None)
                                                            value_734 = value_733.get()
                                                            value_735 = (value_734._fields[2].get() if value_734._addressed & (1 << 2) else value_734._fields[2])
                                                            if value_735 is None:
                                                                raise PortableFault(1, None)
                                                            value_736 = value_735.get()
                                                            value_737 = local_t2p_l11827_5af7c70e72_720
                                                            value_738 = value_737
                                                            if math.isnan(value_738):
                                                                value_738 = 0
                                                            elif math.isinf(value_738):
                                                                value_738 = ((1 << 64) - 1) if value_738 > 0 else 0
                                                            else:
                                                                value_738 = int(value_738)
                                                            value_739 = int(value_738) & ((1 << 64) - 1)
                                                            if value_739 < 0 or value_739 >= len(value_736.cells):
                                                                raise PortableFault(1, None)
                                                            value_740 = value_736.cells[value_739].get()
                                                            local_t2p_l11828_a7cd07409f_740 = value_740
                                                            _roots.scopes[-1].append(local_t2p_l11828_a7cd07409f_740)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_742 = local_t2p_l11797_6d095153a3_196
                                                            value_743 = not (value_742)
                                                            if value_743:
                                                                try:
                                                                    value_744 = local_t2p_l11788_25b8a3800d_22
                                                                    value_745 = value_744 + ","
                                                                    local_t2p_l11788_25b8a3800d_22 = value_745
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                        try:
                                                            local_t2p_l11797_6d095153a3_196 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_746 = local_t2p_l11788_25b8a3800d_22
                                                            value_747 = value_746 + "{"
                                                            local_t2p_l11788_25b8a3800d_22 = value_747
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_748 = local_t2p_l11822_f7ea99b7c9_698.get()
                                                            _stmt_stack[-1].append(value_748)
                                                            if value_748 is None:
                                                                raise PortableFault(1, None)
                                                            value_749 = value_748.get()
                                                            _stmt_stack[-1].append(value_749)
                                                            value_750 = (value_749._fields[0].get() if value_749._addressed & (1 << 0) else value_749._fields[0])
                                                            value_751 = value_750 != ""
                                                            if value_751:
                                                                with _roots.heap.statement_context:
                                                                    value_752 = local_t2p_l11788_25b8a3800d_22
                                                                    value_753 = local_t2p_l11822_f7ea99b7c9_698.get()
                                                                    _stmt_stack[-1].append(value_753)
                                                                    if value_753 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_754 = value_753.get()
                                                                    _stmt_stack[-1].append(value_754)
                                                                    value_755 = (value_754._fields[0].get() if value_754._addressed & (1 << 0) else value_754._fields[0])
                                                                    value_756 = _Cell(value_755)
                                                                    _stmt_stack[-1].append(value_756)
                                                                    value_757 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_756)
                                                                    value_758 = "\"pseudo\":" + value_757
                                                                    value_759 = value_758 + ","
                                                                    value_760 = value_752 + value_759
                                                                    local_t2p_l11788_25b8a3800d_22 = value_760
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_761 = local_t2p_l11788_25b8a3800d_22
                                                            value_762 = local_t2p_l11828_a7cd07409f_740
                                                            if value_762 is None:
                                                                raise PortableFault(1, None)
                                                            value_763 = value_762.get()
                                                            _stmt_stack[-1].append(value_763)
                                                            value_764 = (value_763._fields[0].get() if value_763._addressed & (1 << 0) else value_763._fields[0])
                                                            value_765 = _Cell(value_764)
                                                            _stmt_stack[-1].append(value_765)
                                                            value_766 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_765)
                                                            value_767 = "\"name\":" + value_766
                                                            value_768 = value_767 + ",\"value\":"
                                                            value_769 = local_t2p_l11828_a7cd07409f_740
                                                            if value_769 is None:
                                                                raise PortableFault(1, None)
                                                            value_770 = value_769.get()
                                                            _stmt_stack[-1].append(value_770)
                                                            value_771 = (value_770._fields[1].get() if value_770._addressed & (1 << 1) else value_770._fields[1])
                                                            value_772 = _Cell(value_771)
                                                            _stmt_stack[-1].append(value_772)
                                                            value_773 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_772)
                                                            value_774 = value_768 + value_773
                                                            value_775 = value_774 + ",\"important\":"
                                                            value_776 = local_t2p_l11828_a7cd07409f_740
                                                            if value_776 is None:
                                                                raise PortableFault(1, None)
                                                            value_777 = value_776.get()
                                                            _stmt_stack[-1].append(value_777)
                                                            value_778 = (value_777._fields[2].get() if value_777._addressed & (1 << 2) else value_777._fields[2])
                                                            if value_778:
                                                                value_779 = "true"
                                                            else:
                                                                value_779 = "false"
                                                            value_780 = value_775 + value_779
                                                            value_781 = value_780 + ",\"ids\":"
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_782 = local_t2p_l11826_69de6043b1_719
                                                                    local_t2p_l11829_41fe2a97b8_782 = value_782
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_784 = local_t2p_l11829_41fe2a97b8_782
                                                                value_785 = value_784 == 0.0
                                                                if value_785:
                                                                    value_786 = "0"
                                                                else:
                                                                    value_787 = local_t2p_l11829_41fe2a97b8_782
                                                                    value_788 = _roots.keep(_t2p_float_text(value_787, 64, "Decimal"))
                                                                    value_786 = value_788
                                                                value_789 = _roots.keep(value_786)
                                                            value_790 = value_781 + value_789
                                                            value_791 = value_790 + ",\"classes\":"
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_792 = local_t2p_l11825_16d43dc705_711
                                                                    local_t2p_l11830_c28a3470c7_792 = value_792
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_794 = local_t2p_l11830_c28a3470c7_792
                                                                value_795 = value_794 == 0.0
                                                                if value_795:
                                                                    value_796 = "0"
                                                                else:
                                                                    value_797 = local_t2p_l11830_c28a3470c7_792
                                                                    value_798 = _roots.keep(_t2p_float_text(value_797, 64, "Decimal"))
                                                                    value_796 = value_798
                                                                value_799 = _roots.keep(value_796)
                                                            value_800 = value_791 + value_799
                                                            value_801 = value_800 + ",\"types\":"
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_802 = local_t2p_l11824_43678e99ac_705
                                                                    local_t2p_l11831_ed913845dc_802 = value_802
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_804 = local_t2p_l11831_ed913845dc_802
                                                                value_805 = value_804 == 0.0
                                                                if value_805:
                                                                    value_806 = "0"
                                                                else:
                                                                    value_807 = local_t2p_l11831_ed913845dc_802
                                                                    value_808 = _roots.keep(_t2p_float_text(value_807, 64, "Decimal"))
                                                                    value_806 = value_808
                                                                value_809 = _roots.keep(value_806)
                                                            value_810 = value_801 + value_809
                                                            value_811 = value_810 + "}"
                                                            value_812 = value_761 + value_811
                                                            local_t2p_l11788_25b8a3800d_22 = value_812
                                                value_732()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_813():
                                                    nonlocal local_t2p_l11788_25b8a3800d_22, local_t2p_l11791_b16f6cc93b_68, local_t2p_l11797_6d095153a3_196, local_t2p_l11821_dcc2b3b1ee_683, local_t2p_l11823_0d91ea644b_702, local_t2p_l11824_43678e99ac_705, local_t2p_l11825_16d43dc705_711, local_t2p_l11826_69de6043b1_719, local_t2p_l11827_5af7c70e72_720
                                                    try:
                                                        value_814 = local_t2p_l11827_5af7c70e72_720
                                                        value_815 = value_814 + 1.0
                                                        local_t2p_l11827_5af7c70e72_720 = value_815
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_813()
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
                                value_816 = local_t2p_l11821_dcc2b3b1ee_683
                                value_817 = value_816 + 1.0
                                local_t2p_l11821_dcc2b3b1ee_683 = value_817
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
                value_818 = local_t2p_l11788_25b8a3800d_22
                value_819 = value_818 + "]}"
                return value_819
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

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_54ad7b8d4f = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_54ad7b8d4f(state, local_t2p_l11832_d134f4ff3a_0):
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_54ad7b8d4f"
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_54ad7b8d4f, unit_39a64f92dd72, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_54ad7b8d4f:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_54ad7b8d4f = True
    with state._heap.frame(state, (local_t2p_l11832_d134f4ff3a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_browser_presentation_ts_active_16_114853d245(state)
                value_3 = not (value_2)
                if value_3:
                    _stmt_stack.append([])
                    try:
                        def value_4():
                            def invoke():
                                return fn_t2p_rt_browser_presentation_ts_t2p_stati_b5c3298665(state)
                            def clone():
                                return value_4()
                            return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_b5c3298665, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_b5c3298665), (state, ))
                        value_5 = _roots.keep(value_4())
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
                value_6 = local_t2p_l11832_d134f4ff3a_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l11833_4c5a570bd7_10 = value_10
                _roots.scopes[-1].append(local_t2p_l11833_4c5a570bd7_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("TAGC_FRAME_FULL")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l11834_7624d3993c_13 = value_13
                _roots.scopes[-1].append(local_t2p_l11834_7624d3993c_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("TAGC_FRAME_STATS")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l11835_2259c0cb25_16 = value_16
                _roots.scopes[-1].append(local_t2p_l11835_2259c0cb25_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("TAGC_DOCUMENT_CLICKS")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_18)
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                value_22 = value_21 == "1"
                local_t2p_l11836_82a8b62c62_22 = value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = _Vector([], 0)
                        local_t2p_l11837_fd74c3e8a6_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l11837_fd74c3e8a6_24)
                    value_27 = value_26
                local_t2p_l11838_a06cf1275e_27 = _roots.bind(_Cell(value_27))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_29 = _Vector([], 0)
                        local_t2p_l11839_28bb95638c_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l11839_28bb95638c_29)
                    value_32 = value_31
                local_t2p_l11840_47cee122d0_32 = _roots.bind(_Cell(value_32))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l11833_4c5a570bd7_10
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f(state, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l11841_0c78d68a6c_36 = value_36
                _roots.scopes[-1].append(local_t2p_l11841_0c78d68a6c_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = -(1.0)
                local_t2p_l11842_22c7f314b9_38 = _roots.bind(_Cell(value_38))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_40 = -(2.0)
                local_t2p_l11843_93db04bbcf_40 = _roots.bind(_Cell(value_40))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_42 = -(1.0)
                local_t2p_l11844_9ae4144841_42 = _roots.bind(_Cell(value_42))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_44 = -(1.0)
                local_t2p_l11845_c55f87bf67_44 = _roots.bind(_Cell(value_44))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_46 = _Vector([], 0)
                        local_t2p_l11846_8b78b78a6f_46 = _roots.bind(_Cell(value_46))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l11846_8b78b78a6f_46)
                    value_49 = value_48
                local_t2p_l11847_a35d2c698e_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l11832_d134f4ff3a_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11833_4c5a570bd7_10
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11834_7624d3993c_13
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11835_2259c0cb25_16
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l11836_82a8b62c62_22
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _roots.keep(local_t2p_l11838_a06cf1275e_27)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _roots.keep(local_t2p_l11840_47cee122d0_32)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l11841_0c78d68a6c_36
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _roots.keep(local_t2p_l11842_22c7f314b9_38)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _roots.keep(local_t2p_l11843_93db04bbcf_40)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _roots.keep(local_t2p_l11844_9ae4144841_42)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _roots.keep(local_t2p_l11845_c55f87bf67_44)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _roots.keep(local_t2p_l11847_a35d2c698e_49)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                def value_77(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12):
                    def invoke():
                        return fn_t2p_rt_browser_presentation_ts_t2p_stati_66aeaea7bf(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12)
                    def clone():
                        value_78 = capture0.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture1.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture2.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture3.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture4.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture5.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture6.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture7.get()
                        value_93 = value_92.clone() if value_92 is not None else None
                        value_94 = _Cell(value_93)
                        value_95 = capture8.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture9.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture10.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture11.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture12.get()
                        value_104 = _Cell(value_103)
                        return value_77(value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_94, value_96, value_98, value_100, value_102, value_104)
                    return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_66aeaea7bf, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_66aeaea7bf), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12,))
                value_105 = _roots.keep(value_77(value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76))
                _roots.operands[0].append(value_105)
                return value_105
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_presentation_ts_jsBrowser_39832b6163(state, local_t2p_l11848_b897daf117_0) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_39832b6163"
    with state._heap.frame(state, (local_t2p_l11848_b897daf117_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l11848_b897daf117_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_presentation_ts_jsBrowser_54ad7b8d4f(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l11849_1542368072_4 = value_4
                _roots.scopes[-1].append(local_t2p_l11849_1542368072_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l11849_1542368072_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_presentation_ts_t2p_stati_b5c3298665(state) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_b5c3298665"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_stati_e46d71908b(state, local_t2p_l11850_2ca9b359b7_0, local_t2p_l11851_7a647a88e0_1, local_t2p_l11852_9034705657_2, local_t2p_l11853_2cad2db588_3, local_t2p_l11854_021ff784ab_4, local_t2p_l11855_fe588bbd2a_5, local_t2p_l11856_1c4d916d2a_6) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_e46d71908b"
    with state._heap.frame(state, (local_t2p_l11850_2ca9b359b7_0, local_t2p_l11851_7a647a88e0_1, local_t2p_l11852_9034705657_2, local_t2p_l11853_2cad2db588_3, local_t2p_l11854_021ff784ab_4, local_t2p_l11855_fe588bbd2a_5, local_t2p_l11856_1c4d916d2a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11850_2ca9b359b7_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11856_1c4d916d2a_6.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l11855_fe588bbd2a_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11851_7a647a88e0_1.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l11853_2cad2db588_3.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l11854_021ff784ab_4.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l11852_9034705657_2.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11856_1c4d916d2a_6.get()
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26].get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_browser_presentation_ts_renderNod_e7456bc1eb(state, value_9, value_11, value_13, value_16, value_18, value_20, value_28)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_66aeaea7bf = False
def fn_t2p_rt_browser_presentation_ts_t2p_stati_66aeaea7bf(state, local_t2p_l11857_908c3fc4d6_0, local_t2p_l11858_8ab75dfc13_1, local_t2p_l11859_07e76abb94_2, local_t2p_l11860_9db8fcbb00_3, local_t2p_l11861_c5c6468590_4, local_t2p_l11862_2dab1c7c75_5, local_t2p_l11863_6811891736_6, local_t2p_l11864_a00b655ee3_7, local_t2p_l11865_de247496de_8, local_t2p_l11866_aea5511f25_9, local_t2p_l11867_26611e205b_10, local_t2p_l11868_3733262958_11, local_t2p_l11869_881735ef23_12) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_66aeaea7bf"
    global _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_66aeaea7bf, unit_39a64f92dd72, unit_3aedb8bf3be5, unit_978244ecfe9e, unit_a3f5c78ce292, unit_afafec92a2a5, unit_bc6bfd611a40, unit_be57b8cdc201, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_66aeaea7bf:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_66aeaea7bf = True
    with state._heap.frame(state, (local_t2p_l11857_908c3fc4d6_0, local_t2p_l11858_8ab75dfc13_1, local_t2p_l11859_07e76abb94_2, local_t2p_l11860_9db8fcbb00_3, local_t2p_l11861_c5c6468590_4, local_t2p_l11862_2dab1c7c75_5, local_t2p_l11863_6811891736_6, local_t2p_l11864_a00b655ee3_7, local_t2p_l11865_de247496de_8, local_t2p_l11866_aea5511f25_9, local_t2p_l11867_26611e205b_10, local_t2p_l11868_3733262958_11, local_t2p_l11869_881735ef23_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l11857_908c3fc4d6_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                value_19 = value_18 > 0.0
                if value_19:
                    value_21 = local_t2p_l11857_908c3fc4d6_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                    value_20 = value_25
                else:
                    value_26 = state.global_t2p_rt_browser_presentation_ts_windowWid_5298829126.get()
                    value_20 = value_26
                local_t2p_l11870_a2ee4cfb30_26 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l11857_908c3fc4d6_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[6].get() if value_31._addressed & (1 << 6) else value_31._fields[6])
                value_33 = value_32 > 0.0
                if value_33:
                    value_35 = local_t2p_l11857_908c3fc4d6_0.get()
                    _stmt_stack[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
                    value_34 = value_39
                else:
                    value_40 = state.global_t2p_rt_browser_presentation_ts_windowHei_5e20ebc55f.get()
                    value_34 = value_40
                local_t2p_l11871_4e5845c15a_40 = value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l11857_908c3fc4d6_0.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[10].get() if value_43._addressed & (1 << 10) else value_43._fields[10])
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                if value_46:
                    value_48 = local_t2p_l11857_908c3fc4d6_0.get()
                    _stmt_stack[-1].append(value_48)
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    _stmt_stack[-1].append(value_49)
                    value_50 = (value_49._fields[10].get() if value_49._addressed & (1 << 10) else value_49._fields[10])
                    _stmt_stack[-1].append(value_50)
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                    value_47 = value_52
                else:
                    value_53 = -(1.0)
                    value_47 = value_53
                local_t2p_l11872_63fcc6ba71_53 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_55 = -(1.0)
                        value_56 = local_t2p_l11872_63fcc6ba71_53
                        value_57 = -(1.0)
                        value_58 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorObser_57451bbd36(True, value_55, value_56, False, value_57)
                        local_t2p_l11873_9b854b9bf7_58 = _roots.bind(_Cell(value_58))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l11873_9b854b9bf7_58)
                    value_61 = value_60
                local_t2p_l11874_44e0b496eb_61 = value_61
                _roots.scopes[-1].append(local_t2p_l11874_44e0b496eb_61)
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l11859_07e76abb94_2.get()
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                value_66 = value_65 == "1"
                value_67 = value_66
                if not value_66:
                    value_68 = local_t2p_l11862_2dab1c7c75_5.get()
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69.get()
                    value_71 = len(value_70.cells)
                    value_72 = int(value_71) & ((1 << 64) - 1)
                    value_73 = float(value_72)
                    value_74 = local_t2p_l11858_8ab75dfc13_1.get()
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76.get()
                    value_78 = len(value_77.cells)
                    value_79 = int(value_78) & ((1 << 64) - 1)
                    value_80 = float(value_79)
                    value_81 = value_73 > value_80
                    value_67 = value_81
                local_t2p_l11875_e94853f45c_81 = value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l11863_6811891736_6.get()
                _stmt_stack[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _stmt_stack[-1].append(value_84)
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                _stmt_stack[-1].append(value_85)
                value_86 = len(value_85.cells)
                value_87 = int(value_86) & ((1 << 64) - 1)
                value_88 = float(value_87)
                value_89 = local_t2p_l11857_908c3fc4d6_0.get()
                _stmt_stack[-1].append(value_89)
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _stmt_stack[-1].append(value_90)
                value_91 = (value_90._fields[12].get() if value_90._addressed & (1 << 12) else value_90._fields[12])
                _stmt_stack[-1].append(value_91)
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91.get()
                _stmt_stack[-1].append(value_92)
                value_93 = len(value_92.cells)
                value_94 = int(value_93) & ((1 << 64) - 1)
                value_95 = float(value_94)
                value_96 = value_88 != value_95
                value_97 = value_96
                if not value_96:
                    value_98 = local_t2p_l11867_26611e205b_10.get()
                    _stmt_stack[-1].append(value_98)
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98.get()
                    value_100 = local_t2p_l11870_a2ee4cfb30_26
                    value_101 = value_99 != value_100
                    value_97 = value_101
                value_102 = value_97
                if not value_97:
                    value_103 = local_t2p_l11868_3733262958_11.get()
                    _stmt_stack[-1].append(value_103)
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103.get()
                    value_105 = local_t2p_l11871_4e5845c15a_40
                    value_106 = value_104 != value_105
                    value_102 = value_106
                local_t2p_l11876_ebf669575d_106 = value_102
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l11877_a83d817c4c_107 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_109 = local_t2p_l11877_a83d817c4c_107
                            value_110 = local_t2p_l11857_908c3fc4d6_0.get()
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110.get()
                            value_112 = (value_111._fields[12].get() if value_111._addressed & (1 << 12) else value_111._fields[12])
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            value_114 = len(value_113.cells)
                            value_115 = int(value_114) & ((1 << 64) - 1)
                            value_116 = float(value_115)
                            value_117 = value_109 < value_116
                            value_118 = value_117
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_118:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_119 = local_t2p_l11857_908c3fc4d6_0.get()
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    value_121 = (value_120._fields[12].get() if value_120._addressed & (1 << 12) else value_120._fields[12])
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    value_123 = local_t2p_l11877_a83d817c4c_107
                                    value_124 = value_123
                                    if math.isnan(value_124):
                                        value_124 = 0
                                    elif math.isinf(value_124):
                                        value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                                    else:
                                        value_124 = int(value_124)
                                    value_125 = int(value_124) & ((1 << 64) - 1)
                                    if value_125 < 0 or value_125 >= len(value_122.cells):
                                        raise PortableFault(1, None)
                                    value_126 = value_122.cells[value_125].get()
                                    local_t2p_l11878_b4a94c6f4d_126 = value_126
                                    _roots.scopes[-1].append(local_t2p_l11878_b4a94c6f4d_126)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_128 = local_t2p_l11878_b4a94c6f4d_126
                                    if value_128 is None:
                                        raise PortableFault(1, None)
                                    value_129 = value_128.get()
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = (value_129._fields[4].get() if value_129._addressed & (1 << 4) else value_129._fields[4])
                                    _stmt_stack[-1].append(value_130)
                                    if value_130 is None:
                                        raise PortableFault(1, None)
                                    value_131 = value_130.invoke()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_132 = local_t2p_l11877_a83d817c4c_107
                                    value_133 = local_t2p_l11863_6811891736_6.get()
                                    _stmt_stack[-1].append(value_133)
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.get()
                                    _stmt_stack[-1].append(value_134)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = len(value_135.cells)
                                    value_137 = int(value_136) & ((1 << 64) - 1)
                                    value_138 = float(value_137)
                                    value_139 = value_132 >= value_138
                                    value_140 = value_139
                                    if not value_139:
                                        value_141 = local_t2p_l11863_6811891736_6.get()
                                        _stmt_stack[-1].append(value_141)
                                        if value_141 is None:
                                            raise PortableFault(1, None)
                                        value_142 = value_141.get()
                                        _stmt_stack[-1].append(value_142)
                                        if value_142 is None:
                                            raise PortableFault(1, None)
                                        value_143 = value_142.get()
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = local_t2p_l11877_a83d817c4c_107
                                        value_145 = value_144
                                        if math.isnan(value_145):
                                            value_145 = 0
                                        elif math.isinf(value_145):
                                            value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                                        else:
                                            value_145 = int(value_145)
                                        value_146 = int(value_145) & ((1 << 64) - 1)
                                        if value_146 < 0 or value_146 >= len(value_143.cells):
                                            raise PortableFault(1, None)
                                        value_147 = value_143.cells[value_146].get()
                                        _stmt_stack[-1].append(value_147)
                                        if value_147 is None:
                                            raise PortableFault(1, None)
                                        value_148 = value_147.get()
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = local_t2p_l11878_b4a94c6f4d_126
                                        if value_150 is None:
                                            raise PortableFault(1, None)
                                        value_151 = value_150.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = (value_151._fields[1].get() if value_151._addressed & (1 << 1) else value_151._fields[1])
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _reference_identity(value_149) != _reference_identity(value_152)
                                        value_140 = value_153
                                    if value_140:
                                        def value_154():
                                            nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11877_a83d817c4c_107
                                            try:
                                                local_t2p_l11876_ebf669575d_106 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_154()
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
                                    value_155 = local_t2p_l11863_6811891736_6.get()
                                    if value_155 is None:
                                        raise PortableFault(1, None)
                                    value_156 = value_155.get()
                                    if value_156 is None:
                                        raise PortableFault(1, None)
                                    value_157 = value_156.get()
                                    value_158 = local_t2p_l11877_a83d817c4c_107
                                    value_159 = value_158
                                    if math.isnan(value_159):
                                        value_159 = 0
                                    elif math.isinf(value_159):
                                        value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                    else:
                                        value_159 = int(value_159)
                                    value_160 = int(value_159) & ((1 << 64) - 1)
                                    if value_160 < 0 or value_160 >= len(value_157.cells):
                                        raise PortableFault(1, None)
                                    value_161 = value_157.cells[value_160].get()
                                    local_t2p_l11879_0d51de9a2f_161 = value_161
                                    _roots.scopes[-1].append(local_t2p_l11879_0d51de9a2f_161)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_163 = local_t2p_l11879_0d51de9a2f_161
                                    if value_163 is None:
                                        raise PortableFault(1, None)
                                    value_164 = value_163.get()
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = (value_164._fields[1].get() if value_164._addressed & (1 << 1) else value_164._fields[1])
                                    value_166 = local_t2p_l11878_b4a94c6f4d_126
                                    if value_166 is None:
                                        raise PortableFault(1, None)
                                    value_167 = value_166.get()
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = (value_167._fields[2].get() if value_167._addressed & (1 << 2) else value_167._fields[2])
                                    _stmt_stack[-1].append(value_168)
                                    if value_168 is None:
                                        raise PortableFault(1, None)
                                    value_169 = value_168.get()
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = (value_169._fields[0].get() if value_169._addressed & (1 << 0) else value_169._fields[0])
                                    value_171 = value_165 != value_170
                                    value_172 = value_171
                                    if not value_171:
                                        value_173 = local_t2p_l11879_0d51de9a2f_161
                                        if value_173 is None:
                                            raise PortableFault(1, None)
                                        value_174 = value_173.get()
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = (value_174._fields[2].get() if value_174._addressed & (1 << 2) else value_174._fields[2])
                                        value_176 = local_t2p_l11878_b4a94c6f4d_126
                                        if value_176 is None:
                                            raise PortableFault(1, None)
                                        value_177 = value_176.get()
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = (value_177._fields[2].get() if value_177._addressed & (1 << 2) else value_177._fields[2])
                                        _stmt_stack[-1].append(value_178)
                                        if value_178 is None:
                                            raise PortableFault(1, None)
                                        value_179 = value_178.get()
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = (value_179._fields[1].get() if value_179._addressed & (1 << 1) else value_179._fields[1])
                                        value_181 = value_175 != value_180
                                        value_172 = value_181
                                    if value_172:
                                        def value_182():
                                            nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11877_a83d817c4c_107
                                            try:
                                                local_t2p_l11876_ebf669575d_106 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_182()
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
                                value_183 = local_t2p_l11877_a83d817c4c_107
                                value_184 = value_183 + 1.0
                                local_t2p_l11877_a83d817c4c_107 = value_184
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
                value_185 = local_t2p_l11876_ebf669575d_106
                if value_185:
                    _stmt_stack.append([])
                    try:
                        value_186 = local_t2p_l11863_6811891736_6.get()
                        _stmt_stack[-1].append(value_186)
                        with _roots.heap.scope_context:
                            try:
                                value_187 = _Vector([], 0)
                                local_t2p_l11880_598818fdf9_187 = _roots.bind(_Cell(value_187))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_189 = _roots.keep(local_t2p_l11880_598818fdf9_187)
                            value_190 = value_189
                        if value_186 is None:
                            raise PortableFault(1, None)
                        value_186.value = value_190
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l11875_e94853f45c_81 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l11881_85dd90746a_190 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_192 = local_t2p_l11881_85dd90746a_190
                                    value_193 = local_t2p_l11857_908c3fc4d6_0.get()
                                    if value_193 is None:
                                        raise PortableFault(1, None)
                                    value_194 = value_193.get()
                                    value_195 = (value_194._fields[12].get() if value_194._addressed & (1 << 12) else value_194._fields[12])
                                    if value_195 is None:
                                        raise PortableFault(1, None)
                                    value_196 = value_195.get()
                                    value_197 = len(value_196.cells)
                                    value_198 = int(value_197) & ((1 << 64) - 1)
                                    value_199 = float(value_198)
                                    value_200 = value_192 < value_199
                                    value_201 = value_200
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_201:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_202 = local_t2p_l11857_908c3fc4d6_0.get()
                                            if value_202 is None:
                                                raise PortableFault(1, None)
                                            value_203 = value_202.get()
                                            value_204 = (value_203._fields[12].get() if value_203._addressed & (1 << 12) else value_203._fields[12])
                                            if value_204 is None:
                                                raise PortableFault(1, None)
                                            value_205 = value_204.get()
                                            value_206 = local_t2p_l11881_85dd90746a_190
                                            value_207 = value_206
                                            if math.isnan(value_207):
                                                value_207 = 0
                                            elif math.isinf(value_207):
                                                value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                                            else:
                                                value_207 = int(value_207)
                                            value_208 = int(value_207) & ((1 << 64) - 1)
                                            if value_208 < 0 or value_208 >= len(value_205.cells):
                                                raise PortableFault(1, None)
                                            value_209 = value_205.cells[value_208].get()
                                            local_t2p_l11882_66b9181915_209 = _roots.bind(_Cell(value_209))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_211():
                                                nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11881_85dd90746a_190
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_212 = _Vector([], 0)
                                                        local_t2p_l11883_1107dd76a9_212 = _roots.bind(_Cell(value_212))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_214 = _roots.keep(local_t2p_l11883_1107dd76a9_212)
                                                    value_215 = value_214
                                                return value_215
                                            value_216 = _roots.keep(value_211())
                                            local_t2p_l11884_940f274415_216 = _roots.bind(_Cell(value_216))
                                        with _roots.heap.statement_context:
                                            def value_218():
                                                nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11881_85dd90746a_190
                                                try:
                                                    local_t2p_l11885_db230eb6c7_218 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_220 = local_t2p_l11885_db230eb6c7_218
                                                            value_221 = local_t2p_l11882_66b9181915_209.get()
                                                            if value_221 is None:
                                                                raise PortableFault(1, None)
                                                            value_222 = value_221.get()
                                                            value_223 = (value_222._fields[1].get() if value_222._addressed & (1 << 1) else value_222._fields[1])
                                                            if value_223 is None:
                                                                raise PortableFault(1, None)
                                                            value_224 = value_223.get()
                                                            value_225 = (value_224._fields[1].get() if value_224._addressed & (1 << 1) else value_224._fields[1])
                                                            if value_225 is None:
                                                                raise PortableFault(1, None)
                                                            value_226 = value_225.get()
                                                            value_227 = len(value_226.cells)
                                                            value_228 = int(value_227) & ((1 << 64) - 1)
                                                            value_229 = float(value_228)
                                                            value_230 = value_220 < value_229
                                                            value_231 = value_230
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_231:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_232 = local_t2p_l11884_940f274415_216.get()
                                                                _stmt_stack[-1].append(value_232)
                                                                if value_232 is None:
                                                                    raise PortableFault(1, None)
                                                                value_233 = value_232.get()
                                                                _stmt_stack[-1].append(value_233)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_234 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
                                                                                local_t2p_l11886_06e91e1f17_234 = _roots.bind(_Cell(value_234))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_236 = _roots.keep(local_t2p_l11886_06e91e1f17_234)
                                                                            value_237 = value_236
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_238 = _Vector([], 0)
                                                                                local_t2p_l11887_7e8cb421d5_238 = _roots.bind(_Cell(value_238))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_240 = _roots.keep(local_t2p_l11887_7e8cb421d5_238)
                                                                            value_241 = value_240
                                                                        value_242 = _roots.keep(Type_t2p_rt_browser_presentation_ts_RuleText__ba0ce9df17(value_237, "", "", False, False, False, value_241))
                                                                        local_t2p_l11888_aa08aaba7d_242 = _roots.bind(_Cell(value_242))
                                                                    value_244 = _roots.keep(local_t2p_l11888_aa08aaba7d_242)
                                                                    value_245 = value_244
                                                                value_246 = value_233.capacity
                                                                try:
                                                                    value_233.cells.append(_Cell(value_245))
                                                                    value_247 = len(value_233.cells)
                                                                    value_233.capacity = value_246 if value_247 <= value_246 else max(value_247, max(1, value_246 * 2))
                                                                    if value_233.capacity != value_246:
                                                                        value_233.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_248 = local_t2p_l11885_db230eb6c7_218
                                                                value_249 = value_248 + 1.0
                                                                local_t2p_l11885_db230eb6c7_218 = value_249
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_218()
                                        with _roots.heap.statement_context:
                                            value_250 = local_t2p_l11863_6811891736_6.get()
                                            _stmt_stack[-1].append(value_250)
                                            if value_250 is None:
                                                raise PortableFault(1, None)
                                            value_251 = value_250.get()
                                            _stmt_stack[-1].append(value_251)
                                            if value_251 is None:
                                                raise PortableFault(1, None)
                                            value_252 = value_251.get()
                                            _stmt_stack[-1].append(value_252)
                                            def value_253():
                                                nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11881_85dd90746a_190
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_254 = local_t2p_l11882_66b9181915_209.get()
                                                        if value_254 is None:
                                                            raise PortableFault(1, None)
                                                        value_255 = value_254.get()
                                                        value_256 = (value_255._fields[1].get() if value_255._addressed & (1 << 1) else value_255._fields[1])
                                                        value_257 = local_t2p_l11882_66b9181915_209.get()
                                                        if value_257 is None:
                                                            raise PortableFault(1, None)
                                                        value_258 = value_257.get()
                                                        value_259 = (value_258._fields[2].get() if value_258._addressed & (1 << 2) else value_258._fields[2])
                                                        if value_259 is None:
                                                            raise PortableFault(1, None)
                                                        value_260 = value_259.get()
                                                        value_261 = (value_260._fields[0].get() if value_260._addressed & (1 << 0) else value_260._fields[0])
                                                        value_262 = local_t2p_l11882_66b9181915_209.get()
                                                        if value_262 is None:
                                                            raise PortableFault(1, None)
                                                        value_263 = value_262.get()
                                                        value_264 = (value_263._fields[2].get() if value_263._addressed & (1 << 2) else value_263._fields[2])
                                                        if value_264 is None:
                                                            raise PortableFault(1, None)
                                                        value_265 = value_264.get()
                                                        value_266 = (value_265._fields[1].get() if value_265._addressed & (1 << 1) else value_265._fields[1])
                                                        value_267 = local_t2p_l11884_940f274415_216.get()
                                                        value_268 = Type_t2p_rt_browser_presentation_ts_SheetFram_61e1780a8e(value_256, value_261, value_266, value_267)
                                                        local_t2p_l11889_a9a59b14e4_268 = _roots.bind(_Cell(value_268))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_270 = _roots.keep(local_t2p_l11889_a9a59b14e4_268)
                                                    value_271 = value_270
                                                return value_271
                                            value_272 = _roots.keep(value_253())
                                            value_273 = value_252.capacity
                                            try:
                                                value_252.cells.append(_Cell(value_272))
                                                value_274 = len(value_252.cells)
                                                value_252.capacity = value_273 if value_274 <= value_273 else max(value_274, max(1, value_273 * 2))
                                                if value_252.capacity != value_273:
                                                    value_252.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_275 = local_t2p_l11881_85dd90746a_190
                                        value_276 = value_275 + 1.0
                                        local_t2p_l11881_85dd90746a_190 = value_276
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l11890_97e896a8f9_276 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_278 = local_t2p_l11890_97e896a8f9_276
                            value_279 = local_t2p_l11863_6811891736_6.get()
                            if value_279 is None:
                                raise PortableFault(1, None)
                            value_280 = value_279.get()
                            if value_280 is None:
                                raise PortableFault(1, None)
                            value_281 = value_280.get()
                            value_282 = len(value_281.cells)
                            value_283 = int(value_282) & ((1 << 64) - 1)
                            value_284 = float(value_283)
                            value_285 = value_278 < value_284
                            value_286 = value_285
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_286:
                            break
                        try:
                            try:
                                value_287 = None
                                try:
                                    value_289 = local_t2p_l11863_6811891736_6.get()
                                    if value_289 is None:
                                        raise PortableFault(1, None)
                                    value_290 = value_289.get()
                                    if value_290 is None:
                                        raise PortableFault(1, None)
                                    value_291 = value_290.get()
                                    value_292 = local_t2p_l11890_97e896a8f9_276
                                    value_293 = value_292
                                    if math.isnan(value_293):
                                        value_293 = 0
                                    elif math.isinf(value_293):
                                        value_293 = ((1 << 64) - 1) if value_293 > 0 else 0
                                    else:
                                        value_293 = int(value_293)
                                    value_294 = int(value_293) & ((1 << 64) - 1)
                                    if value_294 < 0 or value_294 >= len(value_291.cells):
                                        raise PortableFault(1, None)
                                    value_295 = value_291.cells[value_294].get()
                                    if value_295 is None:
                                        raise PortableFault(1, None)
                                    value_296 = value_295.get()
                                    value_288 = value_296
                                except PortableFault as value_297:
                                    value_287 = value_297
                                    value_288 = None
                                value_298 = local_t2p_l11857_908c3fc4d6_0.get()
                                if value_298 is None:
                                    raise PortableFault(1, None)
                                value_299 = value_298.get()
                                value_300 = (value_299._fields[12].get() if value_299._addressed & (1 << 12) else value_299._fields[12])
                                if value_300 is None:
                                    raise PortableFault(1, None)
                                value_301 = value_300.get()
                                value_302 = local_t2p_l11890_97e896a8f9_276
                                value_303 = value_302
                                if math.isnan(value_303):
                                    value_303 = 0
                                elif math.isinf(value_303):
                                    value_303 = ((1 << 64) - 1) if value_303 > 0 else 0
                                else:
                                    value_303 = int(value_303)
                                value_304 = int(value_303) & ((1 << 64) - 1)
                                if value_304 < 0 or value_304 >= len(value_301.cells):
                                    raise PortableFault(1, None)
                                value_305 = value_301.cells[value_304].get()
                                if value_305 is None:
                                    raise PortableFault(1, None)
                                value_306 = value_305.get()
                                value_307 = (value_306._fields[2].get() if value_306._addressed & (1 << 2) else value_306._fields[2])
                                if value_307 is None:
                                    raise PortableFault(1, None)
                                value_308 = value_307.get()
                                value_309 = (value_308._fields[0].get() if value_308._addressed & (1 << 0) else value_308._fields[0])
                                if value_287 is not None:
                                    raise value_287
                                value_288._cell(1).value = value_309
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_310 = None
                                try:
                                    value_312 = local_t2p_l11863_6811891736_6.get()
                                    if value_312 is None:
                                        raise PortableFault(1, None)
                                    value_313 = value_312.get()
                                    if value_313 is None:
                                        raise PortableFault(1, None)
                                    value_314 = value_313.get()
                                    value_315 = local_t2p_l11890_97e896a8f9_276
                                    value_316 = value_315
                                    if math.isnan(value_316):
                                        value_316 = 0
                                    elif math.isinf(value_316):
                                        value_316 = ((1 << 64) - 1) if value_316 > 0 else 0
                                    else:
                                        value_316 = int(value_316)
                                    value_317 = int(value_316) & ((1 << 64) - 1)
                                    if value_317 < 0 or value_317 >= len(value_314.cells):
                                        raise PortableFault(1, None)
                                    value_318 = value_314.cells[value_317].get()
                                    if value_318 is None:
                                        raise PortableFault(1, None)
                                    value_319 = value_318.get()
                                    value_311 = value_319
                                except PortableFault as value_320:
                                    value_310 = value_320
                                    value_311 = None
                                value_321 = local_t2p_l11857_908c3fc4d6_0.get()
                                if value_321 is None:
                                    raise PortableFault(1, None)
                                value_322 = value_321.get()
                                value_323 = (value_322._fields[12].get() if value_322._addressed & (1 << 12) else value_322._fields[12])
                                if value_323 is None:
                                    raise PortableFault(1, None)
                                value_324 = value_323.get()
                                value_325 = local_t2p_l11890_97e896a8f9_276
                                value_326 = value_325
                                if math.isnan(value_326):
                                    value_326 = 0
                                elif math.isinf(value_326):
                                    value_326 = ((1 << 64) - 1) if value_326 > 0 else 0
                                else:
                                    value_326 = int(value_326)
                                value_327 = int(value_326) & ((1 << 64) - 1)
                                if value_327 < 0 or value_327 >= len(value_324.cells):
                                    raise PortableFault(1, None)
                                value_328 = value_324.cells[value_327].get()
                                if value_328 is None:
                                    raise PortableFault(1, None)
                                value_329 = value_328.get()
                                value_330 = (value_329._fields[2].get() if value_329._addressed & (1 << 2) else value_329._fields[2])
                                if value_330 is None:
                                    raise PortableFault(1, None)
                                value_331 = value_330.get()
                                value_332 = (value_331._fields[1].get() if value_331._addressed & (1 << 1) else value_331._fields[1])
                                if value_310 is not None:
                                    raise value_310
                                value_311._cell(2).value = value_332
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
                                value_333 = local_t2p_l11890_97e896a8f9_276
                                value_334 = value_333 + 1.0
                                local_t2p_l11890_97e896a8f9_276 = value_334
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
                value_335 = local_t2p_l11857_908c3fc4d6_0.get()
                if value_335 is None:
                    raise PortableFault(1, None)
                value_336 = value_335.get()
                value_337 = (value_336._fields[12].get() if value_336._addressed & (1 << 12) else value_336._fields[12])
                if value_337 is None:
                    raise PortableFault(1, None)
                value_338 = value_337.get()
                value_339 = len(value_338.cells)
                value_340 = int(value_339) & ((1 << 64) - 1)
                value_341 = float(value_340)
                value_342 = value_341 > 0.0
                value_343 = value_342
                if value_342:
                    value_344 = local_t2p_l11857_908c3fc4d6_0.get()
                    if value_344 is None:
                        raise PortableFault(1, None)
                    value_345 = value_344.get()
                    value_346 = (value_345._fields[12].get() if value_345._addressed & (1 << 12) else value_345._fields[12])
                    if value_346 is None:
                        raise PortableFault(1, None)
                    value_347 = value_346.get()
                    value_348 = 0.0
                    if math.isnan(value_348):
                        value_348 = 0
                    elif math.isinf(value_348):
                        value_348 = ((1 << 64) - 1) if value_348 > 0 else 0
                    else:
                        value_348 = int(value_348)
                    value_349 = int(value_348) & ((1 << 64) - 1)
                    if value_349 < 0 or value_349 >= len(value_347.cells):
                        raise PortableFault(1, None)
                    value_350 = value_347.cells[value_349].get()
                    if value_350 is None:
                        raise PortableFault(1, None)
                    value_351 = value_350.get()
                    value_352 = (value_351._fields[2].get() if value_351._addressed & (1 << 2) else value_351._fields[2])
                    if value_352 is None:
                        raise PortableFault(1, None)
                    value_353 = value_352.get()
                    value_354 = (value_353._fields[0].get() if value_353._addressed & (1 << 0) else value_353._fields[0])
                    value_343 = value_354
                local_t2p_l11891_2078342b98_354 = value_343
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_356 = local_t2p_l11869_881735ef23_12.get()
                if value_356 is None:
                    raise PortableFault(1, None)
                value_357 = value_356.get()
                local_t2p_l11892_b6baaffac5_357 = value_357
                _roots.scopes[-1].append(local_t2p_l11892_b6baaffac5_357)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_359 = local_t2p_l11865_de247496de_8.get()
                _stmt_stack[-1].append(value_359)
                if value_359 is None:
                    raise PortableFault(1, None)
                value_360 = value_359.get()
                value_361 = local_t2p_l11858_8ab75dfc13_1.get()
                _stmt_stack[-1].append(value_361)
                if value_361 is None:
                    raise PortableFault(1, None)
                value_362 = value_361.get()
                _stmt_stack[-1].append(value_362)
                value_363 = (value_362._fields[5].get() if value_362._addressed & (1 << 5) else value_362._fields[5])
                value_364 = value_360 != value_363
                local_t2p_l11893_293d2d6344_364 = value_364
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_366 = local_t2p_l11869_881735ef23_12.get()
                _stmt_stack[-1].append(value_366)
                value_367 = local_t2p_l11859_07e76abb94_2.get()
                _stmt_stack[-1].append(value_367)
                if value_367 is None:
                    raise PortableFault(1, None)
                value_368 = value_367.get()
                _stmt_stack[-1].append(value_368)
                value_369 = (value_368._fields[1].get() if value_368._addressed & (1 << 1) else value_368._fields[1])
                value_370 = value_369 == "1"
                if value_370:
                    value_372 = local_t2p_l11858_8ab75dfc13_1.get()
                    _stmt_stack[-1].append(value_372)
                    value_373 = _Cell(value_372)
                    _stmt_stack[-1].append(value_373)
                    value_374 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f(state, value_373)
                    _stmt_stack[-1].append(value_374)
                    value_375 = local_t2p_l11891_2078342b98_354
                    if value_374 is None:
                        raise PortableFault(1, None)
                    value_376 = value_374.invoke(value_375)
                    _stmt_stack[-1].append(value_376)
                    value_371 = value_376
                else:
                    value_377 = local_t2p_l11864_a00b655ee3_7.get()
                    _stmt_stack[-1].append(value_377)
                    value_378 = local_t2p_l11891_2078342b98_354
                    if value_377 is None:
                        raise PortableFault(1, None)
                    value_379 = value_377.invoke(value_378)
                    _stmt_stack[-1].append(value_379)
                    value_371 = value_379
                if value_366 is None:
                    raise PortableFault(1, None)
                value_366.value = value_371
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_380 = local_t2p_l11875_e94853f45c_81
                if value_380:
                    _stmt_stack.append([])
                    try:
                        value_381 = local_t2p_l11862_2dab1c7c75_5.get()
                        _stmt_stack[-1].append(value_381)
                        with _roots.heap.scope_context:
                            try:
                                value_382 = _Vector([], 0)
                                local_t2p_l11894_5025f4963f_382 = _roots.bind(_Cell(value_382))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_384 = _roots.keep(local_t2p_l11894_5025f4963f_382)
                            value_385 = value_384
                        if value_381 is None:
                            raise PortableFault(1, None)
                        value_381.value = value_385
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_386 = _Vector([], 0)
                        local_t2p_l11895_4d3692c540_386 = _roots.bind(_Cell(value_386))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_388 = _roots.keep(local_t2p_l11895_4d3692c540_386)
                    value_389 = value_388
                local_t2p_l11896_91aa571148_389 = _roots.bind(_Cell(value_389))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_391 = local_t2p_l11893_293d2d6344_364
                if value_391:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l11897_6ffae17f7b_391 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_393 = local_t2p_l11897_6ffae17f7b_391
                                    value_394 = local_t2p_l11858_8ab75dfc13_1.get()
                                    if value_394 is None:
                                        raise PortableFault(1, None)
                                    value_395 = value_394.get()
                                    value_396 = (value_395._fields[1].get() if value_395._addressed & (1 << 1) else value_395._fields[1])
                                    if value_396 is None:
                                        raise PortableFault(1, None)
                                    value_397 = value_396.get()
                                    value_398 = len(value_397.cells)
                                    value_399 = int(value_398) & ((1 << 64) - 1)
                                    value_400 = float(value_399)
                                    value_401 = value_393 < value_400
                                    value_402 = value_401
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_402:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_403 = local_t2p_l11896_91aa571148_389.get()
                                        _stmt_stack[-1].append(value_403)
                                        if value_403 is None:
                                            raise PortableFault(1, None)
                                        value_404 = value_403.get()
                                        _stmt_stack[-1].append(value_404)
                                        value_405 = local_t2p_l11897_6ffae17f7b_391
                                        value_406 = local_t2p_l11862_2dab1c7c75_5.get()
                                        _stmt_stack[-1].append(value_406)
                                        if value_406 is None:
                                            raise PortableFault(1, None)
                                        value_407 = value_406.get()
                                        _stmt_stack[-1].append(value_407)
                                        if value_407 is None:
                                            raise PortableFault(1, None)
                                        value_408 = value_407.get()
                                        _stmt_stack[-1].append(value_408)
                                        value_409 = len(value_408.cells)
                                        value_410 = int(value_409) & ((1 << 64) - 1)
                                        value_411 = float(value_410)
                                        value_412 = value_405 >= value_411
                                        value_413 = value_412
                                        if not value_412:
                                            value_414 = local_t2p_l11862_2dab1c7c75_5.get()
                                            _stmt_stack[-1].append(value_414)
                                            if value_414 is None:
                                                raise PortableFault(1, None)
                                            value_415 = value_414.get()
                                            _stmt_stack[-1].append(value_415)
                                            if value_415 is None:
                                                raise PortableFault(1, None)
                                            value_416 = value_415.get()
                                            _stmt_stack[-1].append(value_416)
                                            value_417 = local_t2p_l11897_6ffae17f7b_391
                                            value_418 = value_417
                                            if math.isnan(value_418):
                                                value_418 = 0
                                            elif math.isinf(value_418):
                                                value_418 = ((1 << 64) - 1) if value_418 > 0 else 0
                                            else:
                                                value_418 = int(value_418)
                                            value_419 = int(value_418) & ((1 << 64) - 1)
                                            if value_419 < 0 or value_419 >= len(value_416.cells):
                                                raise PortableFault(1, None)
                                            value_420 = value_416.cells[value_419].get()
                                            _stmt_stack[-1].append(value_420)
                                            value_421 = _Cell(value_420)
                                            _stmt_stack[-1].append(value_421)
                                            value_422 = local_t2p_l11858_8ab75dfc13_1.get()
                                            _stmt_stack[-1].append(value_422)
                                            if value_422 is None:
                                                raise PortableFault(1, None)
                                            value_423 = value_422.get()
                                            _stmt_stack[-1].append(value_423)
                                            value_424 = (value_423._fields[1].get() if value_423._addressed & (1 << 1) else value_423._fields[1])
                                            _stmt_stack[-1].append(value_424)
                                            if value_424 is None:
                                                raise PortableFault(1, None)
                                            value_425 = value_424.get()
                                            _stmt_stack[-1].append(value_425)
                                            value_426 = local_t2p_l11897_6ffae17f7b_391
                                            value_427 = value_426
                                            if math.isnan(value_427):
                                                value_427 = 0
                                            elif math.isinf(value_427):
                                                value_427 = ((1 << 64) - 1) if value_427 > 0 else 0
                                            else:
                                                value_427 = int(value_427)
                                            value_428 = int(value_427) & ((1 << 64) - 1)
                                            if value_428 < 0 or value_428 >= len(value_425.cells):
                                                raise PortableFault(1, None)
                                            value_429 = value_425.cells[value_428].get()
                                            _stmt_stack[-1].append(value_429)
                                            value_430 = _Cell(value_429)
                                            _stmt_stack[-1].append(value_430)
                                            value_431 = fn_t2p_rt_browser_presentation_ts_sameShape_6f56f2b29d(state, value_421, value_430)
                                            value_432 = not (value_431)
                                            value_413 = value_432
                                        value_433 = value_404.capacity
                                        try:
                                            value_404.cells.append(_Cell(value_413))
                                            value_434 = len(value_404.cells)
                                            value_404.capacity = value_433 if value_434 <= value_433 else max(value_434, max(1, value_433 * 2))
                                            if value_404.capacity != value_433:
                                                value_404.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_435 = local_t2p_l11897_6ffae17f7b_391
                                        value_436 = value_435 + 1.0
                                        local_t2p_l11897_6ffae17f7b_391 = value_436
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
                local_t2p_l11898_78ae3b2afc_436 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_438 = state.global_t2p_rt_browser_presentation_ts_title_164_2b7e2ae643.get()
                value_439 = _Cell(value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = fn_t2p_rt_browser_presentation_ts_quoted_34_7ee83f8a73(state, value_439)
                value_441 = "{\"schema\":\"t2-browser-presentation-v1\",\"title\":" + value_440
                value_442 = value_441 + ",\"width\":"
                with _roots.heap.scope_context:
                    try:
                        value_443 = local_t2p_l11870_a2ee4cfb30_26
                        local_t2p_l11899_139335efdd_443 = value_443
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_445 = local_t2p_l11899_139335efdd_443
                    value_446 = value_445 == 0.0
                    if value_446:
                        value_447 = "0"
                    else:
                        value_448 = local_t2p_l11899_139335efdd_443
                        value_449 = _roots.keep(_t2p_float_text(value_448, 64, "Decimal"))
                        value_447 = value_449
                    value_450 = _roots.keep(value_447)
                value_451 = value_442 + value_450
                value_452 = value_451 + ",\"height\":"
                with _roots.heap.scope_context:
                    try:
                        value_453 = local_t2p_l11871_4e5845c15a_40
                        local_t2p_l11900_56fec334d6_453 = value_453
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_455 = local_t2p_l11900_56fec334d6_453
                    value_456 = value_455 == 0.0
                    if value_456:
                        value_457 = "0"
                    else:
                        value_458 = local_t2p_l11900_56fec334d6_453
                        value_459 = _roots.keep(_t2p_float_text(value_458, 64, "Decimal"))
                        value_457 = value_459
                    value_460 = _roots.keep(value_457)
                value_461 = value_452 + value_460
                value_462 = value_461 + ",\"nodes\":["
                local_t2p_l11901_53b43e1cfb_462 = value_462
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l11902_0e031a991d_463 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_465 = local_t2p_l11902_0e031a991d_463
                            value_466 = local_t2p_l11858_8ab75dfc13_1.get()
                            if value_466 is None:
                                raise PortableFault(1, None)
                            value_467 = value_466.get()
                            value_468 = (value_467._fields[1].get() if value_467._addressed & (1 << 1) else value_467._fields[1])
                            if value_468 is None:
                                raise PortableFault(1, None)
                            value_469 = value_468.get()
                            value_470 = len(value_469.cells)
                            value_471 = int(value_470) & ((1 << 64) - 1)
                            value_472 = float(value_471)
                            value_473 = value_465 < value_472
                            value_474 = value_473
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_474:
                            break
                        try:
                            try:
                                value_475 = local_t2p_l11902_0e031a991d_463
                                value_476 = local_t2p_l11862_2dab1c7c75_5.get()
                                if value_476 is None:
                                    raise PortableFault(1, None)
                                value_477 = value_476.get()
                                if value_477 is None:
                                    raise PortableFault(1, None)
                                value_478 = value_477.get()
                                value_479 = len(value_478.cells)
                                value_480 = int(value_479) & ((1 << 64) - 1)
                                value_481 = float(value_480)
                                value_482 = value_475 >= value_481
                                local_t2p_l11903_3bb7be77a5_482 = value_482
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_484 = local_t2p_l11903_3bb7be77a5_482
                                value_485 = not (value_484)
                                if value_485:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_486 = local_t2p_l11862_2dab1c7c75_5.get()
                                            if value_486 is None:
                                                raise PortableFault(1, None)
                                            value_487 = value_486.get()
                                            if value_487 is None:
                                                raise PortableFault(1, None)
                                            value_488 = value_487.get()
                                            value_489 = local_t2p_l11902_0e031a991d_463
                                            value_490 = value_489
                                            if math.isnan(value_490):
                                                value_490 = 0
                                            elif math.isinf(value_490):
                                                value_490 = ((1 << 64) - 1) if value_490 > 0 else 0
                                            else:
                                                value_490 = int(value_490)
                                            value_491 = int(value_490) & ((1 << 64) - 1)
                                            if value_491 < 0 or value_491 >= len(value_488.cells):
                                                raise PortableFault(1, None)
                                            value_492 = value_488.cells[value_491].get()
                                            local_t2p_l11904_d8373e2c78_492 = _roots.bind(_Cell(value_492))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_494 = local_t2p_l11858_8ab75dfc13_1.get()
                                            _stmt_stack[-1].append(value_494)
                                            if value_494 is None:
                                                raise PortableFault(1, None)
                                            value_495 = value_494.get()
                                            _stmt_stack[-1].append(value_495)
                                            value_496 = (value_495._fields[1].get() if value_495._addressed & (1 << 1) else value_495._fields[1])
                                            _stmt_stack[-1].append(value_496)
                                            if value_496 is None:
                                                raise PortableFault(1, None)
                                            value_497 = value_496.get()
                                            _stmt_stack[-1].append(value_497)
                                            value_498 = local_t2p_l11902_0e031a991d_463
                                            value_499 = value_498
                                            if math.isnan(value_499):
                                                value_499 = 0
                                            elif math.isinf(value_499):
                                                value_499 = ((1 << 64) - 1) if value_499 > 0 else 0
                                            else:
                                                value_499 = int(value_499)
                                            value_500 = int(value_499) & ((1 << 64) - 1)
                                            if value_500 < 0 or value_500 >= len(value_497.cells):
                                                raise PortableFault(1, None)
                                            value_501 = value_497.cells[value_500].get()
                                            _stmt_stack[-1].append(value_501)
                                            if value_501 is None:
                                                raise PortableFault(1, None)
                                            value_502 = value_501.get()
                                            _stmt_stack[-1].append(value_502)
                                            value_503 = (value_502._fields[7].get() if value_502._addressed & (1 << 7) else value_502._fields[7])
                                            value_504 = local_t2p_l11904_d8373e2c78_492.get()
                                            _stmt_stack[-1].append(value_504)
                                            if value_504 is None:
                                                raise PortableFault(1, None)
                                            value_505 = value_504.get()
                                            _stmt_stack[-1].append(value_505)
                                            value_506 = (value_505._fields[0].get() if value_505._addressed & (1 << 0) else value_505._fields[0])
                                            value_507 = value_503 > value_506
                                            value_508 = value_507
                                            if not value_507:
                                                value_509 = local_t2p_l11893_293d2d6344_364
                                                value_510 = value_509
                                                if value_509:
                                                    value_511 = local_t2p_l11896_91aa571148_389.get()
                                                    _stmt_stack[-1].append(value_511)
                                                    if value_511 is None:
                                                        raise PortableFault(1, None)
                                                    value_512 = value_511.get()
                                                    _stmt_stack[-1].append(value_512)
                                                    value_513 = local_t2p_l11902_0e031a991d_463
                                                    value_514 = value_513
                                                    if math.isnan(value_514):
                                                        value_514 = 0
                                                    elif math.isinf(value_514):
                                                        value_514 = ((1 << 64) - 1) if value_514 > 0 else 0
                                                    else:
                                                        value_514 = int(value_514)
                                                    value_515 = int(value_514) & ((1 << 64) - 1)
                                                    if value_515 < 0 or value_515 >= len(value_512.cells):
                                                        raise PortableFault(1, None)
                                                    value_516 = value_512.cells[value_515].get()
                                                    value_510 = value_516
                                                value_508 = value_510
                                            value_517 = value_508
                                            if not value_508:
                                                value_518 = local_t2p_l11892_b6baaffac5_357
                                                if value_518 is None:
                                                    raise PortableFault(1, None)
                                                value_519 = value_518.get()
                                                _stmt_stack[-1].append(value_519)
                                                value_520 = local_t2p_l11902_0e031a991d_463
                                                value_521 = value_520
                                                if math.isnan(value_521):
                                                    value_521 = 0
                                                elif math.isinf(value_521):
                                                    value_521 = ((1 << 64) - 1) if value_521 > 0 else 0
                                                else:
                                                    value_521 = int(value_521)
                                                value_522 = int(value_521) & ((1 << 64) - 1)
                                                if value_522 < 0 or value_522 >= len(value_519.cells):
                                                    raise PortableFault(1, None)
                                                value_523 = value_519.cells[value_522].get()
                                                _stmt_stack[-1].append(value_523)
                                                value_524 = _Cell(value_523)
                                                _stmt_stack[-1].append(value_524)
                                                value_525 = local_t2p_l11869_881735ef23_12.get()
                                                _stmt_stack[-1].append(value_525)
                                                if value_525 is None:
                                                    raise PortableFault(1, None)
                                                value_526 = value_525.get()
                                                _stmt_stack[-1].append(value_526)
                                                if value_526 is None:
                                                    raise PortableFault(1, None)
                                                value_527 = value_526.get()
                                                _stmt_stack[-1].append(value_527)
                                                value_528 = local_t2p_l11902_0e031a991d_463
                                                value_529 = value_528
                                                if math.isnan(value_529):
                                                    value_529 = 0
                                                elif math.isinf(value_529):
                                                    value_529 = ((1 << 64) - 1) if value_529 > 0 else 0
                                                else:
                                                    value_529 = int(value_529)
                                                value_530 = int(value_529) & ((1 << 64) - 1)
                                                if value_530 < 0 or value_530 >= len(value_527.cells):
                                                    raise PortableFault(1, None)
                                                value_531 = value_527.cells[value_530].get()
                                                _stmt_stack[-1].append(value_531)
                                                value_532 = _Cell(value_531)
                                                _stmt_stack[-1].append(value_532)
                                                value_533 = fn_t2p_rt_browser_presentation_ts_sameRules_036ed0b08a(state, value_524, value_532)
                                                value_534 = not (value_533)
                                                value_517 = value_534
                                            local_t2p_l11903_3bb7be77a5_482 = value_517
                                        with _roots.heap.statement_context:
                                            value_535 = local_t2p_l11893_293d2d6344_364
                                            if value_535:
                                                def value_536():
                                                    nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462, local_t2p_l11902_0e031a991d_463, local_t2p_l11903_3bb7be77a5_482
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l11905_dee1bda00a_536 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_538 = local_t2p_l11903_3bb7be77a5_482
                                                                    value_539 = not (value_538)
                                                                    value_540 = value_539
                                                                    if value_539:
                                                                        value_541 = local_t2p_l11905_dee1bda00a_536
                                                                        value_542 = local_t2p_l11904_d8373e2c78_492.get()
                                                                        if value_542 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_543 = value_542.get()
                                                                        value_544 = (value_543._fields[1].get() if value_543._addressed & (1 << 1) else value_543._fields[1])
                                                                        if value_544 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_545 = value_544.get()
                                                                        value_546 = (value_545._fields[2].get() if value_545._addressed & (1 << 2) else value_545._fields[2])
                                                                        if value_546 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_547 = value_546.get()
                                                                        value_548 = len(value_547.cells)
                                                                        value_549 = int(value_548) & ((1 << 64) - 1)
                                                                        value_550 = float(value_549)
                                                                        value_551 = value_541 < value_550
                                                                        value_540 = value_551
                                                                    value_552 = value_540
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_552:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_553 = local_t2p_l11896_91aa571148_389.get()
                                                                        _stmt_stack[-1].append(value_553)
                                                                        if value_553 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_554 = value_553.get()
                                                                        _stmt_stack[-1].append(value_554)
                                                                        value_555 = local_t2p_l11904_d8373e2c78_492.get()
                                                                        _stmt_stack[-1].append(value_555)
                                                                        if value_555 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_556 = value_555.get()
                                                                        _stmt_stack[-1].append(value_556)
                                                                        value_557 = (value_556._fields[1].get() if value_556._addressed & (1 << 1) else value_556._fields[1])
                                                                        _stmt_stack[-1].append(value_557)
                                                                        if value_557 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_558 = value_557.get()
                                                                        _stmt_stack[-1].append(value_558)
                                                                        value_559 = (value_558._fields[2].get() if value_558._addressed & (1 << 2) else value_558._fields[2])
                                                                        _stmt_stack[-1].append(value_559)
                                                                        if value_559 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_560 = value_559.get()
                                                                        _stmt_stack[-1].append(value_560)
                                                                        value_561 = local_t2p_l11905_dee1bda00a_536
                                                                        value_562 = value_561
                                                                        if math.isnan(value_562):
                                                                            value_562 = 0
                                                                        elif math.isinf(value_562):
                                                                            value_562 = ((1 << 64) - 1) if value_562 > 0 else 0
                                                                        else:
                                                                            value_562 = int(value_562)
                                                                        value_563 = int(value_562) & ((1 << 64) - 1)
                                                                        if value_563 < 0 or value_563 >= len(value_560.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_564 = value_560.cells[value_563].get()
                                                                        value_565 = value_564
                                                                        if math.isnan(value_565):
                                                                            value_565 = 0
                                                                        elif math.isinf(value_565):
                                                                            value_565 = ((1 << 64) - 1) if value_565 > 0 else 0
                                                                        else:
                                                                            value_565 = int(value_565)
                                                                        value_566 = int(value_565) & ((1 << 64) - 1)
                                                                        if value_566 < 0 or value_566 >= len(value_554.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_567 = value_554.cells[value_566].get()
                                                                        if value_567:
                                                                            try:
                                                                                local_t2p_l11903_3bb7be77a5_482 = True
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_568 = local_t2p_l11905_dee1bda00a_536
                                                                        value_569 = value_568 + 1.0
                                                                        local_t2p_l11905_dee1bda00a_536 = value_569
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                                value_536()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_570 = local_t2p_l11866_aea5511f25_9.get()
                                            _stmt_stack[-1].append(value_570)
                                            if value_570 is None:
                                                raise PortableFault(1, None)
                                            value_571 = value_570.get()
                                            value_572 = local_t2p_l11872_63fcc6ba71_53
                                            value_573 = value_571 != value_572
                                            if value_573:
                                                def value_574():
                                                    nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462, local_t2p_l11902_0e031a991d_463, local_t2p_l11903_3bb7be77a5_482
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l11906_1b7c702f10_574 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_576 = local_t2p_l11903_3bb7be77a5_482
                                                                    value_577 = not (value_576)
                                                                    value_578 = value_577
                                                                    if value_577:
                                                                        value_579 = local_t2p_l11906_1b7c702f10_574
                                                                        value_580 = local_t2p_l11904_d8373e2c78_492.get()
                                                                        if value_580 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_581 = value_580.get()
                                                                        value_582 = (value_581._fields[1].get() if value_581._addressed & (1 << 1) else value_581._fields[1])
                                                                        if value_582 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_583 = value_582.get()
                                                                        value_584 = (value_583._fields[3].get() if value_583._addressed & (1 << 3) else value_583._fields[3])
                                                                        if value_584 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_585 = value_584.get()
                                                                        value_586 = len(value_585.cells)
                                                                        value_587 = int(value_586) & ((1 << 64) - 1)
                                                                        value_588 = float(value_587)
                                                                        value_589 = value_579 < value_588
                                                                        value_578 = value_589
                                                                    value_590 = value_578
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_590:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_591 = local_t2p_l11904_d8373e2c78_492.get()
                                                                        if value_591 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_592 = value_591.get()
                                                                        value_593 = (value_592._fields[1].get() if value_592._addressed & (1 << 1) else value_592._fields[1])
                                                                        if value_593 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_594 = value_593.get()
                                                                        value_595 = (value_594._fields[3].get() if value_594._addressed & (1 << 3) else value_594._fields[3])
                                                                        if value_595 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_596 = value_595.get()
                                                                        value_597 = local_t2p_l11906_1b7c702f10_574
                                                                        value_598 = value_597
                                                                        if math.isnan(value_598):
                                                                            value_598 = 0
                                                                        elif math.isinf(value_598):
                                                                            value_598 = ((1 << 64) - 1) if value_598 > 0 else 0
                                                                        else:
                                                                            value_598 = int(value_598)
                                                                        value_599 = int(value_598) & ((1 << 64) - 1)
                                                                        if value_599 < 0 or value_599 >= len(value_596.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_600 = value_596.cells[value_599].get()
                                                                        local_t2p_l11907_fd28dd95db_600 = value_600
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_602 = local_t2p_l11907_fd28dd95db_600
                                                                        value_603 = local_t2p_l11872_63fcc6ba71_53
                                                                        value_604 = value_602 == value_603
                                                                        value_605 = value_604
                                                                        if not value_604:
                                                                            value_606 = local_t2p_l11907_fd28dd95db_600
                                                                            value_607 = local_t2p_l11866_aea5511f25_9.get()
                                                                            _stmt_stack[-1].append(value_607)
                                                                            if value_607 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_608 = value_607.get()
                                                                            value_609 = value_606 == value_608
                                                                            value_605 = value_609
                                                                        if value_605:
                                                                            try:
                                                                                local_t2p_l11903_3bb7be77a5_482 = True
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_610 = local_t2p_l11906_1b7c702f10_574
                                                                        value_611 = value_610 + 1.0
                                                                        local_t2p_l11906_1b7c702f10_574 = value_611
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                                value_574()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            def value_612():
                                                nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462, local_t2p_l11902_0e031a991d_463, local_t2p_l11903_3bb7be77a5_482
                                                try:
                                                    local_t2p_l11908_3b9fda02fa_612 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_614 = local_t2p_l11903_3bb7be77a5_482
                                                            value_615 = not (value_614)
                                                            value_616 = value_615
                                                            if value_615:
                                                                value_617 = local_t2p_l11908_3b9fda02fa_612
                                                                value_618 = local_t2p_l11904_d8373e2c78_492.get()
                                                                if value_618 is None:
                                                                    raise PortableFault(1, None)
                                                                value_619 = value_618.get()
                                                                value_620 = (value_619._fields[1].get() if value_619._addressed & (1 << 1) else value_619._fields[1])
                                                                if value_620 is None:
                                                                    raise PortableFault(1, None)
                                                                value_621 = value_620.get()
                                                                value_622 = (value_621._fields[1].get() if value_621._addressed & (1 << 1) else value_621._fields[1])
                                                                if value_622 is None:
                                                                    raise PortableFault(1, None)
                                                                value_623 = value_622.get()
                                                                value_624 = len(value_623.cells)
                                                                value_625 = int(value_624) & ((1 << 64) - 1)
                                                                value_626 = float(value_625)
                                                                value_627 = value_617 < value_626
                                                                value_616 = value_627
                                                            value_628 = value_616
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_628:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_629 = local_t2p_l11904_d8373e2c78_492.get()
                                                                    if value_629 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_630 = value_629.get()
                                                                    value_631 = (value_630._fields[1].get() if value_630._addressed & (1 << 1) else value_630._fields[1])
                                                                    if value_631 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_632 = value_631.get()
                                                                    value_633 = (value_632._fields[1].get() if value_632._addressed & (1 << 1) else value_632._fields[1])
                                                                    if value_633 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_634 = value_633.get()
                                                                    value_635 = local_t2p_l11908_3b9fda02fa_612
                                                                    value_636 = value_635
                                                                    if math.isnan(value_636):
                                                                        value_636 = 0
                                                                    elif math.isinf(value_636):
                                                                        value_636 = ((1 << 64) - 1) if value_636 > 0 else 0
                                                                    else:
                                                                        value_636 = int(value_636)
                                                                    value_637 = int(value_636) & ((1 << 64) - 1)
                                                                    if value_637 < 0 or value_637 >= len(value_634.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_638 = value_634.cells[value_637].get()
                                                                    local_t2p_l11909_610b3e1425_638 = value_638
                                                                    _roots.scopes[-1].append(local_t2p_l11909_610b3e1425_638)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_640 = local_t2p_l11858_8ab75dfc13_1.get()
                                                                    _stmt_stack[-1].append(value_640)
                                                                    if value_640 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_641 = value_640.get()
                                                                    _stmt_stack[-1].append(value_641)
                                                                    value_642 = (value_641._fields[1].get() if value_641._addressed & (1 << 1) else value_641._fields[1])
                                                                    _stmt_stack[-1].append(value_642)
                                                                    if value_642 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_643 = value_642.get()
                                                                    _stmt_stack[-1].append(value_643)
                                                                    value_644 = local_t2p_l11909_610b3e1425_638
                                                                    if value_644 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_645 = value_644.get()
                                                                    _stmt_stack[-1].append(value_645)
                                                                    value_646 = (value_645._fields[0].get() if value_645._addressed & (1 << 0) else value_645._fields[0])
                                                                    value_647 = value_646
                                                                    if math.isnan(value_647):
                                                                        value_647 = 0
                                                                    elif math.isinf(value_647):
                                                                        value_647 = ((1 << 64) - 1) if value_647 > 0 else 0
                                                                    else:
                                                                        value_647 = int(value_647)
                                                                    value_648 = int(value_647) & ((1 << 64) - 1)
                                                                    if value_648 < 0 or value_648 >= len(value_643.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_649 = value_643.cells[value_648].get()
                                                                    _stmt_stack[-1].append(value_649)
                                                                    if value_649 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_650 = value_649.get()
                                                                    _stmt_stack[-1].append(value_650)
                                                                    value_651 = (value_650._fields[7].get() if value_650._addressed & (1 << 7) else value_650._fields[7])
                                                                    value_652 = local_t2p_l11904_d8373e2c78_492.get()
                                                                    _stmt_stack[-1].append(value_652)
                                                                    if value_652 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_653 = value_652.get()
                                                                    _stmt_stack[-1].append(value_653)
                                                                    value_654 = (value_653._fields[0].get() if value_653._addressed & (1 << 0) else value_653._fields[0])
                                                                    value_655 = value_651 > value_654
                                                                    value_656 = value_655
                                                                    if value_655:
                                                                        value_657 = local_t2p_l11858_8ab75dfc13_1.get()
                                                                        _stmt_stack[-1].append(value_657)
                                                                        value_658 = _Cell(value_657)
                                                                        _stmt_stack[-1].append(value_658)
                                                                        value_659 = local_t2p_l11909_610b3e1425_638
                                                                        if value_659 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_660 = value_659.get()
                                                                        _stmt_stack[-1].append(value_660)
                                                                        value_661 = (value_660._fields[0].get() if value_660._addressed & (1 << 0) else value_660._fields[0])
                                                                        value_662 = _Cell(value_661)
                                                                        _stmt_stack[-1].append(value_662)
                                                                        value_663 = local_t2p_l11909_610b3e1425_638
                                                                        if value_663 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_664 = value_663.get()
                                                                        _stmt_stack[-1].append(value_664)
                                                                        value_665 = (value_664._fields[1].get() if value_664._addressed & (1 << 1) else value_664._fields[1])
                                                                        value_666 = _Cell(value_665)
                                                                        _stmt_stack[-1].append(value_666)
                                                                        value_667 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, value_658, value_662, value_666)
                                                                        value_668 = local_t2p_l11909_610b3e1425_638
                                                                        if value_668 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_669 = value_668.get()
                                                                        _stmt_stack[-1].append(value_669)
                                                                        value_670 = (value_669._fields[2].get() if value_669._addressed & (1 << 2) else value_669._fields[2])
                                                                        value_671 = value_667 != value_670
                                                                        value_656 = value_671
                                                                    if value_656:
                                                                        try:
                                                                            local_t2p_l11903_3bb7be77a5_482 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_672 = local_t2p_l11908_3b9fda02fa_612
                                                                value_673 = value_672 + 1.0
                                                                local_t2p_l11908_3b9fda02fa_612 = value_673
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_612()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_674 = local_t2p_l11903_3bb7be77a5_482
                                if value_674:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_675 = local_t2p_l11902_0e031a991d_463
                                            local_t2p_l11910_dcca7aed71_675 = value_675
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_677():
                                                nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462, local_t2p_l11902_0e031a991d_463, local_t2p_l11903_3bb7be77a5_482, local_t2p_l11910_dcca7aed71_675
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_678 = local_t2p_l11910_dcca7aed71_675
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_679 = _Vector([], 0)
                                                                local_t2p_l11911_e7ab8f434a_679 = _roots.bind(_Cell(value_679))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_681 = _roots.keep(local_t2p_l11911_e7ab8f434a_679)
                                                            value_682 = value_681
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_683 = _Vector([], 0)
                                                                local_t2p_l11912_a7e10c5078_683 = _roots.bind(_Cell(value_683))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_685 = _roots.keep(local_t2p_l11912_a7e10c5078_683)
                                                            value_686 = value_685
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_687 = _Vector([], 0)
                                                                local_t2p_l11913_fdc5e1257a_687 = _roots.bind(_Cell(value_687))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_689 = _roots.keep(local_t2p_l11913_fdc5e1257a_687)
                                                            value_690 = value_689
                                                        value_691 = _roots.keep(unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorReads_7cf978a4b0(value_678, value_682, value_686, value_690))
                                                        local_t2p_l11914_5164be2236_691 = _roots.bind(_Cell(value_691))
                                                    value_693 = _roots.keep(local_t2p_l11914_5164be2236_691)
                                                    value_694 = value_693
                                                return value_694
                                            value_695 = _roots.keep(value_677())
                                            local_t2p_l11915_7d10cdb172_695 = _roots.bind(_Cell(value_695))
                                        _stmt_stack.append([])
                                        try:
                                            value_697 = local_t2p_l11915_7d10cdb172_695.get()
                                            _stmt_stack[-1].append(value_697)
                                            value_698 = _Cell(value_697)
                                            _stmt_stack[-1].append(value_698)
                                            value_699 = local_t2p_l11857_908c3fc4d6_0.get()
                                            _stmt_stack[-1].append(value_699)
                                            value_700 = _Cell(value_699)
                                            _stmt_stack[-1].append(value_700)
                                            value_701 = local_t2p_l11863_6811891736_6.get()
                                            _stmt_stack[-1].append(value_701)
                                            value_702 = _Cell(value_701)
                                            _stmt_stack[-1].append(value_702)
                                            value_703 = local_t2p_l11869_881735ef23_12.get()
                                            _stmt_stack[-1].append(value_703)
                                            value_704 = _Cell(value_703)
                                            _stmt_stack[-1].append(value_704)
                                            value_705 = local_t2p_l11870_a2ee4cfb30_26
                                            value_706 = _Cell(value_705)
                                            _stmt_stack[-1].append(value_706)
                                            value_707 = local_t2p_l11871_4e5845c15a_40
                                            value_708 = _Cell(value_707)
                                            _stmt_stack[-1].append(value_708)
                                            value_709 = local_t2p_l11874_44e0b496eb_61
                                            value_710 = _Cell(value_709)
                                            _stmt_stack[-1].append(value_710)
                                            value_711 = local_t2p_l11910_dcca7aed71_675
                                            value_712 = _Cell(value_711)
                                            _stmt_stack[-1].append(value_712)
                                            def value_713(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                                def invoke():
                                                    return fn_t2p_rt_browser_presentation_ts_t2p_stati_e46d71908b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
                                                def clone():
                                                    value_714 = capture0.get()
                                                    value_715 = _Cell(value_714)
                                                    value_716 = capture1.get()
                                                    value_717 = _Cell(value_716)
                                                    value_718 = capture2.get()
                                                    value_719 = _Cell(value_718)
                                                    value_720 = capture3.get()
                                                    value_721 = _Cell(value_720)
                                                    value_722 = capture4.get()
                                                    value_723 = _Cell(value_722)
                                                    value_724 = capture5.get()
                                                    value_725 = _Cell(value_724)
                                                    value_726 = capture6.get()
                                                    value_727 = _Cell(value_726)
                                                    return value_713(value_715, value_717, value_719, value_721, value_723, value_725, value_727)
                                                return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_e46d71908b, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_e46d71908b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                                            value_728 = _roots.keep(value_713(value_700, value_702, value_704, value_706, value_708, value_710, value_712))
                                            value_729 = _Cell(value_728)
                                            _stmt_stack[-1].append(value_729)
                                            value_730 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWithSelectorR_f0c7655d4e(state, value_698, value_729)
                                            local_t2p_l11916_850623d321_730 = value_730
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_732 = local_t2p_l11858_8ab75dfc13_1.get()
                                            if value_732 is None:
                                                raise PortableFault(1, None)
                                            value_733 = value_732.get()
                                            value_734 = (value_733._fields[1].get() if value_733._addressed & (1 << 1) else value_733._fields[1])
                                            if value_734 is None:
                                                raise PortableFault(1, None)
                                            value_735 = value_734.get()
                                            value_736 = local_t2p_l11902_0e031a991d_463
                                            value_737 = value_736
                                            if math.isnan(value_737):
                                                value_737 = 0
                                            elif math.isinf(value_737):
                                                value_737 = ((1 << 64) - 1) if value_737 > 0 else 0
                                            else:
                                                value_737 = int(value_737)
                                            value_738 = int(value_737) & ((1 << 64) - 1)
                                            if value_738 < 0 or value_738 >= len(value_735.cells):
                                                raise PortableFault(1, None)
                                            value_739 = value_735.cells[value_738].get()
                                            local_t2p_l11917_ed0717a085_739 = _roots.bind(_Cell(value_739))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_741():
                                                nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462, local_t2p_l11902_0e031a991d_463, local_t2p_l11903_3bb7be77a5_482, local_t2p_l11910_dcca7aed71_675, local_t2p_l11916_850623d321_730
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_742 = _Vector([], 0)
                                                        local_t2p_l11918_4fa955f2ea_742 = _roots.bind(_Cell(value_742))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_744 = _roots.keep(local_t2p_l11918_4fa955f2ea_742)
                                                    value_745 = value_744
                                                return value_745
                                            value_746 = _roots.keep(value_741())
                                            local_t2p_l11919_0da79ae2e4_746 = _roots.bind(_Cell(value_746))
                                        with _roots.heap.statement_context:
                                            def value_748():
                                                nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462, local_t2p_l11902_0e031a991d_463, local_t2p_l11903_3bb7be77a5_482, local_t2p_l11910_dcca7aed71_675, local_t2p_l11916_850623d321_730
                                                try:
                                                    local_t2p_l11920_4bf224d202_748 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_750 = local_t2p_l11920_4bf224d202_748
                                                            value_751 = local_t2p_l11917_ed0717a085_739.get()
                                                            if value_751 is None:
                                                                raise PortableFault(1, None)
                                                            value_752 = value_751.get()
                                                            value_753 = (value_752._fields[6].get() if value_752._addressed & (1 << 6) else value_752._fields[6])
                                                            if value_753 is None:
                                                                raise PortableFault(1, None)
                                                            value_754 = value_753.get()
                                                            value_755 = len(value_754.cells)
                                                            value_756 = int(value_755) & ((1 << 64) - 1)
                                                            value_757 = float(value_756)
                                                            value_758 = value_750 < value_757
                                                            value_759 = value_758
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_759:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_760 = local_t2p_l11919_0da79ae2e4_746.get()
                                                                _stmt_stack[-1].append(value_760)
                                                                if value_760 is None:
                                                                    raise PortableFault(1, None)
                                                                value_761 = value_760.get()
                                                                _stmt_stack[-1].append(value_761)
                                                                value_762 = local_t2p_l11917_ed0717a085_739.get()
                                                                _stmt_stack[-1].append(value_762)
                                                                if value_762 is None:
                                                                    raise PortableFault(1, None)
                                                                value_763 = value_762.get()
                                                                _stmt_stack[-1].append(value_763)
                                                                value_764 = (value_763._fields[6].get() if value_763._addressed & (1 << 6) else value_763._fields[6])
                                                                _stmt_stack[-1].append(value_764)
                                                                if value_764 is None:
                                                                    raise PortableFault(1, None)
                                                                value_765 = value_764.get()
                                                                _stmt_stack[-1].append(value_765)
                                                                value_766 = local_t2p_l11920_4bf224d202_748
                                                                value_767 = value_766
                                                                if math.isnan(value_767):
                                                                    value_767 = 0
                                                                elif math.isinf(value_767):
                                                                    value_767 = ((1 << 64) - 1) if value_767 > 0 else 0
                                                                else:
                                                                    value_767 = int(value_767)
                                                                value_768 = int(value_767) & ((1 << 64) - 1)
                                                                if value_768 < 0 or value_768 >= len(value_765.cells):
                                                                    raise PortableFault(1, None)
                                                                value_769 = value_765.cells[value_768].get()
                                                                value_770 = value_761.capacity
                                                                try:
                                                                    value_761.cells.append(_Cell(value_769))
                                                                    value_771 = len(value_761.cells)
                                                                    value_761.capacity = value_770 if value_771 <= value_770 else max(value_771, max(1, value_770 * 2))
                                                                    if value_761.capacity != value_770:
                                                                        value_761.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_772 = local_t2p_l11920_4bf224d202_748
                                                                value_773 = value_772 + 1.0
                                                                local_t2p_l11920_4bf224d202_748 = value_773
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_748()
                                        with _roots.heap.statement_context:
                                            def value_774():
                                                nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462, local_t2p_l11902_0e031a991d_463, local_t2p_l11903_3bb7be77a5_482, local_t2p_l11910_dcca7aed71_675, local_t2p_l11916_850623d321_730
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_775 = local_t2p_l11858_8ab75dfc13_1.get()
                                                        if value_775 is None:
                                                            raise PortableFault(1, None)
                                                        value_776 = value_775.get()
                                                        value_777 = (value_776._fields[4].get() if value_776._addressed & (1 << 4) else value_776._fields[4])
                                                        value_778 = local_t2p_l11915_7d10cdb172_695.get()
                                                        value_779 = local_t2p_l11916_850623d321_730
                                                        value_780 = local_t2p_l11917_ed0717a085_739.get()
                                                        if value_780 is None:
                                                            raise PortableFault(1, None)
                                                        value_781 = value_780.get()
                                                        value_782 = (value_781._fields[5].get() if value_781._addressed & (1 << 5) else value_781._fields[5])
                                                        value_783 = local_t2p_l11917_ed0717a085_739.get()
                                                        if value_783 is None:
                                                            raise PortableFault(1, None)
                                                        value_784 = value_783.get()
                                                        value_785 = (value_784._fields[4].get() if value_784._addressed & (1 << 4) else value_784._fields[4])
                                                        value_786 = local_t2p_l11919_0da79ae2e4_746.get()
                                                        value_787 = Type_t2p_rt_browser_presentation_ts_NodeFrame_2d847bc762(value_777, value_778, value_779, value_782, value_786, value_785)
                                                        local_t2p_l11921_10174427df_787 = _roots.bind(_Cell(value_787))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_789 = _roots.keep(local_t2p_l11921_10174427df_787)
                                                    value_790 = value_789
                                                return value_790
                                            value_791 = _roots.keep(value_774())
                                            local_t2p_l11922_4164f6fa6e_791 = _roots.bind(_Cell(value_791))
                                        with _roots.heap.statement_context:
                                            value_793 = local_t2p_l11902_0e031a991d_463
                                            value_794 = local_t2p_l11862_2dab1c7c75_5.get()
                                            _stmt_stack[-1].append(value_794)
                                            if value_794 is None:
                                                raise PortableFault(1, None)
                                            value_795 = value_794.get()
                                            _stmt_stack[-1].append(value_795)
                                            if value_795 is None:
                                                raise PortableFault(1, None)
                                            value_796 = value_795.get()
                                            _stmt_stack[-1].append(value_796)
                                            value_797 = len(value_796.cells)
                                            value_798 = int(value_797) & ((1 << 64) - 1)
                                            value_799 = float(value_798)
                                            value_800 = value_793 == value_799
                                            if value_800:
                                                def value_801():
                                                    nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462, local_t2p_l11902_0e031a991d_463, local_t2p_l11903_3bb7be77a5_482, local_t2p_l11910_dcca7aed71_675, local_t2p_l11916_850623d321_730
                                                    with _roots.heap.statement_context:
                                                        value_802 = local_t2p_l11862_2dab1c7c75_5.get()
                                                        _stmt_stack[-1].append(value_802)
                                                        if value_802 is None:
                                                            raise PortableFault(1, None)
                                                        value_803 = value_802.get()
                                                        _stmt_stack[-1].append(value_803)
                                                        if value_803 is None:
                                                            raise PortableFault(1, None)
                                                        value_804 = value_803.get()
                                                        _stmt_stack[-1].append(value_804)
                                                        value_805 = local_t2p_l11922_4164f6fa6e_791.get()
                                                        _stmt_stack[-1].append(value_805)
                                                        value_806 = value_804.capacity
                                                        try:
                                                            value_804.cells.append(_Cell(value_805))
                                                            value_807 = len(value_804.cells)
                                                            value_804.capacity = value_806 if value_807 <= value_806 else max(value_807, max(1, value_806 * 2))
                                                            if value_804.capacity != value_806:
                                                                value_804.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_801()
                                            else:
                                                def value_808():
                                                    nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462, local_t2p_l11902_0e031a991d_463, local_t2p_l11903_3bb7be77a5_482, local_t2p_l11910_dcca7aed71_675, local_t2p_l11916_850623d321_730
                                                    try:
                                                        value_809 = None
                                                        try:
                                                            value_811 = local_t2p_l11862_2dab1c7c75_5.get()
                                                            if value_811 is None:
                                                                raise PortableFault(1, None)
                                                            value_812 = value_811.get()
                                                            if value_812 is None:
                                                                raise PortableFault(1, None)
                                                            value_813 = value_812.get()
                                                            value_810 = value_813
                                                        except PortableFault as value_814:
                                                            value_809 = value_814
                                                            value_810 = None
                                                        value_815 = local_t2p_l11902_0e031a991d_463
                                                        value_816 = value_815
                                                        if math.isnan(value_816):
                                                            value_816 = 0
                                                        elif math.isinf(value_816):
                                                            value_816 = ((1 << 64) - 1) if value_816 > 0 else 0
                                                        else:
                                                            value_816 = int(value_816)
                                                        value_817 = int(value_816) & ((1 << 64) - 1)
                                                        value_818 = local_t2p_l11922_4164f6fa6e_791.get()
                                                        if value_809 is not None:
                                                            raise value_809
                                                        if value_817 < 0 or value_817 >= len(value_810.cells):
                                                            raise PortableFault(1, None)
                                                        value_810.cells[value_817].value = value_818
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_808()
                                        try:
                                            value_819 = local_t2p_l11898_78ae3b2afc_436
                                            value_820 = value_819 + 1.0
                                            local_t2p_l11898_78ae3b2afc_436 = value_820
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_821 = local_t2p_l11902_0e031a991d_463
                                value_822 = value_821 != 0.0
                                if value_822:
                                    try:
                                        value_823 = local_t2p_l11901_53b43e1cfb_462
                                        value_824 = value_823 + ","
                                        local_t2p_l11901_53b43e1cfb_462 = value_824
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
                                value_825 = local_t2p_l11901_53b43e1cfb_462
                                value_826 = local_t2p_l11862_2dab1c7c75_5.get()
                                if value_826 is None:
                                    raise PortableFault(1, None)
                                value_827 = value_826.get()
                                if value_827 is None:
                                    raise PortableFault(1, None)
                                value_828 = value_827.get()
                                value_829 = local_t2p_l11902_0e031a991d_463
                                value_830 = value_829
                                if math.isnan(value_830):
                                    value_830 = 0
                                elif math.isinf(value_830):
                                    value_830 = ((1 << 64) - 1) if value_830 > 0 else 0
                                else:
                                    value_830 = int(value_830)
                                value_831 = int(value_830) & ((1 << 64) - 1)
                                if value_831 < 0 or value_831 >= len(value_828.cells):
                                    raise PortableFault(1, None)
                                value_832 = value_828.cells[value_831].get()
                                if value_832 is None:
                                    raise PortableFault(1, None)
                                value_833 = value_832.get()
                                value_834 = (value_833._fields[2].get() if value_833._addressed & (1 << 2) else value_833._fields[2])
                                value_835 = value_825 + value_834
                                local_t2p_l11901_53b43e1cfb_462 = value_835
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
                                value_836 = local_t2p_l11902_0e031a991d_463
                                value_837 = value_836 + 1.0
                                local_t2p_l11902_0e031a991d_463 = value_837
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
                value_838 = local_t2p_l11865_de247496de_8.get()
                _stmt_stack[-1].append(value_838)
                value_839 = local_t2p_l11858_8ab75dfc13_1.get()
                _stmt_stack[-1].append(value_839)
                if value_839 is None:
                    raise PortableFault(1, None)
                value_840 = value_839.get()
                _stmt_stack[-1].append(value_840)
                value_841 = (value_840._fields[5].get() if value_840._addressed & (1 << 5) else value_840._fields[5])
                if value_838 is None:
                    raise PortableFault(1, None)
                value_838.value = value_841
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_842 = local_t2p_l11866_aea5511f25_9.get()
                _stmt_stack[-1].append(value_842)
                value_843 = local_t2p_l11872_63fcc6ba71_53
                if value_842 is None:
                    raise PortableFault(1, None)
                value_842.value = value_843
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_844 = local_t2p_l11867_26611e205b_10.get()
                _stmt_stack[-1].append(value_844)
                value_845 = local_t2p_l11870_a2ee4cfb30_26
                if value_844 is None:
                    raise PortableFault(1, None)
                value_844.value = value_845
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_846 = local_t2p_l11868_3733262958_11.get()
                _stmt_stack[-1].append(value_846)
                value_847 = local_t2p_l11871_4e5845c15a_40
                if value_846 is None:
                    raise PortableFault(1, None)
                value_846.value = value_847
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_848 = local_t2p_l11860_9db8fcbb00_3.get()
                _stmt_stack[-1].append(value_848)
                if value_848 is None:
                    raise PortableFault(1, None)
                value_849 = value_848.get()
                _stmt_stack[-1].append(value_849)
                value_850 = (value_849._fields[1].get() if value_849._addressed & (1 << 1) else value_849._fields[1])
                value_851 = value_850 == "1"
                if value_851:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_852 = local_t2p_l11898_78ae3b2afc_436
                                local_t2p_l11923_e029c953b3_852 = value_852
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_854 = local_t2p_l11923_e029c953b3_852
                            value_855 = value_854 == 0.0
                            if value_855:
                                value_856 = "0"
                            else:
                                value_857 = local_t2p_l11923_e029c953b3_852
                                value_858 = _roots.keep(_t2p_float_text(value_857, 64, "Decimal"))
                                value_856 = value_858
                            value_859 = _roots.keep(value_856)
                        value_860 = "T2_BROWSER_RECOMPUTED " + value_859
                        value_861 = value_860 + "/"
                        with _roots.heap.scope_context:
                            try:
                                value_862 = local_t2p_l11858_8ab75dfc13_1.get()
                                if value_862 is None:
                                    raise PortableFault(1, None)
                                value_863 = value_862.get()
                                value_864 = (value_863._fields[1].get() if value_863._addressed & (1 << 1) else value_863._fields[1])
                                if value_864 is None:
                                    raise PortableFault(1, None)
                                value_865 = value_864.get()
                                value_866 = len(value_865.cells)
                                value_867 = int(value_866) & ((1 << 64) - 1)
                                value_868 = float(value_867)
                                local_t2p_l11924_be01e00bdf_868 = value_868
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_870 = local_t2p_l11924_be01e00bdf_868
                            value_871 = value_870 == 0.0
                            if value_871:
                                value_872 = "0"
                            else:
                                value_873 = local_t2p_l11924_be01e00bdf_868
                                value_874 = _roots.keep(_t2p_float_text(value_873, 64, "Decimal"))
                                value_872 = value_874
                            value_875 = _roots.keep(value_872)
                        value_876 = value_861 + value_875
                        value_877 = _roots.keep(value_876)
                        sys.stdout.write(" ".join([value_877]) + "\n")
                    except (_Return, _Thrown) as _stmt_error:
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
                value_878 = local_t2p_l11858_8ab75dfc13_1.get()
                _stmt_stack[-1].append(value_878)
                if value_878 is None:
                    raise PortableFault(1, None)
                value_879 = value_878.get()
                _stmt_stack[-1].append(value_879)
                value_880 = (value_879._fields[3].get() if value_879._addressed & (1 << 3) else value_879._fields[3])
                _stmt_stack[-1].append(value_880)
                value_881 = _storage._copy_722c8d56560652(value_880, False)
                _stmt_stack[-1].append(value_881)
                value_882 = _Cell(value_881)
                _stmt_stack[-1].append(value_882)
                value_883 = _Cell("images")
                _stmt_stack[-1].append(value_883)
                value_884 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_882, value_883)
                _stmt_stack[-1].append(value_884)
                local_t2p_l11925_84f575e9ae_884 = value_884
                _roots.scopes[-1].append(local_t2p_l11925_84f575e9ae_884)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_886 = _Cell("TAGC_FRAME_IMAGE_REFS")
                _stmt_stack[-1].append(value_886)
                value_887 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_886)
                _stmt_stack[-1].append(value_887)
                local_t2p_l11926_c3bb119db6_887 = value_887
                _roots.scopes[-1].append(local_t2p_l11926_c3bb119db6_887)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_889 = local_t2p_l11925_84f575e9ae_884
                value_890 = _storage._read_tag_722c8d56560652(value_889, _roots.operands[-1])
                value_891 = value_890 == 0
                if value_891:
                    try:
                        value_892 = local_t2p_l11901_53b43e1cfb_462
                        value_893 = value_892 + "],\"images\":[]"
                        local_t2p_l11901_53b43e1cfb_462 = value_893
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_894 = local_t2p_l11926_c3bb119db6_887
                        if value_894 is None:
                            raise PortableFault(1, None)
                        value_895 = value_894.get()
                        _stmt_stack[-1].append(value_895)
                        value_896 = (value_895._fields[0].get() if value_895._addressed & (1 << 0) else value_895._fields[0])
                        value_897 = value_896
                        if value_896:
                            value_898 = local_t2p_l11926_c3bb119db6_887
                            if value_898 is None:
                                raise PortableFault(1, None)
                            value_899 = value_898.get()
                            _stmt_stack[-1].append(value_899)
                            value_900 = (value_899._fields[1].get() if value_899._addressed & (1 << 1) else value_899._fields[1])
                            value_901 = value_900 == "1"
                            value_897 = value_901
                        if value_897:
                            _stmt_stack.append([])
                            try:
                                value_902 = local_t2p_l11901_53b43e1cfb_462
                                value_903 = local_t2p_l11925_84f575e9ae_884
                                value_904 = _storage._copy_722c8d56560652(value_903, False)
                                _stmt_stack[-1].append(value_904)
                                value_905 = _Cell(value_904)
                                _stmt_stack[-1].append(value_905)
                                value_906 = fn_t2p_rt_browser_presentation_ts_imageRefe_3549d448f7(state, value_905)
                                value_907 = "],\"image_refs\":" + value_906
                                value_908 = value_902 + value_907
                                local_t2p_l11901_53b43e1cfb_462 = value_908
                            except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_909 = local_t2p_l11925_84f575e9ae_884
                                    value_910 = _storage._copy_722c8d56560652(value_909, False)
                                    _stmt_stack[-1].append(value_910)
                                    value_911 = _Cell(value_910)
                                    _stmt_stack[-1].append(value_911)
                                    value_912 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_912)
                                    value_913 = _Cell(value_912)
                                    _stmt_stack[-1].append(value_913)
                                    value_914 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_914)
                                    value_915 = _Cell(value_914)
                                    _stmt_stack[-1].append(value_915)
                                    value_916 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf(state, value_911, value_913, value_915)
                                    _stmt_stack[-1].append(value_916)
                                    local_t2p_l11927_d97b58a674_916 = value_916
                                    _roots.scopes[-1].append(local_t2p_l11927_d97b58a674_916)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_918 = local_t2p_l11927_d97b58a674_916
                                    value_919 = _storage._read_tag_722c8d56560652(value_918, _roots.operands[-1])
                                    value_920 = value_919 != 4
                                    if value_920:
                                        def value_921():
                                            nonlocal local_t2p_l11870_a2ee4cfb30_26, local_t2p_l11871_4e5845c15a_40, local_t2p_l11872_63fcc6ba71_53, local_t2p_l11875_e94853f45c_81, local_t2p_l11876_ebf669575d_106, local_t2p_l11891_2078342b98_354, local_t2p_l11893_293d2d6344_364, local_t2p_l11898_78ae3b2afc_436, local_t2p_l11901_53b43e1cfb_462
                                            with _roots.heap.statement_context:
                                                value_922 = _Cell("t2p: document image catalog did not serialize")
                                                _stmt_stack[-1].append(value_922)
                                                value_923 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_922)
                                                _stmt_stack[-1].append(value_923)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_921()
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
                                    value_924 = local_t2p_l11901_53b43e1cfb_462
                                    value_925 = local_t2p_l11927_d97b58a674_916
                                    if value_925.tag != 4:
                                        raise PortableFault(1, None)
                                    value_926 = value_925._read(0)
                                    value_927 = "],\"images\":" + value_926
                                    value_928 = value_924 + value_927
                                    local_t2p_l11901_53b43e1cfb_462 = value_928
                                finally:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_929 = local_t2p_l11857_908c3fc4d6_0.get()
                _stmt_stack[-1].append(value_929)
                if value_929 is None:
                    raise PortableFault(1, None)
                value_930 = value_929.get()
                _stmt_stack[-1].append(value_930)
                value_931 = (value_930._fields[10].get() if value_930._addressed & (1 << 10) else value_930._fields[10])
                _stmt_stack[-1].append(value_931)
                if value_931 is None:
                    raise PortableFault(1, None)
                value_932 = value_931.get()
                _stmt_stack[-1].append(value_932)
                value_933 = (value_932._fields[5].get() if value_932._addressed & (1 << 5) else value_932._fields[5])
                value_934 = value_933
                if value_933:
                    value_935 = local_t2p_l11857_908c3fc4d6_0.get()
                    _stmt_stack[-1].append(value_935)
                    if value_935 is None:
                        raise PortableFault(1, None)
                    value_936 = value_935.get()
                    _stmt_stack[-1].append(value_936)
                    value_937 = (value_936._fields[10].get() if value_936._addressed & (1 << 10) else value_936._fields[10])
                    _stmt_stack[-1].append(value_937)
                    if value_937 is None:
                        raise PortableFault(1, None)
                    value_938 = value_937.get()
                    _stmt_stack[-1].append(value_938)
                    value_939 = (value_938._fields[3].get() if value_938._addressed & (1 << 3) else value_938._fields[3])
                    value_934 = value_939
                if value_934:
                    _stmt_stack.append([])
                    try:
                        value_940 = local_t2p_l11901_53b43e1cfb_462
                        with _roots.heap.scope_context:
                            try:
                                value_941 = local_t2p_l11857_908c3fc4d6_0.get()
                                if value_941 is None:
                                    raise PortableFault(1, None)
                                value_942 = value_941.get()
                                value_943 = (value_942._fields[10].get() if value_942._addressed & (1 << 10) else value_942._fields[10])
                                if value_943 is None:
                                    raise PortableFault(1, None)
                                value_944 = value_943.get()
                                value_945 = (value_944._fields[1].get() if value_944._addressed & (1 << 1) else value_944._fields[1])
                                local_t2p_l11928_442f022170_945 = value_945
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_947 = local_t2p_l11928_442f022170_945
                            value_948 = value_947 == 0.0
                            if value_948:
                                value_949 = "0"
                            else:
                                value_950 = local_t2p_l11928_442f022170_945
                                value_951 = _roots.keep(_t2p_float_text(value_950, 64, "Decimal"))
                                value_949 = value_951
                            value_952 = _roots.keep(value_949)
                        value_953 = ",\"focus\":{\"node\":" + value_952
                        value_954 = value_953 + ",\"active\":"
                        value_955 = local_t2p_l11857_908c3fc4d6_0.get()
                        _stmt_stack[-1].append(value_955)
                        if value_955 is None:
                            raise PortableFault(1, None)
                        value_956 = value_955.get()
                        _stmt_stack[-1].append(value_956)
                        value_957 = (value_956._fields[10].get() if value_956._addressed & (1 << 10) else value_956._fields[10])
                        _stmt_stack[-1].append(value_957)
                        if value_957 is None:
                            raise PortableFault(1, None)
                        value_958 = value_957.get()
                        _stmt_stack[-1].append(value_958)
                        value_959 = (value_958._fields[2].get() if value_958._addressed & (1 << 2) else value_958._fields[2])
                        if value_959:
                            value_960 = "true"
                        else:
                            value_960 = "false"
                        value_961 = value_954 + value_960
                        value_962 = value_961 + "}"
                        value_963 = value_940 + value_962
                        local_t2p_l11901_53b43e1cfb_462 = value_963
                    except (_Return, _Thrown) as _stmt_error:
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
                value_964 = local_t2p_l11861_c5c6468590_4.get()
                if value_964:
                    try:
                        value_965 = local_t2p_l11901_53b43e1cfb_462
                        value_966 = value_965 + ",\"inputSelection\":true"
                        local_t2p_l11901_53b43e1cfb_462 = value_966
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
                value_967 = local_t2p_l11901_53b43e1cfb_462
                value_968 = "T2_BROWSER_FRAME " + value_967
                value_969 = local_t2p_l11857_908c3fc4d6_0.get()
                _stmt_stack[-1].append(value_969)
                value_970 = _Cell(value_969)
                _stmt_stack[-1].append(value_970)
                value_971 = fn_t2p_rt_browser_presentation_ts_jsBrowser_1bf4c08309(state, value_970)
                value_972 = value_968 + value_971
                value_973 = value_972 + ",\"interactive\":false,\"application_ready\":false}"
                value_974 = _roots.keep(value_973)
                sys.stdout.write(" ".join([value_974]) + "\n")
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_presentation_ts_checked_1_5d5e6c6085(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_checked_1_5d5e6c6085"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_enabled_1_b7d8193062(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_enabled_1_b7d8193062"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_windowWid_e700135c0c(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_windowWid_e700135c0c"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 600.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_windowHei_520f55fe9e(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_windowHei_520f55fe9e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 700.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_title_164_bbd3d78f4a(state) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_title_164_bbd3d78f4a"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = ""
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_1adec4d501(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_1adec4d501"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_presentation_ts_checked_1_5d5e6c6085(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_276f342d19(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_276f342d19"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_presentation_ts_enabled_1_b7d8193062(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_05703b8d46(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_05703b8d46"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_presentation_ts_windowWid_e700135c0c(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_61ef7f5519(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_61ef7f5519"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_presentation_ts_windowHei_520f55fe9e(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_640e5bf011(state) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_640e5bf011"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_presentation_ts_title_164_bbd3d78f4a(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
