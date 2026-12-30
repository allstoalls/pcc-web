# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_css_document_ts_SheetBind_f283e8514c(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663633373337333566363436663633373536643635366537343566373437335f733533363836353635373434323639366536343639366536373566333433313335"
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
def fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, local_t2p_l7210_3ff118c529_0) -> str:
    "Generated function: fn_t2p_rt_browser_css_document_ts_text_503__834878fcec"
    global _linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec = True
    with state._heap.frame(state, (local_t2p_l7210_3ff118c529_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7210_3ff118c529_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l7210_3ff118c529_0.get()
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
                value_7 = local_t2p_l7210_3ff118c529_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 1
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l7210_3ff118c529_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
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
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_14)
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
def fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347(state, local_t2p_l7211_1a11e9c42c_0, local_t2p_l7212_6c0840b09c_1, local_t2p_l7213_8f2cddc7e7_2, local_t2p_l7214_76c3a8b6b7_3):
    "Generated function: fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347"
    global _linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347, unit_683cb9785c52, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347:
        from pcc_web.runtime.units.runtime_source import browser_animation_css_045e3ced04 as unit_683cb9785c52
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347 = True
    with state._heap.frame(state, (local_t2p_l7211_1a11e9c42c_0, local_t2p_l7212_6c0840b09c_1, local_t2p_l7213_8f2cddc7e7_2, local_t2p_l7214_76c3a8b6b7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7212_6c0840b09c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("resources")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l7215_ee75b24c3c_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = _Vector([], 0)
                        local_t2p_l7216_78faad439f_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l7216_78faad439f_11)
                    value_14 = value_13
                local_t2p_l7217_7dc81bb82e_14 = value_14
                _roots.scopes[-1].append(local_t2p_l7217_7dc81bb82e_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l7211_1a11e9c42c_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                local_t2p_l7218_0fe87275ee_22 = value_22
                _roots.scopes[-1].append(local_t2p_l7218_0fe87275ee_22)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l7219_17965aac85_23 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7220_4f6a08324a_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_26 = local_t2p_l7220_4f6a08324a_24
                            value_27 = local_t2p_l7213_8f2cddc7e7_2.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = len(value_30.cells)
                            value_32 = int(value_31) & ((1 << 64) - 1)
                            value_33 = float(value_32)
                            value_34 = value_26 < value_33
                            value_35 = value_34
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_35:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_36 = -(1.0)
                                    local_t2p_l7221_a8a3d72d4b_36 = value_36
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l7222_48d0ba667d_37 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_39 = local_t2p_l7222_48d0ba667d_37
                                                value_40 = local_t2p_l7215_ee75b24c3c_9.get()
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = _storage._copy_722c8d56560652(value_40, False)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_42)
                                                value_44 = value_39 < value_43
                                                value_45 = value_44
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_45:
                                                break
                                            try:
                                                def value_46():
                                                    nonlocal local_t2p_l7220_4f6a08324a_24, local_t2p_l7221_a8a3d72d4b_36, local_t2p_l7222_48d0ba667d_37
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_47 = local_t2p_l7215_ee75b24c3c_9.get()
                                                            _stmt_stack[-1].append(value_47)
                                                            value_48 = _storage._copy_722c8d56560652(value_47, False)
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = _Cell(value_48)
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = local_t2p_l7222_48d0ba667d_37
                                                            value_51 = _Cell(value_50)
                                                            _stmt_stack[-1].append(value_51)
                                                            value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_49, value_51)
                                                            _stmt_stack[-1].append(value_52)
                                                            local_t2p_l7223_0705d3227c_52 = value_52
                                                            _roots.scopes[-1].append(local_t2p_l7223_0705d3227c_52)
                                                        with _roots.heap.statement_context:
                                                            value_54 = local_t2p_l7223_0705d3227c_52
                                                            value_55 = _storage._copy_722c8d56560652(value_54, False)
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = _Cell(value_55)
                                                            _stmt_stack[-1].append(value_56)
                                                            value_57 = _Cell("path")
                                                            _stmt_stack[-1].append(value_57)
                                                            value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, value_57)
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = _Cell(value_58)
                                                            _stmt_stack[-1].append(value_59)
                                                            value_60 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_59)
                                                            value_61 = local_t2p_l7213_8f2cddc7e7_2.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            if value_61 is None:
                                                                raise PortableFault(1, None)
                                                            value_62 = value_61.get()
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                                                            _stmt_stack[-1].append(value_63)
                                                            if value_63 is None:
                                                                raise PortableFault(1, None)
                                                            value_64 = value_63.get()
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = local_t2p_l7220_4f6a08324a_24
                                                            value_66 = value_65
                                                            if math.isnan(value_66):
                                                                value_66 = 0
                                                            elif math.isinf(value_66):
                                                                value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                                                            else:
                                                                value_66 = int(value_66)
                                                            value_67 = int(value_66) & ((1 << 64) - 1)
                                                            if value_67 < 0 or value_67 >= len(value_64.cells):
                                                                raise PortableFault(1, None)
                                                            value_68 = value_64.cells[value_67].get()
                                                            value_69 = value_60 == value_68
                                                            value_70 = value_69
                                                            if value_69:
                                                                value_71 = local_t2p_l7223_0705d3227c_52
                                                                value_72 = _storage._copy_722c8d56560652(value_71, False)
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = _Cell(value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = _Cell("rel")
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = _Cell(value_75)
                                                                _stmt_stack[-1].append(value_76)
                                                                value_77 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_76)
                                                                value_78 = value_77 == "stylesheet"
                                                                value_70 = value_78
                                                            if value_70:
                                                                try:
                                                                    value_79 = local_t2p_l7222_48d0ba667d_37
                                                                    local_t2p_l7221_a8a3d72d4b_36 = value_79
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                value_46()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_80():
                                                    nonlocal local_t2p_l7220_4f6a08324a_24, local_t2p_l7221_a8a3d72d4b_36, local_t2p_l7222_48d0ba667d_37
                                                    try:
                                                        value_81 = local_t2p_l7222_48d0ba667d_37
                                                        value_82 = value_81 + 1.0
                                                        local_t2p_l7222_48d0ba667d_37 = value_82
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_80()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l7221_a8a3d72d4b_36
                                    value_84 = value_83 < 0.0
                                    if value_84:
                                        def value_85():
                                            nonlocal local_t2p_l7220_4f6a08324a_24, local_t2p_l7221_a8a3d72d4b_36
                                            _stmt_stack.append([])
                                            try:
                                                value_86 = _Cell("t2p: stylesheet root is not an original document request")
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_86)
                                                _stmt_stack[-1].append(value_87)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_85()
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
                                    value_88 = local_t2p_l7215_ee75b24c3c_9.get()
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _storage._copy_722c8d56560652(value_88, False)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = local_t2p_l7221_a8a3d72d4b_36
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_90, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l7224_59fc93fe23_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l7224_59fc93fe23_93)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l7224_59fc93fe23_93
                                    value_96 = _storage._copy_722c8d56560652(value_95, False)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell("node")
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_97, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    local_t2p_l7225_bc64b4c100_99 = value_99
                                    _roots.scopes[-1].append(local_t2p_l7225_bc64b4c100_99)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l7225_bc64b4c100_99
                                    value_102 = _storage._read_tag_722c8d56560652(value_101, _roots.operands[-1])
                                    value_103 = value_102 != 3
                                    if value_103:
                                        def value_104():
                                            nonlocal local_t2p_l7220_4f6a08324a_24, local_t2p_l7221_a8a3d72d4b_36
                                            _stmt_stack.append([])
                                            try:
                                                value_105 = _Cell("t2p: stylesheet node identity missing")
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_105)
                                                _stmt_stack[-1].append(value_106)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_104()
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
                                    value_107 = local_t2p_l7217_7dc81bb82e_14
                                    if value_107 is None:
                                        raise PortableFault(1, None)
                                    value_108 = value_107.get()
                                    _stmt_stack[-1].append(value_108)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_109 = local_t2p_l7225_bc64b4c100_99
                                            if value_109.tag != 3:
                                                raise PortableFault(1, None)
                                            value_110 = value_109._read(0)
                                            value_111 = local_t2p_l7218_0fe87275ee_22
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = local_t2p_l7225_bc64b4c100_99
                                            if value_113.tag != 3:
                                                raise PortableFault(1, None)
                                            value_114 = value_113._read(0)
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell("href")
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_112, value_115, value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_118)
                                            value_120 = local_t2p_l7218_0fe87275ee_22
                                            value_121 = _Cell(value_120)
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = local_t2p_l7225_bc64b4c100_99
                                            if value_122.tag != 3:
                                                raise PortableFault(1, None)
                                            value_123 = value_122._read(0)
                                            value_124 = _Cell(value_123)
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell("rel")
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_121, value_124, value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _Cell(value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_127)
                                            value_129 = local_t2p_l7218_0fe87275ee_22
                                            value_130 = _Cell(value_129)
                                            _stmt_stack[-1].append(value_130)
                                            value_131 = local_t2p_l7225_bc64b4c100_99
                                            if value_131.tag != 3:
                                                raise PortableFault(1, None)
                                            value_132 = value_131._read(0)
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell("media")
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_130, value_133, value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell(value_135)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_136)
                                            value_138 = local_t2p_l7218_0fe87275ee_22
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = local_t2p_l7225_bc64b4c100_99
                                            if value_140.tag != 3:
                                                raise PortableFault(1, None)
                                            value_141 = value_140._read(0)
                                            value_142 = _Cell(value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell("disabled")
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_139, value_142, value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = _Cell(value_144)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_145)
                                            value_147 = _roots.keep(Type_t2p_rt_browser_css_document_ts_SheetBind_f283e8514c(value_110, value_119, value_128, value_137, value_146))
                                            local_t2p_l7226_e856636b2f_147 = _roots.bind(_Cell(value_147))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_149 = _roots.keep(local_t2p_l7226_e856636b2f_147)
                                        value_150 = value_149
                                    value_151 = value_108.capacity
                                    try:
                                        value_108.cells.append(_Cell(value_150))
                                        value_152 = len(value_108.cells)
                                        value_108.capacity = value_151 if value_152 <= value_151 else max(value_152, max(1, value_151 * 2))
                                        if value_108.capacity != value_151:
                                            value_108.owner = object()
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
                                    value_153 = local_t2p_l7217_7dc81bb82e_14
                                    if value_153 is None:
                                        raise PortableFault(1, None)
                                    value_154 = value_153.get()
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = local_t2p_l7220_4f6a08324a_24
                                    value_156 = value_155
                                    if math.isnan(value_156):
                                        value_156 = 0
                                    elif math.isinf(value_156):
                                        value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                                    else:
                                        value_156 = int(value_156)
                                    value_157 = int(value_156) & ((1 << 64) - 1)
                                    if value_157 < 0 or value_157 >= len(value_154.cells):
                                        raise PortableFault(1, None)
                                    value_158 = value_154.cells[value_157].get()
                                    _stmt_stack[-1].append(value_158)
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = (value_159._fields[3].get() if value_159._addressed & (1 << 3) else value_159._fields[3])
                                    value_161 = value_160 != ""
                                    value_162 = value_161
                                    if not value_161:
                                        value_163 = local_t2p_l7218_0fe87275ee_22
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = local_t2p_l7225_bc64b4c100_99
                                        if value_165.tag != 3:
                                            raise PortableFault(1, None)
                                        value_166 = value_165._read(0)
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = _Cell("disabled")
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_164, value_167, value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = value_169.tag
                                        value_171 = value_170 != 1
                                        value_162 = value_171
                                    if value_162:
                                        def value_172():
                                            nonlocal local_t2p_l7220_4f6a08324a_24, local_t2p_l7221_a8a3d72d4b_36
                                            _stmt_stack.append([])
                                            try:
                                                value_173 = _Cell("t2p: linked stylesheet media/disabled state needs its original owner")
                                                _stmt_stack[-1].append(value_173)
                                                value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_173)
                                                _stmt_stack[-1].append(value_174)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_172()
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
                                value_175 = local_t2p_l7220_4f6a08324a_24
                                value_176 = value_175 + 1.0
                                local_t2p_l7220_4f6a08324a_24 = value_176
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
                value_177 = local_t2p_l7217_7dc81bb82e_14
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l7218_0fe87275ee_22
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _roots.keep(local_t2p_l7219_17965aac85_23)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                def value_183(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52(state, capture0, capture1, capture2)
                    def clone():
                        value_184 = capture0.get()
                        value_185 = _Cell(value_184)
                        value_186 = capture1.get()
                        value_187 = _Cell(value_186)
                        value_188 = capture2.get()
                        value_189 = _Cell(value_188)
                        return value_183(value_185, value_187, value_189)
                    return _Function(fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52, invoke, clone, state._function_code(fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52), (state, capture0, capture1, capture2,))
                value_190 = _roots.keep(value_183(value_178, value_180, value_182))
                local_t2p_l7227_efeec548d1_190 = value_190
                _roots.scopes[-1].append(local_t2p_l7227_efeec548d1_190)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_192 = local_t2p_l7227_efeec548d1_190
                if value_192 is None:
                    raise PortableFault(1, None)
                value_193 = value_192.invoke()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_194 = local_t2p_l7211_1a11e9c42c_0.get()
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = local_t2p_l7213_8f2cddc7e7_2.get()
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = local_t2p_l7214_76c3a8b6b7_3.get()
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = local_t2p_l7227_efeec548d1_190
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_683cb9785c52.fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb(state, value_195, value_197, value_199, value_201)
                _stmt_stack[-1].append(value_202)
                local_t2p_l7228_c4401d79f6_202 = value_202
                _roots.scopes[-1].append(local_t2p_l7228_c4401d79f6_202)
            except (_Return, _Thrown) as _stmt_error:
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
                value_204 = local_t2p_l7218_0fe87275ee_22
                if value_204 is None:
                    raise PortableFault(1, None)
                value_205 = value_204.get()
                value_206 = (value_205._fields[6].get() if value_205._addressed & (1 << 6) else value_205._fields[6])
                local_t2p_l7229_f78b47c1aa_206 = value_206
                _roots.scopes[-1].append(local_t2p_l7229_f78b47c1aa_206)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_208 = local_t2p_l7218_0fe87275ee_22
                if value_208 is None:
                    raise PortableFault(1, None)
                value_209 = value_208.get()
                value_210 = (value_209._fields[7].get() if value_209._addressed & (1 << 7) else value_209._fields[7])
                local_t2p_l7230_bc9d521ebb_210 = value_210
                _roots.scopes[-1].append(local_t2p_l7230_bc9d521ebb_210)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_212 = None
                try:
                    value_214 = local_t2p_l7218_0fe87275ee_22
                    if value_214 is None:
                        raise PortableFault(1, None)
                    value_215 = value_214.get()
                    _stmt_stack[-1].append(value_215)
                    value_213 = value_215
                except PortableFault as value_216:
                    value_212 = value_216
                    value_213 = None
                value_217 = local_t2p_l7217_7dc81bb82e_14
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = _roots.keep(local_t2p_l7219_17965aac85_23)
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = local_t2p_l7229_f78b47c1aa_206
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                def value_223(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_224 = capture0.get()
                        value_225 = _Cell(value_224)
                        value_226 = capture1.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture2.get()
                        value_229 = value_228.clone() if value_228 is not None else None
                        value_230 = _Cell(value_229)
                        return value_223(value_225, value_227, value_230)
                    return _Function(fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07, invoke, clone, state._function_code(fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07), (state, capture0, capture1, capture2,))
                value_231 = _roots.keep(value_223(value_218, value_220, value_222))
                if value_212 is not None:
                    raise value_212
                value_213._cell(6).value = value_231
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_232 = None
                try:
                    value_234 = local_t2p_l7218_0fe87275ee_22
                    if value_234 is None:
                        raise PortableFault(1, None)
                    value_235 = value_234.get()
                    _stmt_stack[-1].append(value_235)
                    value_233 = value_235
                except PortableFault as value_236:
                    value_232 = value_236
                    value_233 = None
                value_237 = local_t2p_l7217_7dc81bb82e_14
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = local_t2p_l7218_0fe87275ee_22
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = _roots.keep(local_t2p_l7219_17965aac85_23)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = local_t2p_l7230_bc9d521ebb_210
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                def value_245(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_246 = capture0.get()
                        value_247 = _Cell(value_246)
                        value_248 = capture1.get()
                        value_249 = _Cell(value_248)
                        value_250 = capture2.get()
                        value_251 = _Cell(value_250)
                        value_252 = capture3.get()
                        value_253 = value_252.clone() if value_252 is not None else None
                        value_254 = _Cell(value_253)
                        return value_245(value_247, value_249, value_251, value_254)
                    return _Function(fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7, invoke, clone, state._function_code(fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7), (state, capture0, capture1, capture2, capture3,))
                value_255 = _roots.keep(value_245(value_238, value_240, value_242, value_244))
                if value_232 is not None:
                    raise value_232
                value_233._cell(7).value = value_255
            except (_Return, _Thrown) as _stmt_error:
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
                value_256 = local_t2p_l7228_c4401d79f6_202
                _roots.operands[0].append(value_256)
                return value_256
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
def fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52(state, local_t2p_l7231_99f46aafd5_0, local_t2p_l7232_ba525b2220_1, local_t2p_l7233_7cf1dede9e_2) -> None:
    "Generated function: fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52"
    global _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52 = True
    with state._heap.frame(state, (local_t2p_l7231_99f46aafd5_0, local_t2p_l7232_ba525b2220_1, local_t2p_l7233_7cf1dede9e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7233_7cf1dede9e_2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: dynamic stylesheet attachment requires its original load/lifecycle protocol")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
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
                    local_t2p_l7234_7edd4e3d81_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l7234_7edd4e3d81_7
                            value_10 = local_t2p_l7231_99f46aafd5_0.get()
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
                                    value_17 = local_t2p_l7231_99f46aafd5_0.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l7234_7edd4e3d81_7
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
                                    local_t2p_l7235_5e4041d979_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l7235_5e4041d979_22)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_24 = local_t2p_l7235_5e4041d979_22
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    local_t2p_l7236_63bb624412_26 = value_26
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l7237_fcb86d4a55_27 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_29 = local_t2p_l7236_63bb624412_26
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
                                                nonlocal local_t2p_l7234_7edd4e3d81_7, local_t2p_l7236_63bb624412_26, local_t2p_l7237_fcb86d4a55_27
                                                with _roots.heap.statement_context:
                                                    value_33 = local_t2p_l7236_63bb624412_26
                                                    value_34 = value_33 == 0.0
                                                    if value_34:
                                                        try:
                                                            local_t2p_l7237_fcb86d4a55_27 = True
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
                                                    value_35 = local_t2p_l7232_ba525b2220_1.get()
                                                    _stmt_stack[-1].append(value_35)
                                                    value_36 = _Cell(value_35)
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = local_t2p_l7236_63bb624412_26
                                                    value_38 = _Cell(value_37)
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_36, value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    if value_39 is None:
                                                        raise PortableFault(1, None)
                                                    value_40 = value_39.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = (value_40._fields[5].get() if value_40._addressed & (1 << 5) else value_40._fields[5])
                                                    local_t2p_l7236_63bb624412_26 = value_41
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
                                    value_42 = local_t2p_l7237_fcb86d4a55_27
                                    value_43 = not (value_42)
                                    value_44 = value_43
                                    if not value_43:
                                        value_45 = local_t2p_l7232_ba525b2220_1.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l7235_5e4041d979_22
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
                                        value_55 = local_t2p_l7235_5e4041d979_22
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                                        value_58 = value_54 != value_57
                                        value_44 = value_58
                                    value_59 = value_44
                                    if not value_44:
                                        value_60 = local_t2p_l7232_ba525b2220_1.get()
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l7235_5e4041d979_22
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
                                        value_70 = local_t2p_l7235_5e4041d979_22
                                        if value_70 is None:
                                            raise PortableFault(1, None)
                                        value_71 = value_70.get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                                        value_73 = value_69 != value_72
                                        value_59 = value_73
                                    value_74 = value_59
                                    if not value_59:
                                        value_75 = local_t2p_l7232_ba525b2220_1.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l7235_5e4041d979_22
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
                                        value_85 = local_t2p_l7235_5e4041d979_22
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
                                        value_88 = value_84 != value_87
                                        value_74 = value_88
                                    value_89 = value_74
                                    if not value_74:
                                        value_90 = local_t2p_l7232_ba525b2220_1.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = local_t2p_l7235_5e4041d979_22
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
                                            nonlocal local_t2p_l7234_7edd4e3d81_7, local_t2p_l7236_63bb624412_26, local_t2p_l7237_fcb86d4a55_27
                                            _stmt_stack.append([])
                                            try:
                                                value_101 = _Cell("t2p: dynamic stylesheet attachment requires its original load/lifecycle protocol")
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_101)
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
                                value_103 = local_t2p_l7234_7edd4e3d81_7
                                value_104 = value_103 + 1.0
                                local_t2p_l7234_7edd4e3d81_7 = value_104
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

def fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07(state, local_t2p_l7238_f05eaaae13_0, local_t2p_l7239_fed4d00f90_1, local_t2p_l7240_258fbce07f_2, local_t2p_l7241_b5addc4f08_3, local_t2p_l7242_d3d0cbcde4_4) -> None:
    "Generated function: fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07"
    with state._heap.frame(state, (local_t2p_l7238_f05eaaae13_0, local_t2p_l7239_fed4d00f90_1, local_t2p_l7240_258fbce07f_2, local_t2p_l7241_b5addc4f08_3, local_t2p_l7242_d3d0cbcde4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7240_258fbce07f_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7241_b5addc4f08_3.get()
                value_8 = local_t2p_l7242_d3d0cbcde4_4.get()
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
                    local_t2p_l7243_916ff4543d_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l7243_916ff4543d_9
                            value_12 = local_t2p_l7238_f05eaaae13_0.get()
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
                                value_19 = local_t2p_l7238_f05eaaae13_0.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l7243_916ff4543d_9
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
                                value_27 = local_t2p_l7241_b5addc4f08_3.get()
                                value_28 = value_26 == value_27
                                value_29 = value_28
                                if value_28:
                                    value_30 = local_t2p_l7242_d3d0cbcde4_4.get()
                                    value_31 = value_30 == "href"
                                    value_32 = value_31
                                    if not value_31:
                                        value_33 = local_t2p_l7242_d3d0cbcde4_4.get()
                                        value_34 = value_33 == "rel"
                                        value_32 = value_34
                                    value_35 = value_32
                                    if not value_32:
                                        value_36 = local_t2p_l7242_d3d0cbcde4_4.get()
                                        value_37 = value_36 == "media"
                                        value_35 = value_37
                                    value_38 = value_35
                                    if not value_35:
                                        value_39 = local_t2p_l7242_d3d0cbcde4_4.get()
                                        value_40 = value_39 == "disabled"
                                        value_38 = value_40
                                    value_29 = value_38
                                if value_29:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l7239_fed4d00f90_1.get()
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
                                value_42 = local_t2p_l7243_916ff4543d_9
                                value_43 = value_42 + 1.0
                                local_t2p_l7243_916ff4543d_9 = value_43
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
def fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7(state, local_t2p_l7244_93ec0a55f9_0, local_t2p_l7245_7a959b7409_1, local_t2p_l7246_51bf5d24ae_2, local_t2p_l7247_80ada56a8c_3, local_t2p_l7248_0654b6ec94_4) -> None:
    "Generated function: fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7"
    global _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7 = True
    with state._heap.frame(state, (local_t2p_l7244_93ec0a55f9_0, local_t2p_l7245_7a959b7409_1, local_t2p_l7246_51bf5d24ae_2, local_t2p_l7247_80ada56a8c_3, local_t2p_l7248_0654b6ec94_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7247_80ada56a8c_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7248_0654b6ec94_4.get()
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
                    local_t2p_l7249_dd361b0902_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l7249_dd361b0902_8
                            value_11 = local_t2p_l7244_93ec0a55f9_0.get()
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
                                value_18 = local_t2p_l7244_93ec0a55f9_0.get()
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_20 = local_t2p_l7249_dd361b0902_8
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
                                local_t2p_l7250_5e32d59d6a_25 = value_25
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_27 = local_t2p_l7250_5e32d59d6a_25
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
                                            nonlocal local_t2p_l7249_dd361b0902_8, local_t2p_l7250_5e32d59d6a_25
                                            with _roots.heap.statement_context:
                                                value_31 = local_t2p_l7250_5e32d59d6a_25
                                                value_32 = local_t2p_l7248_0654b6ec94_4.get()
                                                value_33 = value_31 == value_32
                                                if value_33:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l7246_51bf5d24ae_2.get()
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
                                                value_35 = local_t2p_l7245_7a959b7409_1.get()
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = _Cell(value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = local_t2p_l7250_5e32d59d6a_25
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_36, value_38)
                                                _stmt_stack[-1].append(value_39)
                                                if value_39 is None:
                                                    raise PortableFault(1, None)
                                                value_40 = value_39.get()
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = (value_40._fields[5].get() if value_40._addressed & (1 << 5) else value_40._fields[5])
                                                local_t2p_l7250_5e32d59d6a_25 = value_41
                                            except (_Return, _Thrown) as _stmt_error:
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
                                value_42 = local_t2p_l7249_dd361b0902_8
                                value_43 = value_42 + 1.0
                                local_t2p_l7249_dd361b0902_8 = value_43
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
