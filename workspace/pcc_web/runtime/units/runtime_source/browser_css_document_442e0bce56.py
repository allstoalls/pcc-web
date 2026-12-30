# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_css_document_ts_SheetBind_f283e8514c(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6373735f646f63756d656e745f7473_s536865657442696e64696e675f343135"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_href_fea45fa70a(self):
        return self._cell(1)

    @property
    def _slot_rel_68b076be5b(self):
        return self._cell(2)

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(3)

    @property
    def _slot_disabled_17eb3c0168(self):
        return self._cell(4)

_linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec = False
def fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, local_t2p_l0_f2d30b3280_0) -> str:
    "Generated function: fn_t2p_rt_browser_css_document_ts_text_503__834878fcec"
    global _linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l0_f2d30b3280_0.get()
                        if value_5.tag != 4:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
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
                value_7 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 1
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l0_f2d30b3280_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_10 = value_13
                if value_10:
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
                value_14 = _Cell("t2p: original stylesheet binding requires text")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
                _stmt_stack[-1].append(value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347 = False
def fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347"
    global _linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347, unit_3d0c4d3b503e, unit_683cb9785c52, unit_ac73ed8aef22, unit_bc6bfd611a40, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_web.runtime.units.runtime_source import browser_animation_css_045e3ced04 as unit_683cb9785c52
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2_2f5406a576_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("resources")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5_b0cb50bf84_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = _Vector([], 0)
                        local_t2p_l6_67104717c4_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l6_67104717c4_10)
                    value_13 = value_12
                local_t2p_l7_cf2c831fd4_13 = value_13
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l1_135d58562b_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                local_t2p_l8_73d7c64049_21 = value_21
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_21)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9_48b1474cb7_22 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10_bfb1783f2d_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l10_bfb1783f2d_23
                            value_26 = local_t2p_l3_4724bf89c3_2.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_25 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = -(1.0)
                                    local_t2p_l11_3de17e38ad_35 = value_35
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l12_ce5cecb714_36 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_38 = local_t2p_l12_ce5cecb714_36
                                                value_39 = local_t2p_l5_b0cb50bf84_8.get()
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = _Cell(value_39)
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_40)
                                                value_42 = value_38 < value_41
                                                value_43 = value_42
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_43:
                                                break
                                            try:
                                                def value_44():
                                                    nonlocal local_t2p_l10_bfb1783f2d_23, local_t2p_l11_3de17e38ad_35, local_t2p_l12_ce5cecb714_36
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_45 = local_t2p_l5_b0cb50bf84_8.get()
                                                            _stmt_stack[-1].append(value_45)
                                                            value_46 = _Cell(value_45)
                                                            _stmt_stack[-1].append(value_46)
                                                            value_47 = local_t2p_l12_ce5cecb714_36
                                                            value_48 = _Cell(value_47)
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_46, value_48)
                                                            _stmt_stack[-1].append(value_49)
                                                            local_t2p_l13_7c5e0b83ce_49 = value_49
                                                            _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_49)
                                                        with _roots.heap.statement_context:
                                                            value_51 = local_t2p_l13_7c5e0b83ce_49
                                                            value_52 = _Cell(value_51)
                                                            _stmt_stack[-1].append(value_52)
                                                            value_53 = _Cell("path")
                                                            _stmt_stack[-1].append(value_53)
                                                            value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = _Cell(value_54)
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_55)
                                                            value_57 = local_t2p_l3_4724bf89c3_2.get()
                                                            _stmt_stack[-1].append(value_57)
                                                            if value_57 is None:
                                                                raise PortableFault(1, None)
                                                            value_58 = value_57.get()
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                                                            _stmt_stack[-1].append(value_59)
                                                            if value_59 is None:
                                                                raise PortableFault(1, None)
                                                            value_60 = value_59.get()
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = local_t2p_l10_bfb1783f2d_23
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
                                                            value_65 = value_56 == value_64
                                                            value_66 = value_65
                                                            if value_65:
                                                                value_67 = local_t2p_l13_7c5e0b83ce_49
                                                                value_68 = _Cell(value_67)
                                                                _stmt_stack[-1].append(value_68)
                                                                value_69 = _Cell("rel")
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = _Cell(value_70)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_71)
                                                                value_73 = value_72 == "stylesheet"
                                                                value_66 = value_73
                                                            if value_66:
                                                                try:
                                                                    value_74 = local_t2p_l12_ce5cecb714_36
                                                                    local_t2p_l11_3de17e38ad_35 = value_74
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                value_44()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_75():
                                                    nonlocal local_t2p_l10_bfb1783f2d_23, local_t2p_l11_3de17e38ad_35, local_t2p_l12_ce5cecb714_36
                                                    try:
                                                        value_76 = local_t2p_l12_ce5cecb714_36
                                                        value_77 = value_76 + 1.0
                                                        local_t2p_l12_ce5cecb714_36 = value_77
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_75()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l11_3de17e38ad_35
                                    value_79 = value_78 < 0.0
                                    if value_79:
                                        def value_80():
                                            nonlocal local_t2p_l10_bfb1783f2d_23, local_t2p_l11_3de17e38ad_35
                                            _stmt_stack.append([])
                                            try:
                                                value_81 = _Cell("t2p: stylesheet root is not an original document request")
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_81)
                                                _stmt_stack[-1].append(value_82)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_80()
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
                                    value_83 = local_t2p_l5_b0cb50bf84_8.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l11_3de17e38ad_35
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_84, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    local_t2p_l14_1e0578a88a_87 = value_87
                                    _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_87)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l14_1e0578a88a_87
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell("node")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    local_t2p_l15_c11a0aeb31_92 = value_92
                                    _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l15_c11a0aeb31_92
                                    value_95 = value_94.tag
                                    value_96 = value_95 != 3
                                    if value_96:
                                        def value_97():
                                            nonlocal local_t2p_l10_bfb1783f2d_23, local_t2p_l11_3de17e38ad_35
                                            _stmt_stack.append([])
                                            try:
                                                value_98 = _Cell("t2p: stylesheet node identity missing")
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_98)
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
                                        value_97()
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
                                    value_100 = local_t2p_l7_cf2c831fd4_13
                                    if value_100 is None:
                                        raise PortableFault(1, None)
                                    value_101 = value_100.get()
                                    _stmt_stack[-1].append(value_101)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_102 = local_t2p_l15_c11a0aeb31_92
                                            if value_102.tag != 3:
                                                raise PortableFault(1, None)
                                            value_103 = value_102._read(0)
                                            value_104 = local_t2p_l8_73d7c64049_21
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = local_t2p_l15_c11a0aeb31_92
                                            if value_106.tag != 3:
                                                raise PortableFault(1, None)
                                            value_107 = value_106._read(0)
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell("href")
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_105, value_108, value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_111)
                                            value_113 = local_t2p_l8_73d7c64049_21
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = local_t2p_l15_c11a0aeb31_92
                                            if value_115.tag != 3:
                                                raise PortableFault(1, None)
                                            value_116 = value_115._read(0)
                                            value_117 = _Cell(value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _Cell("rel")
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_114, value_117, value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = _Cell(value_119)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_120)
                                            value_122 = local_t2p_l8_73d7c64049_21
                                            value_123 = _Cell(value_122)
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = local_t2p_l15_c11a0aeb31_92
                                            if value_124.tag != 3:
                                                raise PortableFault(1, None)
                                            value_125 = value_124._read(0)
                                            value_126 = _Cell(value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _Cell("media")
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_123, value_126, value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = _Cell(value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_129)
                                            value_131 = local_t2p_l8_73d7c64049_21
                                            value_132 = _Cell(value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = local_t2p_l15_c11a0aeb31_92
                                            if value_133.tag != 3:
                                                raise PortableFault(1, None)
                                            value_134 = value_133._read(0)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell("disabled")
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_132, value_135, value_136)
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_138)
                                            value_140 = _roots.keep(Type_t2p_rt_browser_css_document_ts_SheetBind_f283e8514c(value_103, value_112, value_121, value_130, value_139))
                                            local_t2p_l16_0ee134e0ea_140 = _roots.bind(_Cell(value_140))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_142 = _roots.keep(local_t2p_l16_0ee134e0ea_140)
                                        value_143 = value_142
                                    value_144 = value_101.capacity
                                    try:
                                        value_101.cells.append(_Cell(value_143))
                                        value_145 = len(value_101.cells)
                                        value_101.capacity = value_144 if value_145 <= value_144 else max(value_145, max(1, value_144 * 2))
                                        if value_101.capacity != value_144:
                                            value_101.owner = object()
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
                                    value_146 = local_t2p_l7_cf2c831fd4_13
                                    if value_146 is None:
                                        raise PortableFault(1, None)
                                    value_147 = value_146.get()
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = local_t2p_l10_bfb1783f2d_23
                                    value_149 = value_148
                                    if math.isnan(value_149):
                                        value_149 = 0
                                    elif math.isinf(value_149):
                                        value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                    else:
                                        value_149 = int(value_149)
                                    value_150 = int(value_149) & ((1 << 64) - 1)
                                    if value_150 < 0 or value_150 >= len(value_147.cells):
                                        raise PortableFault(1, None)
                                    value_151 = value_147.cells[value_150].get()
                                    _stmt_stack[-1].append(value_151)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_152 = value_151.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = (value_152._fields[3].get() if value_152._addressed & (1 << 3) else value_152._fields[3])
                                    value_154 = value_153 != ""
                                    value_155 = value_154
                                    if not value_154:
                                        value_156 = local_t2p_l8_73d7c64049_21
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = local_t2p_l15_c11a0aeb31_92
                                        if value_158.tag != 3:
                                            raise PortableFault(1, None)
                                        value_159 = value_158._read(0)
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _Cell("disabled")
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_157, value_160, value_161)
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = value_162.tag
                                        value_164 = value_163 != 1
                                        value_155 = value_164
                                    if value_155:
                                        def value_165():
                                            nonlocal local_t2p_l10_bfb1783f2d_23, local_t2p_l11_3de17e38ad_35
                                            _stmt_stack.append([])
                                            try:
                                                value_166 = _Cell("t2p: linked stylesheet media/disabled state needs its original owner")
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_166)
                                                _stmt_stack[-1].append(value_167)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_165()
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
                                value_168 = local_t2p_l10_bfb1783f2d_23
                                value_169 = value_168 + 1.0
                                local_t2p_l10_bfb1783f2d_23 = value_169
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
                value_170 = local_t2p_l7_cf2c831fd4_13
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l8_73d7c64049_21
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _roots.keep(local_t2p_l9_48b1474cb7_22)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                def value_176(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52(state, capture0, capture1, capture2)
                    def clone():
                        value_177 = capture0.get()
                        value_178 = _Cell(value_177)
                        value_179 = capture1.get()
                        value_180 = _Cell(value_179)
                        value_181 = capture2.get()
                        value_182 = _Cell(value_181)
                        return value_176(value_178, value_180, value_182)
                    return _Function(fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52, invoke, clone, state._function_code(fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52), (state, capture0, capture1, capture2,))
                value_183 = _roots.keep(value_176(value_171, value_173, value_175))
                local_t2p_l17_abcbcd630c_183 = value_183
                _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_183)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_185 = local_t2p_l17_abcbcd630c_183
                if value_185 is None:
                    raise PortableFault(1, None)
                value_186 = value_185.invoke()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_187 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l3_4724bf89c3_2.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = local_t2p_l4_683efe3e44_3.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = local_t2p_l17_abcbcd630c_183
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_683cb9785c52.fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb(state, value_188, value_190, value_192, value_194)
                _stmt_stack[-1].append(value_195)
                local_t2p_l18_8601e4b9fd_195 = value_195
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_195)
            except (_Return, _Thrown) as _stmt_error:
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
                value_197 = local_t2p_l8_73d7c64049_21
                if value_197 is None:
                    raise PortableFault(1, None)
                value_198 = value_197.get()
                value_199 = (value_198._fields[6].get() if value_198._addressed & (1 << 6) else value_198._fields[6])
                local_t2p_l19_4c1a73dcb3_199 = value_199
                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_199)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_201 = local_t2p_l8_73d7c64049_21
                if value_201 is None:
                    raise PortableFault(1, None)
                value_202 = value_201.get()
                value_203 = (value_202._fields[7].get() if value_202._addressed & (1 << 7) else value_202._fields[7])
                local_t2p_l20_414de710bd_203 = value_203
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_203)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_205 = None
                try:
                    value_207 = local_t2p_l8_73d7c64049_21
                    if value_207 is None:
                        raise PortableFault(1, None)
                    value_208 = value_207.get()
                    _stmt_stack[-1].append(value_208)
                    value_206 = value_208
                except PortableFault as value_209:
                    value_205 = value_209
                    value_206 = None
                value_210 = local_t2p_l7_cf2c831fd4_13
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _roots.keep(local_t2p_l9_48b1474cb7_22)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = local_t2p_l19_4c1a73dcb3_199
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                def value_216(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_217 = capture0.get()
                        value_218 = _Cell(value_217)
                        value_219 = capture1.get()
                        value_220 = _Cell(value_219)
                        value_221 = capture2.get()
                        value_222 = value_221.clone() if value_221 is not None else None
                        value_223 = _Cell(value_222)
                        return value_216(value_218, value_220, value_223)
                    return _Function(fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07, invoke, clone, state._function_code(fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07), (state, capture0, capture1, capture2,))
                value_224 = _roots.keep(value_216(value_211, value_213, value_215))
                if value_205 is not None:
                    raise value_205
                value_206._cell(6).value = value_224
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_225 = None
                try:
                    value_227 = local_t2p_l8_73d7c64049_21
                    if value_227 is None:
                        raise PortableFault(1, None)
                    value_228 = value_227.get()
                    _stmt_stack[-1].append(value_228)
                    value_226 = value_228
                except PortableFault as value_229:
                    value_225 = value_229
                    value_226 = None
                value_230 = local_t2p_l7_cf2c831fd4_13
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = local_t2p_l8_73d7c64049_21
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _roots.keep(local_t2p_l9_48b1474cb7_22)
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = local_t2p_l20_414de710bd_203
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                def value_238(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_239 = capture0.get()
                        value_240 = _Cell(value_239)
                        value_241 = capture1.get()
                        value_242 = _Cell(value_241)
                        value_243 = capture2.get()
                        value_244 = _Cell(value_243)
                        value_245 = capture3.get()
                        value_246 = value_245.clone() if value_245 is not None else None
                        value_247 = _Cell(value_246)
                        return value_238(value_240, value_242, value_244, value_247)
                    return _Function(fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7, invoke, clone, state._function_code(fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7), (state, capture0, capture1, capture2, capture3,))
                value_248 = _roots.keep(value_238(value_231, value_233, value_235, value_237))
                if value_225 is not None:
                    raise value_225
                value_226._cell(7).value = value_248
            except (_Return, _Thrown) as _stmt_error:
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
                value_249 = local_t2p_l18_8601e4b9fd_195
                _roots.operands[0].append(value_249)
                return value_249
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

_linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52 = False
def fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2) -> None:
    "Generated function: fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52"
    global _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52 = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l23_70c7383ef8_2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: dynamic stylesheet attachment requires its original load/lifecycle protocol")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
                        _stmt_stack[-1].append(value_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l24_80c640f929_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l24_80c640f929_7
                            value_10 = local_t2p_l21_5df930dc86_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l21_5df930dc86_0.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l24_80c640f929_7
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
                                    local_t2p_l25_e68f9c066f_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_22)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_24 = local_t2p_l25_e68f9c066f_22
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    local_t2p_l26_3953cfda15_26 = value_26
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l27_bbe1d21ecf_27 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_29 = local_t2p_l26_3953cfda15_26
                                            value_30 = value_29 >= 0.0
                                            value_31 = value_30
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_31:
                                            break
                                        try:
                                            def value_32():
                                                nonlocal local_t2p_l24_80c640f929_7, local_t2p_l26_3953cfda15_26, local_t2p_l27_bbe1d21ecf_27
                                                with _roots.heap.statement_context:
                                                    value_33 = local_t2p_l26_3953cfda15_26
                                                    value_34 = value_33 == 0.0
                                                    if value_34:
                                                        try:
                                                            local_t2p_l27_bbe1d21ecf_27 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_35 = local_t2p_l22_ac72df1520_1.get()
                                                    _stmt_stack[-1].append(value_35)
                                                    value_36 = _Cell(value_35)
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = local_t2p_l26_3953cfda15_26
                                                    value_38 = _Cell(value_37)
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_36, value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    if value_39 is None:
                                                        raise PortableFault(1, None)
                                                    value_40 = value_39.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = (value_40._fields[5].get() if value_40._addressed & (1 << 5) else value_40._fields[5])
                                                    local_t2p_l26_3953cfda15_26 = value_41
                                            value_32()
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
                                _stmt_stack.append([])
                                try:
                                    value_42 = local_t2p_l27_bbe1d21ecf_27
                                    value_43 = not (value_42)
                                    value_44 = value_43
                                    if not value_43:
                                        value_45 = local_t2p_l22_ac72df1520_1.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l25_e68f9c066f_22
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell("href")
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_46, value_50, value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_53)
                                        value_55 = local_t2p_l25_e68f9c066f_22
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                                        value_58 = value_54 != value_57
                                        value_44 = value_58
                                    value_59 = value_44
                                    if not value_44:
                                        value_60 = local_t2p_l22_ac72df1520_1.get()
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l25_e68f9c066f_22
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell("rel")
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_61, value_65, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_68)
                                        value_70 = local_t2p_l25_e68f9c066f_22
                                        if value_70 is None:
                                            raise PortableFault(1, None)
                                        value_71 = value_70.get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                                        value_73 = value_69 != value_72
                                        value_59 = value_73
                                    value_74 = value_59
                                    if not value_59:
                                        value_75 = local_t2p_l22_ac72df1520_1.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l25_e68f9c066f_22
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_78 = value_77.get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell("media")
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_76, value_80, value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_83)
                                        value_85 = local_t2p_l25_e68f9c066f_22
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
                                        value_88 = value_84 != value_87
                                        value_74 = value_88
                                    value_89 = value_74
                                    if not value_74:
                                        value_90 = local_t2p_l22_ac72df1520_1.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = local_t2p_l25_e68f9c066f_22
                                        if value_92 is None:
                                            raise PortableFault(1, None)
                                        value_93 = value_92.get()
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell("disabled")
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_91, value_95, value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = value_97.tag
                                        value_99 = value_98 != 1
                                        value_89 = value_99
                                    if value_89:
                                        def value_100():
                                            nonlocal local_t2p_l24_80c640f929_7, local_t2p_l26_3953cfda15_26, local_t2p_l27_bbe1d21ecf_27
                                            _stmt_stack.append([])
                                            try:
                                                value_101 = _Cell("t2p: dynamic stylesheet attachment requires its original load/lifecycle protocol")
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_101)
                                                _stmt_stack[-1].append(value_102)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_100()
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
                                value_103 = local_t2p_l24_80c640f929_7
                                value_104 = value_103 + 1.0
                                local_t2p_l24_80c640f929_7 = value_104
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

def fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4) -> None:
    "Generated function: fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07"
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l30_f4b3324412_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31_c45a39a612_3.get()
                value_8 = local_t2p_l32_adacdc6612_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l33_2273933e52_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l33_2273933e52_9
                            value_12 = local_t2p_l28_fa5f01525c_0.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l28_fa5f01525c_0.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l33_2273933e52_9
                                value_22 = value_21
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                value_27 = local_t2p_l31_c45a39a612_3.get()
                                value_28 = value_26 == value_27
                                value_29 = value_28
                                if value_28:
                                    value_30 = local_t2p_l32_adacdc6612_4.get()
                                    value_31 = value_30 == "href"
                                    value_32 = value_31
                                    if not value_31:
                                        value_33 = local_t2p_l32_adacdc6612_4.get()
                                        value_34 = value_33 == "rel"
                                        value_32 = value_34
                                    value_35 = value_32
                                    if not value_32:
                                        value_36 = local_t2p_l32_adacdc6612_4.get()
                                        value_37 = value_36 == "media"
                                        value_35 = value_37
                                    value_38 = value_35
                                    if not value_35:
                                        value_39 = local_t2p_l32_adacdc6612_4.get()
                                        value_40 = value_39 == "disabled"
                                        value_38 = value_40
                                    value_29 = value_38
                                if value_29:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l29_4c5d1997b2_1.get()
                                        _stmt_stack[-1].append(value_41)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_41.value = True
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
                                value_42 = local_t2p_l33_2273933e52_9
                                value_43 = value_42 + 1.0
                                local_t2p_l33_2273933e52_9 = value_43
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7 = False
def fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, local_t2p_l38_1ba6fabe56_4) -> None:
    "Generated function: fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7"
    global _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7 = True
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, local_t2p_l38_1ba6fabe56_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l37_91a9f6584d_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l38_1ba6fabe56_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_8 = value_6.invoke(value_7)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l39_f5e4bdac94_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l39_f5e4bdac94_8
                            value_11 = local_t2p_l34_ff37ecc8ca_0.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            try:
                                value_18 = local_t2p_l34_ff37ecc8ca_0.get()
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_20 = local_t2p_l39_f5e4bdac94_8
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                if value_22 < 0 or value_22 >= len(value_19.cells):
                                    raise PortableFault(1, None)
                                value_23 = value_19.cells[value_22].get()
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                local_t2p_l40_8779ef86a9_25 = value_25
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_27 = local_t2p_l40_8779ef86a9_25
                                        value_28 = value_27 >= 0.0
                                        value_29 = value_28
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_29:
                                        break
                                    try:
                                        def value_30():
                                            nonlocal local_t2p_l39_f5e4bdac94_8, local_t2p_l40_8779ef86a9_25
                                            with _roots.heap.statement_context:
                                                value_31 = local_t2p_l40_8779ef86a9_25
                                                value_32 = local_t2p_l38_1ba6fabe56_4.get()
                                                value_33 = value_31 == value_32
                                                if value_33:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l36_817f2a98e4_2.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        if value_34 is None:
                                                            raise PortableFault(1, None)
                                                        value_34.value = True
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_35 = local_t2p_l35_b2aa569bbd_1.get()
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = _Cell(value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = local_t2p_l40_8779ef86a9_25
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_36, value_38)
                                                _stmt_stack[-1].append(value_39)
                                                if value_39 is None:
                                                    raise PortableFault(1, None)
                                                value_40 = value_39.get()
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = (value_40._fields[5].get() if value_40._addressed & (1 << 5) else value_40._fields[5])
                                                local_t2p_l40_8779ef86a9_25 = value_41
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_30()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_42 = local_t2p_l39_f5e4bdac94_8
                                value_43 = value_42 + 1.0
                                local_t2p_l39_f5e4bdac94_8 = value_43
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
