# Generated Python functions and control flow; no executable IR payload.
from pcc_web.runtime import _css_access
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333733373335663733363536633635363337343666373237333566373437335f733433373337333537363536393637363837343566333533383332"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_ids_23466067f6(self):
        return self._cell(0)

    @property
    def _slot_classes_7b3bb6b022(self):
        return self._cell(1)

    @property
    def _slot_types_8d8460221b(self):
        return self._cell(2)

class Type_t2p_rt_css_selectors_ts_CssSelectorObser_57451bbd36(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333733373335663733363536633635363337343666373237333566373437335f7334333733373335333635366336353633373436663732346636323733363537323736363137343639366636653566333633353330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_known_7117fff2d0(self):
        return self._cell(0)

    @property
    def _slot_hover_7c8b29e7dc(self):
        return self._cell(1)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(2)

    @property
    def _slot_focusVisible_87d80ce457(self):
        return self._cell(3)

    @property
    def _slot_active_9687961165(self):
        return self._cell(4)

class Type_t2p_rt_css_selectors_ts_CssAttributeRead_043c748b95(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333733373335663733363536633635363337343666373237333566373437335f73343337333733343137343734373236393632373537343635353236353631363435663333333833323338"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(2)

class Type_t2p_rt_css_selectors_ts_CssSelectorReads_7cf978a4b0(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333733373335663733363536633635363337343666373237333566373437335f73343337333733353336353663363536333734366637323532363536313634373335663333333933303333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_subject_a9491f4c1b(self):
        return self._cell(0)

    @property
    def _slot_attributes_f1b4db36f9(self):
        return self._cell(1)

    @property
    def _slot_structure_520cdb563b(self):
        return self._cell(2)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(3)

def fn_t2p_rt_css_selectors_ts_cssMatchesObserv_ad8a4dd80e(state, local_t2p_l6806_ca46072295_0, local_t2p_l6807_a4d7f47e20_1, local_t2p_l6808_87d40909a6_2, local_t2p_l6809_a453298f2a_3, local_t2p_l6810_c1a854c1f2_4) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatchesObserv_ad8a4dd80e"
    with state._heap.frame(state, (local_t2p_l6806_ca46072295_0, local_t2p_l6807_a4d7f47e20_1, local_t2p_l6808_87d40909a6_2, local_t2p_l6809_a453298f2a_3, local_t2p_l6810_c1a854c1f2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.get()
                local_t2p_l6811_64d30caa9b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l6811_64d30caa9b_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = local_t2p_l6810_c1a854c1f2_4.get()
                state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.value = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l6806_ca46072295_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l6807_a4d7f47e20_1.get()
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l6808_87d40909a6_2.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l6809_a453298f2a_3.get()
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = fn_t2p_rt_css_selectors_ts_cssMatches_12936_582201f75b(state, value_12, value_14, value_16, value_18)
                            raise _Return(value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_10:
                        raise
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            try:
                                value_20 = local_t2p_l6811_64d30caa9b_6
                                state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.value = value_20
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_css_selectors_ts_cssMatchesPlaceh_24c2b6e0bc = False
def fn_t2p_rt_css_selectors_ts_cssMatchesPlaceh_24c2b6e0bc(state, local_t2p_l6812_49004186e3_0, local_t2p_l6813_7708a5b4cc_1, local_t2p_l6814_120dcfa35e_2, local_t2p_l6815_0b981bce99_3, local_t2p_l6816_7529567886_4) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatchesPlaceh_24c2b6e0bc"
    global _linked_fn_t2p_rt_css_selectors_ts_cssMatchesPlaceh_24c2b6e0bc, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_cssMatchesPlaceh_24c2b6e0bc:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_cssMatchesPlaceh_24c2b6e0bc = True
    with state._heap.frame(state, (local_t2p_l6812_49004186e3_0, local_t2p_l6813_7708a5b4cc_1, local_t2p_l6814_120dcfa35e_2, local_t2p_l6815_0b981bce99_3, local_t2p_l6816_7529567886_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6814_120dcfa35e_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6815_0b981bce99_3.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
                local_t2p_l6817_2fe45827bb_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l6817_2fe45827bb_12
                value_15 = value_14 != "input"
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l6817_2fe45827bb_12
                    value_18 = value_17 != "textarea"
                    value_16 = value_18
                if value_16:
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
                value_19 = local_t2p_l6814_120dcfa35e_2.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                value_22 = value_21 != "no-quirks"
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("t2p: CSS selector matching requires the admitted document mode")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_23)
                        _stmt_stack[-1].append(value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l6812_49004186e3_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6813_7708a5b4cc_1.get()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("type")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_26, value_28, value_29)
                value_31 = value_30 != "Selector"
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("t2p: native CSS selector node missing")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_32)
                        _stmt_stack[-1].append(value_33)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l6812_49004186e3_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l6812_49004186e3_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l6813_7708a5b4cc_1.get()
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("children")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_37, value_39, value_40)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_35, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l6818_243a5d8203_43 = value_43
                _roots.scopes[-1].append(local_t2p_l6818_243a5d8203_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l6818_243a5d8203_43
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                value_47 = len(value_46.cells)
                value_48 = int(value_47) & ((1 << 64) - 1)
                value_49 = float(value_48)
                value_50 = value_49 - 1.0
                local_t2p_l6819_bb07bc6744_50 = value_50
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l6819_bb07bc6744_50
                value_53 = value_52 < 0.0
                value_54 = value_53
                if not value_53:
                    value_55 = local_t2p_l6812_49004186e3_0.get()
                    _stmt_stack[-1].append(value_55)
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l6818_243a5d8203_43
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l6819_bb07bc6744_50
                    value_60 = value_59
                    if math.isnan(value_60):
                        value_60 = 0
                    elif math.isinf(value_60):
                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                    else:
                        value_60 = int(value_60)
                    value_61 = int(value_60) & ((1 << 64) - 1)
                    if value_61 < 0 or value_61 >= len(value_58.cells):
                        raise PortableFault(1, None)
                    value_62 = value_58.cells[value_61].get()
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell("type")
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_56, value_63, value_64)
                    value_66 = value_65 != "PseudoElementSelector"
                    value_54 = value_66
                value_67 = value_54
                if not value_54:
                    value_68 = local_t2p_l6812_49004186e3_0.get()
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l6818_243a5d8203_43
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l6819_bb07bc6744_50
                    value_73 = value_72
                    if math.isnan(value_73):
                        value_73 = 0
                    elif math.isinf(value_73):
                        value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                    else:
                        value_73 = int(value_73)
                    value_74 = int(value_73) & ((1 << 64) - 1)
                    if value_74 < 0 or value_74 >= len(value_71.cells):
                        raise PortableFault(1, None)
                    value_75 = value_71.cells[value_74].get()
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = _Cell("name")
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_69, value_76, value_77)
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_79)
                    value_81 = value_80 != "placeholder"
                    value_67 = value_81
                if value_67:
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
                value_82 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.get()
                local_t2p_l6820_6a3d3c128f_82 = value_82
                _roots.scopes[-1].append(local_t2p_l6820_6a3d3c128f_82)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_84 = local_t2p_l6816_7529567886_4.get()
                state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.value = value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_87 = local_t2p_l6812_49004186e3_0.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l6818_243a5d8203_43
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l6819_bb07bc6744_50
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l6814_120dcfa35e_2.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l6815_0b981bce99_3.get()
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971(state, value_88, value_90, value_92, value_94, value_96)
                            raise _Return(value_97)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_86:
                        raise
                except BaseException as value_86:
                    value_85 = value_86
                if not isinstance(value_85, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_85):
                            try:
                                value_98 = local_t2p_l6820_6a3d3c128f_82
                                state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.value = value_98
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_86:
                        value_85 = value_86
                if value_85 is not None:
                    raise value_85
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_css_selectors_ts_cssWeightGreater_cb7df98b4c(state, local_t2p_l6821_1eaa99e19c_0, local_t2p_l6822_aa0f9aacb9_1) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssWeightGreater_cb7df98b4c"
    with state._heap.frame(state, (local_t2p_l6821_1eaa99e19c_0, local_t2p_l6822_aa0f9aacb9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6821_1eaa99e19c_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = local_t2p_l6822_aa0f9aacb9_1.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = value_5 != value_8
                if value_9:
                    value_11 = local_t2p_l6821_1eaa99e19c_0.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    value_14 = local_t2p_l6822_aa0f9aacb9_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    value_17 = value_13 > value_16
                    value_10 = value_17
                else:
                    value_18 = local_t2p_l6821_1eaa99e19c_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = local_t2p_l6822_aa0f9aacb9_1.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    value_24 = value_20 != value_23
                    if value_24:
                        value_26 = local_t2p_l6821_1eaa99e19c_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                        value_29 = local_t2p_l6822_aa0f9aacb9_1.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                        value_32 = value_28 > value_31
                        value_25 = value_32
                    else:
                        value_33 = local_t2p_l6821_1eaa99e19c_0.get()
                        _stmt_stack[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                        value_36 = local_t2p_l6822_aa0f9aacb9_1.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                        value_39 = value_35 > value_38
                        value_25 = value_39
                    value_10 = value_25
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4 = False
def fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4(state, local_t2p_l6823_91562e375a_0) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4"
    global _linked_fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4 = True
    with state._heap.frame(state, (local_t2p_l6823_91562e375a_0,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.identifier(local_t2p_l6823_91562e375a_0)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l6823_91562e375a_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l6824_ca104b7fde_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l6824_ca104b7fde_5)
                    value_8 = value_7
                local_t2p_l6825_d96861518c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6825_d96861518c_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l6826_c23bd00ae7_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l6826_c23bd00ae7_9
                            value_12 = local_t2p_l6825_d96861518c_8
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
                                value_19 = local_t2p_l6825_d96861518c_8
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l6826_c23bd00ae7_9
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
                                value_25 = value_24 == 92.0
                                value_26 = value_25
                                if not value_25:
                                    value_27 = local_t2p_l6825_d96861518c_8
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l6826_c23bd00ae7_9
                                    value_30 = value_29
                                    if math.isnan(value_30):
                                        value_30 = 0
                                    elif math.isinf(value_30):
                                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                    else:
                                        value_30 = int(value_30)
                                    value_31 = int(value_30) & ((1 << 64) - 1)
                                    if value_31 < 0 or value_31 >= len(value_28.cells):
                                        raise PortableFault(1, None)
                                    value_32 = value_28.cells[value_31].get()
                                    value_33 = value_32 == 124.0
                                    value_26 = value_33
                                if value_26:
                                    with _roots.heap.statement_context:
                                        value_34 = _Cell("t2p: escaped or namespace CSS selectors require their original matching profile")
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_34)
                                        _stmt_stack[-1].append(value_35)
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
                                value_36 = local_t2p_l6826_c23bd00ae7_9
                                value_37 = value_36 + 1.0
                                local_t2p_l6826_c23bd00ae7_9 = value_37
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
                value_38 = local_t2p_l6823_91562e375a_0.get()
                return value_38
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

def fn_t2p_rt_css_selectors_ts_whitespace_2669__60cee4343c(state, local_t2p_l6827_f977132f52_0) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_whitespace_2669__60cee4343c"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6827_f977132f52_0.get()
            value_3 = value_2 == 9.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l6827_f977132f52_0.get()
                value_6 = value_5 == 10.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l6827_f977132f52_0.get()
                value_9 = value_8 == 12.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l6827_f977132f52_0.get()
                value_12 = value_11 == 13.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l6827_f977132f52_0.get()
                value_15 = value_14 == 32.0
                value_13 = value_15
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6827_f977132f52_0, _leaf_result))

def fn_t2p_rt_css_selectors_ts_word_2778____ad9da1da7a(state, local_t2p_l6828_596c9e205f_0, local_t2p_l6829_005a089469_1) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_word_2778____ad9da1da7a"
    with state._heap.frame(state, (local_t2p_l6828_596c9e205f_0, local_t2p_l6829_005a089469_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.word(local_t2p_l6828_596c9e205f_0, local_t2p_l6829_005a089469_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l6828_596c9e205f_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l6830_211b71c97b_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l6830_211b71c97b_6)
                    value_9 = value_8
                local_t2p_l6831_ce62b7d49a_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6831_ce62b7d49a_9)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l6832_5570d807cd_10 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6833_e4e0868792_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l6833_e4e0868792_11
                            value_14 = local_t2p_l6831_ce62b7d49a_9
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 <= value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l6833_e4e0868792_11
                                value_22 = local_t2p_l6831_ce62b7d49a_9
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = len(value_23.cells)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                value_26 = float(value_25)
                                value_27 = value_21 == value_26
                                value_28 = value_27
                                if not value_27:
                                    value_29 = local_t2p_l6831_ce62b7d49a_9
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l6833_e4e0868792_11
                                    value_32 = value_31
                                    if math.isnan(value_32):
                                        value_32 = 0
                                    elif math.isinf(value_32):
                                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                    else:
                                        value_32 = int(value_32)
                                    value_33 = int(value_32) & ((1 << 64) - 1)
                                    if value_33 < 0 or value_33 >= len(value_30.cells):
                                        raise PortableFault(1, None)
                                    value_34 = value_30.cells[value_33].get()
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = fn_t2p_rt_css_selectors_ts_whitespace_2669__60cee4343c(state, value_35)
                                    value_28 = value_36
                                if value_28:
                                    with _roots.heap.statement_context:
                                        value_37 = local_t2p_l6833_e4e0868792_11
                                        value_38 = local_t2p_l6832_5570d807cd_10
                                        value_39 = value_37 > value_38
                                        value_40 = value_39
                                        if value_39:
                                            value_41 = local_t2p_l6831_ce62b7d49a_9
                                            if value_41 is None:
                                                raise PortableFault(1, None)
                                            value_42 = value_41.get()
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = local_t2p_l6832_5570d807cd_10
                                            value_44 = value_43
                                            if math.isnan(value_44):
                                                value_44 = 0
                                            elif math.isinf(value_44):
                                                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                            else:
                                                value_44 = int(value_44)
                                            value_45 = int(value_44) & ((1 << 64) - 1)
                                            value_46 = local_t2p_l6833_e4e0868792_11
                                            value_47 = value_46
                                            if math.isnan(value_47):
                                                value_47 = 0
                                            elif math.isinf(value_47):
                                                value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                            else:
                                                value_47 = int(value_47)
                                            value_48 = int(value_47) & ((1 << 64) - 1)
                                            if value_45 < 0 or value_48 < value_45 or value_48 > len(value_42.cells):
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_49 = _roots.keep(bytearray())
                                            for value_50 in range(value_45, value_48):
                                                value_51 = _roots.keep(value_42.cells[value_50].get())
                                                if not (0 <= value_51 <= 65535) or int(value_51) != value_51:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_52 = int(value_51)
                                                value_49.append(value_52 & 255)
                                                value_49.append(value_52 >> 8)
                                            try:
                                                value_53 = value_49.decode('utf-16-le')
                                            except UnicodeDecodeError:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_54 = local_t2p_l6829_005a089469_1.get()
                                            value_55 = value_53 == value_54
                                            value_40 = value_55
                                        if value_40:
                                            def value_56():
                                                nonlocal local_t2p_l6832_5570d807cd_10, local_t2p_l6833_e4e0868792_11
                                                with _roots.heap.statement_context:
                                                    raise _Return(True)
                                            value_56()
                                        else:
                                            pass
                                    try:
                                        value_57 = local_t2p_l6833_e4e0868792_11
                                        value_58 = value_57 + 1.0
                                        local_t2p_l6832_5570d807cd_10 = value_58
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
                                value_59 = local_t2p_l6833_e4e0868792_11
                                value_60 = value_59 + 1.0
                                local_t2p_l6833_e4e0868792_11 = value_60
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
                return False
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

def fn_t2p_rt_css_selectors_ts_part_3054____d1ea59529e(state, local_t2p_l6834_27c2f6f4a2_0, local_t2p_l6835_b282450e60_1, local_t2p_l6836_b59aacb286_2) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_part_3054____d1ea59529e"
    with state._heap.frame(state, (local_t2p_l6834_27c2f6f4a2_0, local_t2p_l6835_b282450e60_1, local_t2p_l6836_b59aacb286_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6836_b59aacb286_2.get()
                value_5 = value_4 == "="
                if value_5:
                    try:
                        value_6 = local_t2p_l6834_27c2f6f4a2_0.get()
                        value_7 = local_t2p_l6835_b282450e60_1.get()
                        value_8 = value_6 == value_7
                        return value_8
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
                value_9 = local_t2p_l6836_b59aacb286_2.get()
                value_10 = value_9 == "~="
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l6835_b282450e60_1.get()
                        value_12 = value_11 != ""
                        value_13 = value_12
                        if value_12:
                            value_14 = local_t2p_l6834_27c2f6f4a2_0.get()
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l6835_b282450e60_1.get()
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = fn_t2p_rt_css_selectors_ts_word_2778____ad9da1da7a(state, value_15, value_17)
                            value_13 = value_18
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
                        value_19 = local_t2p_l6834_27c2f6f4a2_0.get()
                        value_20 = value_19.encode('utf-16-le')
                        def value_21(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_22 = value_21(value_20)
                        local_t2p_l6837_2e3117e447_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l6837_2e3117e447_22)
                    value_25 = value_24
                local_t2p_l6838_d01bb9bb8c_25 = _roots.bind(_Cell(value_25))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_27 = local_t2p_l6835_b282450e60_1.get()
                        value_28 = value_27.encode('utf-16-le')
                        def value_29(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_30 = value_29(value_28)
                        local_t2p_l6839_302f9c3791_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l6839_302f9c3791_30)
                    value_33 = value_32
                local_t2p_l6840_d19d45e9ab_33 = _roots.bind(_Cell(value_33))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l6840_d19d45e9ab_33.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = len(value_36.cells)
                value_38 = int(value_37) & ((1 << 64) - 1)
                value_39 = float(value_38)
                value_40 = value_39 == 0.0
                if value_40:
                    try:
                        value_41 = local_t2p_l6836_b59aacb286_2.get()
                        value_42 = value_41 == "|="
                        value_43 = value_42
                        if value_42:
                            value_44 = local_t2p_l6838_d01bb9bb8c_25.get()
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            value_46 = len(value_45.cells)
                            value_47 = int(value_46) & ((1 << 64) - 1)
                            value_48 = float(value_47)
                            value_49 = value_48 == 0.0
                            value_50 = value_49
                            if not value_49:
                                value_51 = local_t2p_l6838_d01bb9bb8c_25.get()
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                value_53 = 0.0
                                if math.isnan(value_53):
                                    value_53 = 0
                                elif math.isinf(value_53):
                                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                else:
                                    value_53 = int(value_53)
                                value_54 = int(value_53) & ((1 << 64) - 1)
                                if value_54 < 0 or value_54 >= len(value_52.cells):
                                    raise PortableFault(1, None)
                                value_55 = value_52.cells[value_54].get()
                                value_56 = value_55 == 45.0
                                value_50 = value_56
                            value_43 = value_50
                        return value_43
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
                value_57 = local_t2p_l6840_d19d45e9ab_33.get()
                _stmt_stack[-1].append(value_57)
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _stmt_stack[-1].append(value_58)
                value_59 = len(value_58.cells)
                value_60 = int(value_59) & ((1 << 64) - 1)
                value_61 = float(value_60)
                value_62 = local_t2p_l6838_d01bb9bb8c_25.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = len(value_63.cells)
                value_65 = int(value_64) & ((1 << 64) - 1)
                value_66 = float(value_65)
                value_67 = value_61 > value_66
                if value_67:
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
            try:
                local_t2p_l6841_6fb87f4140_67 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_69 = local_t2p_l6838_d01bb9bb8c_25.get()
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = len(value_70.cells)
                value_72 = int(value_71) & ((1 << 64) - 1)
                value_73 = float(value_72)
                value_74 = local_t2p_l6840_d19d45e9ab_33.get()
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                value_76 = len(value_75.cells)
                value_77 = int(value_76) & ((1 << 64) - 1)
                value_78 = float(value_77)
                value_79 = value_73 - value_78
                local_t2p_l6842_6a1ce12894_79 = value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l6836_b59aacb286_2.get()
                value_82 = value_81 == "^="
                value_83 = value_82
                if not value_82:
                    value_84 = local_t2p_l6836_b59aacb286_2.get()
                    value_85 = value_84 == "|="
                    value_83 = value_85
                if value_83:
                    try:
                        local_t2p_l6842_6a1ce12894_79 = 0.0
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
                value_86 = local_t2p_l6836_b59aacb286_2.get()
                value_87 = value_86 == "$="
                if value_87:
                    try:
                        value_88 = local_t2p_l6842_6a1ce12894_79
                        local_t2p_l6841_6fb87f4140_67 = value_88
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
                value_89 = local_t2p_l6842_6a1ce12894_79
                value_90 = value_89 < 0.0
                if value_90:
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
                    value_91 = local_t2p_l6841_6fb87f4140_67
                    local_t2p_l6843_050d438111_91 = value_91
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_93 = local_t2p_l6843_050d438111_91
                            value_94 = local_t2p_l6842_6a1ce12894_79
                            value_95 = value_93 <= value_94
                            value_96 = value_95
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_96:
                            break
                        try:
                            try:
                                local_t2p_l6844_c32c7366e1_96 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l6845_2aa9ada94a_97 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_99 = local_t2p_l6845_2aa9ada94a_97
                                            value_100 = local_t2p_l6840_d19d45e9ab_33.get()
                                            if value_100 is None:
                                                raise PortableFault(1, None)
                                            value_101 = value_100.get()
                                            value_102 = len(value_101.cells)
                                            value_103 = int(value_102) & ((1 << 64) - 1)
                                            value_104 = float(value_103)
                                            value_105 = value_99 < value_104
                                            value_106 = value_105
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_106:
                                            break
                                        try:
                                            def value_107():
                                                nonlocal local_t2p_l6841_6fb87f4140_67, local_t2p_l6842_6a1ce12894_79, local_t2p_l6843_050d438111_91, local_t2p_l6844_c32c7366e1_96, local_t2p_l6845_2aa9ada94a_97
                                                with _roots.heap.statement_context:
                                                    value_108 = local_t2p_l6838_d01bb9bb8c_25.get()
                                                    _stmt_stack[-1].append(value_108)
                                                    if value_108 is None:
                                                        raise PortableFault(1, None)
                                                    value_109 = value_108.get()
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = local_t2p_l6843_050d438111_91
                                                    value_111 = local_t2p_l6845_2aa9ada94a_97
                                                    value_112 = value_110 + value_111
                                                    value_113 = value_112
                                                    if math.isnan(value_113):
                                                        value_113 = 0
                                                    elif math.isinf(value_113):
                                                        value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                                                    else:
                                                        value_113 = int(value_113)
                                                    value_114 = int(value_113) & ((1 << 64) - 1)
                                                    if value_114 < 0 or value_114 >= len(value_109.cells):
                                                        raise PortableFault(1, None)
                                                    value_115 = value_109.cells[value_114].get()
                                                    value_116 = local_t2p_l6840_d19d45e9ab_33.get()
                                                    _stmt_stack[-1].append(value_116)
                                                    if value_116 is None:
                                                        raise PortableFault(1, None)
                                                    value_117 = value_116.get()
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = local_t2p_l6845_2aa9ada94a_97
                                                    value_119 = value_118
                                                    if math.isnan(value_119):
                                                        value_119 = 0
                                                    elif math.isinf(value_119):
                                                        value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                                    else:
                                                        value_119 = int(value_119)
                                                    value_120 = int(value_119) & ((1 << 64) - 1)
                                                    if value_120 < 0 or value_120 >= len(value_117.cells):
                                                        raise PortableFault(1, None)
                                                    value_121 = value_117.cells[value_120].get()
                                                    value_122 = value_115 != value_121
                                                    if value_122:
                                                        try:
                                                            local_t2p_l6844_c32c7366e1_96 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_107()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_123():
                                                nonlocal local_t2p_l6841_6fb87f4140_67, local_t2p_l6842_6a1ce12894_79, local_t2p_l6843_050d438111_91, local_t2p_l6844_c32c7366e1_96, local_t2p_l6845_2aa9ada94a_97
                                                try:
                                                    value_124 = local_t2p_l6845_2aa9ada94a_97
                                                    value_125 = value_124 + 1.0
                                                    local_t2p_l6845_2aa9ada94a_97 = value_125
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_123()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l6844_c32c7366e1_96
                                value_127 = value_126
                                if value_126:
                                    value_128 = local_t2p_l6836_b59aacb286_2.get()
                                    value_129 = value_128 != "|="
                                    value_130 = value_129
                                    if not value_129:
                                        value_131 = local_t2p_l6838_d01bb9bb8c_25.get()
                                        _stmt_stack[-1].append(value_131)
                                        if value_131 is None:
                                            raise PortableFault(1, None)
                                        value_132 = value_131.get()
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = len(value_132.cells)
                                        value_134 = int(value_133) & ((1 << 64) - 1)
                                        value_135 = float(value_134)
                                        value_136 = local_t2p_l6840_d19d45e9ab_33.get()
                                        _stmt_stack[-1].append(value_136)
                                        if value_136 is None:
                                            raise PortableFault(1, None)
                                        value_137 = value_136.get()
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = len(value_137.cells)
                                        value_139 = int(value_138) & ((1 << 64) - 1)
                                        value_140 = float(value_139)
                                        value_141 = value_135 == value_140
                                        value_130 = value_141
                                    value_142 = value_130
                                    if not value_130:
                                        value_143 = local_t2p_l6838_d01bb9bb8c_25.get()
                                        _stmt_stack[-1].append(value_143)
                                        if value_143 is None:
                                            raise PortableFault(1, None)
                                        value_144 = value_143.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = local_t2p_l6840_d19d45e9ab_33.get()
                                        _stmt_stack[-1].append(value_145)
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = len(value_146.cells)
                                        value_148 = int(value_147) & ((1 << 64) - 1)
                                        value_149 = float(value_148)
                                        value_150 = value_149
                                        if math.isnan(value_150):
                                            value_150 = 0
                                        elif math.isinf(value_150):
                                            value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                        else:
                                            value_150 = int(value_150)
                                        value_151 = int(value_150) & ((1 << 64) - 1)
                                        if value_151 < 0 or value_151 >= len(value_144.cells):
                                            raise PortableFault(1, None)
                                        value_152 = value_144.cells[value_151].get()
                                        value_153 = value_152 == 45.0
                                        value_142 = value_153
                                    value_127 = value_142
                                if value_127:
                                    try:
                                        return True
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
                                value_154 = local_t2p_l6843_050d438111_91
                                value_155 = value_154 + 1.0
                                local_t2p_l6843_050d438111_91 = value_155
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
                return False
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

_linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_36_d6a2c380e3 = False
def fn_t2p_rt_css_selectors_ts_stringOrEmpty_36_d6a2c380e3(state, local_t2p_l6846_5f9d776ff1_0, local_t2p_l6847_d4cb0b0844_1) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_stringOrEmpty_36_d6a2c380e3"
    global _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_36_d6a2c380e3, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_36_d6a2c380e3:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_36_d6a2c380e3 = True
    with state._heap.frame(state, (local_t2p_l6846_5f9d776ff1_0, local_t2p_l6847_d4cb0b0844_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6847_d4cb0b0844_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l6846_5f9d776ff1_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l6847_d4cb0b0844_1.get()
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_7, value_9)
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    value_13 = value_12 == "null"
                    value_5 = value_13
                if value_5:
                    value_14 = ""
                else:
                    value_15 = local_t2p_l6846_5f9d776ff1_0.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l6847_d4cb0b0844_1.get()
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35(state, value_16, value_18)
                    value_14 = value_19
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

_linked_fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d = False
def fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, local_t2p_l6848_fe46c7a976_0, local_t2p_l6849_4a55a1f446_1):
    "Generated function: fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d"
    global _linked_fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d = True
    with state._heap.frame(state, (local_t2p_l6848_fe46c7a976_0, local_t2p_l6849_4a55a1f446_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = value_5 >= 0.0
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l6849_4a55a1f446_1.get()
                    value_9 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                    value_12 = value_8 != value_11
                    value_7 = value_12
                if value_7:
                    try:
                        local_t2p_l6850_4eb19e63ca_12 = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l6851_650b3bd10b_13 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_15 = local_t2p_l6851_650b3bd10b_13
                                    value_16 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = len(value_19.cells)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    value_22 = float(value_21)
                                    value_23 = value_15 < value_22
                                    value_24 = value_23
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_24:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_25 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                                        _stmt_stack[-1].append(value_25)
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                                        _stmt_stack[-1].append(value_27)
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = local_t2p_l6851_650b3bd10b_13
                                        value_30 = value_29
                                        if math.isnan(value_30):
                                            value_30 = 0
                                        elif math.isinf(value_30):
                                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                        else:
                                            value_30 = int(value_30)
                                        value_31 = int(value_30) & ((1 << 64) - 1)
                                        if value_31 < 0 or value_31 >= len(value_28.cells):
                                            raise PortableFault(1, None)
                                        value_32 = value_28.cells[value_31].get()
                                        value_33 = local_t2p_l6849_4a55a1f446_1.get()
                                        value_34 = value_32 == value_33
                                        if value_34:
                                            def value_35():
                                                nonlocal local_t2p_l6850_4eb19e63ca_12, local_t2p_l6851_650b3bd10b_13
                                                try:
                                                    local_t2p_l6850_4eb19e63ca_12 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    raise _Break()
                                            value_35()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_36 = local_t2p_l6851_650b3bd10b_13
                                        value_37 = value_36 + 1.0
                                        local_t2p_l6851_650b3bd10b_13 = value_37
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
                        value_38 = local_t2p_l6850_4eb19e63ca_12
                        value_39 = not (value_38)
                        if value_39:
                            _stmt_stack.append([])
                            try:
                                value_40 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l6849_4a55a1f446_1.get()
                                value_45 = value_43.capacity
                                try:
                                    value_43.cells.append(_Cell(value_44))
                                    value_46 = len(value_43.cells)
                                    value_43.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                                    if value_43.capacity != value_45:
                                        value_43.owner = object()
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
                value_47 = local_t2p_l6848_fe46c7a976_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6849_4a55a1f446_1.get()
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_48, value_50)
                _stmt_stack[-1].append(value_51)
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_css_selectors_ts_cssWithSelectorR_f0c7655d4e(state, local_t2p_l6852_0b1d09b7a6_0, local_t2p_l6853_422f8b7709_1) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssWithSelectorR_f0c7655d4e"
    with state._heap.frame(state, (local_t2p_l6852_0b1d09b7a6_0, local_t2p_l6853_422f8b7709_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                local_t2p_l6854_977c4b5eed_3 = value_3
                _roots.scopes[-1].append(local_t2p_l6854_977c4b5eed_3)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l6852_0b1d09b7a6_0.get()
                state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.value = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_8 = local_t2p_l6853_422f8b7709_1.get()
                            _stmt_stack[-1].append(value_8)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.invoke()
                            raise _Return(value_9)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_7:
                        raise
                except BaseException as value_7:
                    value_6 = value_7
                if not isinstance(value_6, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_6):
                            try:
                                value_10 = local_t2p_l6854_977c4b5eed_3
                                state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.value = value_10
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_7:
                        value_6 = value_7
                if value_6 is not None:
                    raise value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994 = False
def fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994(state, local_t2p_l6855_b4459d1b30_0, local_t2p_l6856_5c000134b8_1, local_t2p_l6857_6be4b83921_2):
    "Generated function: fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994"
    global _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994 = True
    with state._heap.frame(state, (local_t2p_l6855_b4459d1b30_0, local_t2p_l6856_5c000134b8_1, local_t2p_l6857_6be4b83921_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = value_6 >= 0.0
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l6856_5c000134b8_1.get()
                    value_10 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    value_13 = value_9 != value_12
                    value_8 = value_13
                if value_8:
                    try:
                        local_t2p_l6858_75ef1eec5f_13 = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l6859_30f5a11ef5_14 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_16 = local_t2p_l6859_30f5a11ef5_14
                                    value_17 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = len(value_20.cells)
                                    value_22 = int(value_21) & ((1 << 64) - 1)
                                    value_23 = float(value_22)
                                    value_24 = value_16 < value_23
                                    value_25 = value_24
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_25:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_26 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                                            if value_26 is None:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.get()
                                            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                            if value_28 is None:
                                                raise PortableFault(1, None)
                                            value_29 = value_28.get()
                                            value_30 = local_t2p_l6859_30f5a11ef5_14
                                            value_31 = value_30
                                            if math.isnan(value_31):
                                                value_31 = 0
                                            elif math.isinf(value_31):
                                                value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                            else:
                                                value_31 = int(value_31)
                                            value_32 = int(value_31) & ((1 << 64) - 1)
                                            if value_32 < 0 or value_32 >= len(value_29.cells):
                                                raise PortableFault(1, None)
                                            value_33 = value_29.cells[value_32].get()
                                            local_t2p_l6860_ff414e7be3_33 = value_33
                                            _roots.scopes[-1].append(local_t2p_l6860_ff414e7be3_33)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_35 = local_t2p_l6860_ff414e7be3_33
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                            value_38 = local_t2p_l6856_5c000134b8_1.get()
                                            value_39 = value_37 == value_38
                                            value_40 = value_39
                                            if value_39:
                                                value_41 = local_t2p_l6860_ff414e7be3_33
                                                if value_41 is None:
                                                    raise PortableFault(1, None)
                                                value_42 = value_41.get()
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                                value_44 = local_t2p_l6857_6be4b83921_2.get()
                                                value_45 = value_43 == value_44
                                                value_40 = value_45
                                            if value_40:
                                                def value_46():
                                                    nonlocal local_t2p_l6858_75ef1eec5f_13, local_t2p_l6859_30f5a11ef5_14
                                                    try:
                                                        local_t2p_l6858_75ef1eec5f_13 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                value_46()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_47 = local_t2p_l6859_30f5a11ef5_14
                                        value_48 = value_47 + 1.0
                                        local_t2p_l6859_30f5a11ef5_14 = value_48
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
                        value_49 = local_t2p_l6858_75ef1eec5f_13
                        value_50 = not (value_49)
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_51 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                                _stmt_stack[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_55 = local_t2p_l6856_5c000134b8_1.get()
                                        value_56 = local_t2p_l6857_6be4b83921_2.get()
                                        value_57 = local_t2p_l6855_b4459d1b30_0.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l6856_5c000134b8_1.get()
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = local_t2p_l6857_6be4b83921_2.get()
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, value_58, value_60, value_62)
                                        value_64 = _roots.keep(Type_t2p_rt_css_selectors_ts_CssAttributeRead_043c748b95(value_55, value_56, value_63))
                                        local_t2p_l6861_ae56a6d3d8_64 = _roots.bind(_Cell(value_64))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_66 = _roots.keep(local_t2p_l6861_ae56a6d3d8_64)
                                    value_67 = value_66
                                value_68 = value_54.capacity
                                try:
                                    value_54.cells.append(_Cell(value_67))
                                    value_69 = len(value_54.cells)
                                    value_54.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                                    if value_54.capacity != value_68:
                                        value_54.owner = object()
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l6855_b4459d1b30_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l6856_5c000134b8_1.get()
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l6857_6be4b83921_2.get()
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_71, value_73, value_75)
                _stmt_stack[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_css_selectors_ts_cssControlState__530a1e0426 = False
def fn_t2p_rt_css_selectors_ts_cssControlState__530a1e0426(state, local_t2p_l6862_049693bd2f_0, local_t2p_l6863_d04c00a4e6_1) -> float:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssControlState__530a1e0426"
    global _linked_fn_t2p_rt_css_selectors_ts_cssControlState__530a1e0426, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_cssControlState__530a1e0426:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_cssControlState__530a1e0426 = True
    with state._heap.frame(state, (local_t2p_l6862_049693bd2f_0, local_t2p_l6863_d04c00a4e6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6862_049693bd2f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6863_d04c00a4e6_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d, invoke, clone, state._function_code(fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1, argument2):
                        return fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994, invoke, clone, state._function_code(fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomControlState_770dbd94bb(state, value_4, value_6, value_9, value_12)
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

_linked_fn_t2p_rt_css_selectors_ts_attribute_5299___1ba2321a16 = False
def fn_t2p_rt_css_selectors_ts_attribute_5299___1ba2321a16(state, local_t2p_l6864_4371ae1702_0, local_t2p_l6865_fae74069cf_1, local_t2p_l6866_a640483569_2, local_t2p_l6867_b71aa2c55e_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_attribute_5299___1ba2321a16"
    global _linked_fn_t2p_rt_css_selectors_ts_attribute_5299___1ba2321a16, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_attribute_5299___1ba2321a16:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_attribute_5299___1ba2321a16 = True
    with state._heap.frame(state, (local_t2p_l6864_4371ae1702_0, local_t2p_l6865_fae74069cf_1, local_t2p_l6866_a640483569_2, local_t2p_l6867_b71aa2c55e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6864_4371ae1702_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6864_4371ae1702_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6865_fae74069cf_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("name")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_8, value_10, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("name")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_6, value_13, value_14)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4(state, value_16)
                local_t2p_l6868_bd134ac26d_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6866_a640483569_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6867_b71aa2c55e_3.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6866_a640483569_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l6867_b71aa2c55e_3.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_24, value_26)
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
                value_30 = value_29 == "http://www.w3.org/1999/xhtml"
                if value_30:
                    value_32 = local_t2p_l6868_bd134ac26d_17
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_33)
                    value_31 = value_34
                else:
                    value_35 = local_t2p_l6868_bd134ac26d_17
                    value_31 = value_35
                value_36 = _Cell(value_31)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994(state, value_20, value_22, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l6869_9fa1138ca1_37 = value_37
                _roots.scopes[-1].append(local_t2p_l6869_9fa1138ca1_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l6869_9fa1138ca1_37
                value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                value_41 = value_40 != 4
                if value_41:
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
                value_42 = local_t2p_l6864_4371ae1702_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l6864_4371ae1702_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l6865_fae74069cf_1.get()
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("matcher")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_45, value_47, value_48)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = fn_t2p_rt_css_selectors_ts_stringOrEmpty_36_d6a2c380e3(state, value_43, value_50)
                local_t2p_l6870_a6bfa773f8_51 = value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l6870_a6bfa773f8_51
                value_54 = value_53 == ""
                if value_54:
                    try:
                        return True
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
                value_55 = local_t2p_l6864_4371ae1702_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6865_fae74069cf_1.get()
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("value")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_56, value_58, value_59)
                local_t2p_l6871_30e6b50404_60 = value_60
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l6864_4371ae1702_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l6871_30e6b50404_60
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("type")
                _stmt_stack[-1].append(value_66)
                value_67 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_63, value_65, value_66)
                local_t2p_l6872_ef08b3e76a_67 = value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l6864_4371ae1702_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l6871_30e6b50404_60
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l6872_ef08b3e76a_67
                value_74 = value_73 == "String"
                if value_74:
                    value_75 = "value"
                else:
                    value_75 = "name"
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_70, value_72, value_76)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4(state, value_78)
                local_t2p_l6873_faea520b1a_79 = value_79
            except (_Return, _Thrown) as _stmt_error:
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
                value_81 = local_t2p_l6869_9fa1138ca1_37
                if value_81.tag != 4:
                    raise PortableFault(1, None)
                value_82 = value_81._read(0)
                local_t2p_l6874_093cd58b12_82 = value_82
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l6864_4371ae1702_0.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l6864_4371ae1702_0.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l6865_fae74069cf_1.get()
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("flags")
                _stmt_stack[-1].append(value_90)
                value_91 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_87, value_89, value_90)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = fn_t2p_rt_css_selectors_ts_stringOrEmpty_36_d6a2c380e3(state, value_85, value_92)
                local_t2p_l6875_56b59789bc_93 = value_93
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l6875_56b59789bc_93
                value_96 = value_95 == "i"
                value_97 = value_96
                if not value_96:
                    value_98 = local_t2p_l6875_56b59789bc_93
                    value_99 = value_98 == "I"
                    value_97 = value_99
                if value_97:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l6874_093cd58b12_82
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_101)
                        local_t2p_l6874_093cd58b12_82 = value_102
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l6873_faea520b1a_79
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_104)
                        local_t2p_l6873_faea520b1a_79 = value_105
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l6875_56b59789bc_93
                        value_107 = value_106 != ""
                        value_108 = value_107
                        if value_107:
                            value_109 = local_t2p_l6875_56b59789bc_93
                            value_110 = value_109 != "s"
                            value_108 = value_110
                        value_111 = value_108
                        if value_108:
                            value_112 = local_t2p_l6875_56b59789bc_93
                            value_113 = value_112 != "S"
                            value_111 = value_113
                        if value_111:
                            _stmt_stack.append([])
                            try:
                                value_114 = _Cell("t2p: CSS attribute comparison flags require their native profile")
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_114)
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_116 = local_t2p_l6870_a6bfa773f8_51
                value_117 = value_116 != "="
                value_118 = value_117
                if value_117:
                    value_119 = local_t2p_l6870_a6bfa773f8_51
                    value_120 = value_119 != "~="
                    value_118 = value_120
                value_121 = value_118
                if value_118:
                    value_122 = local_t2p_l6870_a6bfa773f8_51
                    value_123 = value_122 != "|="
                    value_121 = value_123
                value_124 = value_121
                if value_121:
                    value_125 = local_t2p_l6870_a6bfa773f8_51
                    value_126 = value_125 != "^="
                    value_124 = value_126
                value_127 = value_124
                if value_124:
                    value_128 = local_t2p_l6870_a6bfa773f8_51
                    value_129 = value_128 != "$="
                    value_127 = value_129
                value_130 = value_127
                if value_127:
                    value_131 = local_t2p_l6870_a6bfa773f8_51
                    value_132 = value_131 != "*="
                    value_130 = value_132
                if value_130:
                    _stmt_stack.append([])
                    try:
                        value_133 = _Cell("t2p: unknown native CSS attribute matcher")
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_133)
                        _stmt_stack[-1].append(value_134)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_135 = local_t2p_l6874_093cd58b12_82
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l6873_faea520b1a_79
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l6870_a6bfa773f8_51
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = fn_t2p_rt_css_selectors_ts_part_3054____d1ea59529e(state, value_136, value_138, value_140)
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

_linked_fn_t2p_rt_css_selectors_ts_simple_6332____3f4be0950c = False
def fn_t2p_rt_css_selectors_ts_simple_6332____3f4be0950c(state, local_t2p_l6876_a18496cc25_0, local_t2p_l6877_0dfc253d02_1, local_t2p_l6878_83334cf74f_2, local_t2p_l6879_4eee3bd5b5_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_simple_6332____3f4be0950c"
    global _linked_fn_t2p_rt_css_selectors_ts_simple_6332____3f4be0950c, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_simple_6332____3f4be0950c:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_simple_6332____3f4be0950c = True
    with state._heap.frame(state, (local_t2p_l6876_a18496cc25_0, local_t2p_l6877_0dfc253d02_1, local_t2p_l6878_83334cf74f_2, local_t2p_l6879_4eee3bd5b5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6878_83334cf74f_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6879_4eee3bd5b5_3.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6880_f1efe11b72_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6876_a18496cc25_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6877_0dfc253d02_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("type")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_12, value_14, value_15)
                local_t2p_l6881_1792e28af6_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l6881_1792e28af6_16
                value_19 = value_18 == "TypeSelector"
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l6876_a18496cc25_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l6877_0dfc253d02_1.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("name")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_21, value_23, value_24)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4(state, value_26)
                        local_t2p_l6882_e892afafe4_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l6882_e892afafe4_27
                        value_30 = value_29 == "*"
                        value_31 = value_30
                        if not value_30:
                            value_32 = local_t2p_l6880_f1efe11b72_9.get()
                            _stmt_stack[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                            value_35 = local_t2p_l6880_f1efe11b72_9.get()
                            _stmt_stack[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                            value_38 = value_37 == "http://www.w3.org/1999/xhtml"
                            if value_38:
                                value_40 = local_t2p_l6882_e892afafe4_27
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_41)
                                value_39 = value_42
                            else:
                                value_43 = local_t2p_l6882_e892afafe4_27
                                value_39 = value_43
                            value_44 = value_34 == value_39
                            value_31 = value_44
                        return value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l6881_1792e28af6_16
                value_46 = value_45 == "ClassSelector"
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l6881_1792e28af6_16
                    value_49 = value_48 == "IdSelector"
                    value_47 = value_49
                if value_47:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l6878_83334cf74f_2.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l6879_4eee3bd5b5_3.get()
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l6881_1792e28af6_16
                            value_55 = value_54 == "ClassSelector"
                            if value_55:
                                value_56 = "class"
                            else:
                                value_56 = "id"
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994(state, value_51, value_53, value_57)
                            _stmt_stack[-1].append(value_58)
                            local_t2p_l6883_5885cfe14f_58 = value_58
                            _roots.scopes[-1].append(local_t2p_l6883_5885cfe14f_58)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_60 = local_t2p_l6876_a18496cc25_0.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l6877_0dfc253d02_1.get()
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("name")
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_61, value_63, value_64)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = fn_t2p_rt_css_selectors_ts_identifier_2414__2206a9a5e4(state, value_66)
                            local_t2p_l6884_2287cc802a_67 = value_67
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l6883_5885cfe14f_58
                            value_70 = _storage._read_tag_722c8d56560652(value_69, _roots.operands[-1])
                            value_71 = value_70 == 4
                            value_72 = value_71
                            if value_71:
                                value_73 = local_t2p_l6881_1792e28af6_16
                                value_74 = value_73 == "ClassSelector"
                                if value_74:
                                    value_76 = local_t2p_l6883_5885cfe14f_58
                                    if value_76.tag != 4:
                                        raise PortableFault(1, None)
                                    value_77 = value_76._read(0)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l6884_2287cc802a_67
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = fn_t2p_rt_css_selectors_ts_word_2778____ad9da1da7a(state, value_78, value_80)
                                    value_75 = value_81
                                else:
                                    value_82 = local_t2p_l6883_5885cfe14f_58
                                    if value_82.tag != 4:
                                        raise PortableFault(1, None)
                                    value_83 = value_82._read(0)
                                    value_84 = local_t2p_l6884_2287cc802a_67
                                    value_85 = value_83 == value_84
                                    value_75 = value_85
                                value_72 = value_75
                            return value_72
                        except (_Return, _Thrown) as _stmt_error:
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
                value_86 = local_t2p_l6881_1792e28af6_16
                value_87 = value_86 == "AttributeSelector"
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l6876_a18496cc25_0.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l6877_0dfc253d02_1.get()
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l6878_83334cf74f_2.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l6879_4eee3bd5b5_3.get()
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = fn_t2p_rt_css_selectors_ts_attribute_5299___1ba2321a16(state, value_89, value_91, value_93, value_95)
                        return value_96
                    except (_Return, _Thrown) as _stmt_error:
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
                value_97 = local_t2p_l6881_1792e28af6_16
                value_98 = value_97 == "PseudoElementSelector"
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.get()
                        _stmt_stack[-1].append(value_99)
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                        if value_101:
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
                        value_102 = _Cell("t2p: CSS pseudo-element selection requires its generated element owner")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_102)
                        _stmt_stack[-1].append(value_103)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l6881_1792e28af6_16
                value_105 = value_104 == "PseudoClassSelector"
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l6876_a18496cc25_0.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l6877_0dfc253d02_1.get()
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("name")
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_107, value_109, value_110)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_112)
                        local_t2p_l6885_24c2d71962_113 = value_113
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_115 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.get()
                        _stmt_stack[-1].append(value_115)
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = (value_116._fields[0].get() if value_116._addressed & (1 << 0) else value_116._fields[0])
                        if value_117:
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l6885_24c2d71962_113
                                value_119 = value_118 == "before"
                                value_120 = value_119
                                if not value_119:
                                    value_121 = local_t2p_l6885_24c2d71962_113
                                    value_122 = value_121 == "after"
                                    value_120 = value_122
                                value_123 = value_120
                                if not value_120:
                                    value_124 = local_t2p_l6885_24c2d71962_113
                                    value_125 = value_124 == "first-line"
                                    value_123 = value_125
                                value_126 = value_123
                                if not value_123:
                                    value_127 = local_t2p_l6885_24c2d71962_113
                                    value_128 = value_127 == "first-letter"
                                    value_126 = value_128
                                if value_126:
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
                                value_129 = local_t2p_l6885_24c2d71962_113
                                value_130 = value_129 == "hover"
                                if value_130:
                                    try:
                                        value_131 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.get()
                                        if value_131 is None:
                                            raise PortableFault(1, None)
                                        value_132 = value_131.get()
                                        value_133 = (value_132._fields[1].get() if value_132._addressed & (1 << 1) else value_132._fields[1])
                                        local_t2p_l6886_24d78009fb_133 = value_133
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_135 = local_t2p_l6886_24d78009fb_133
                                                value_136 = value_135 >= 0.0
                                                value_137 = value_136
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_137:
                                                break
                                            try:
                                                def value_138():
                                                    nonlocal local_t2p_l6881_1792e28af6_16, local_t2p_l6885_24c2d71962_113, local_t2p_l6886_24d78009fb_133
                                                    with _roots.heap.statement_context:
                                                        value_139 = local_t2p_l6886_24d78009fb_133
                                                        value_140 = local_t2p_l6879_4eee3bd5b5_3.get()
                                                        value_141 = value_139 == value_140
                                                        if value_141:
                                                            with _roots.heap.statement_context:
                                                                return (True,)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_142 = local_t2p_l6878_83334cf74f_2.get()
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell(value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = local_t2p_l6886_24d78009fb_133
                                                        value_145 = _Cell(value_144)
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_143, value_145)
                                                        _stmt_stack[-1].append(value_146)
                                                        if value_146 is None:
                                                            raise PortableFault(1, None)
                                                        value_147 = value_146.get()
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = (value_147._fields[5].get() if value_147._addressed & (1 << 5) else value_147._fields[5])
                                                        local_t2p_l6886_24d78009fb_133 = value_148
                                                _forwarded = value_138()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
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
                                    try:
                                        return False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_149 = local_t2p_l6885_24c2d71962_113
                                value_150 = value_149 == "active"
                                if value_150:
                                    try:
                                        value_151 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.get()
                                        if value_151 is None:
                                            raise PortableFault(1, None)
                                        value_152 = value_151.get()
                                        value_153 = (value_152._fields[4].get() if value_152._addressed & (1 << 4) else value_152._fields[4])
                                        value_154 = local_t2p_l6879_4eee3bd5b5_3.get()
                                        value_155 = value_153 == value_154
                                        return value_155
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
                                value_156 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                                _stmt_stack[-1].append(value_156)
                                if value_156 is None:
                                    raise PortableFault(1, None)
                                value_157 = value_156.get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = (value_157._fields[0].get() if value_157._addressed & (1 << 0) else value_157._fields[0])
                                value_159 = value_158 >= 0.0
                                value_160 = value_159
                                if value_159:
                                    value_161 = local_t2p_l6885_24c2d71962_113
                                    value_162 = value_161 == "focus"
                                    value_163 = value_162
                                    if not value_162:
                                        value_164 = local_t2p_l6885_24c2d71962_113
                                        value_165 = value_164 == "focus-visible"
                                        value_163 = value_165
                                    value_160 = value_163
                                if value_160:
                                    _stmt_stack.append([])
                                    try:
                                        value_166 = state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.get()
                                        _stmt_stack[-1].append(value_166)
                                        if value_166 is None:
                                            raise PortableFault(1, None)
                                        value_167 = value_166.get()
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = (value_167._fields[3].get() if value_167._addressed & (1 << 3) else value_167._fields[3])
                                        _stmt_stack[-1].append(value_168)
                                        if value_168 is None:
                                            raise PortableFault(1, None)
                                        value_169 = value_168.get()
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = local_t2p_l6879_4eee3bd5b5_3.get()
                                        value_171 = value_169.capacity
                                        try:
                                            value_169.cells.append(_Cell(value_170))
                                            value_172 = len(value_169.cells)
                                            value_169.capacity = value_171 if value_172 <= value_171 else max(value_172, max(1, value_171 * 2))
                                            if value_169.capacity != value_171:
                                                value_169.owner = object()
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
                                value_173 = local_t2p_l6885_24c2d71962_113
                                value_174 = value_173 == "focus"
                                if value_174:
                                    try:
                                        value_175 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.get()
                                        if value_175 is None:
                                            raise PortableFault(1, None)
                                        value_176 = value_175.get()
                                        value_177 = (value_176._fields[2].get() if value_176._addressed & (1 << 2) else value_176._fields[2])
                                        value_178 = local_t2p_l6879_4eee3bd5b5_3.get()
                                        value_179 = value_177 == value_178
                                        return value_179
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
                                value_180 = local_t2p_l6885_24c2d71962_113
                                value_181 = value_180 == "focus-visible"
                                if value_181:
                                    try:
                                        value_182 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.get()
                                        if value_182 is None:
                                            raise PortableFault(1, None)
                                        value_183 = value_182.get()
                                        value_184 = (value_183._fields[2].get() if value_183._addressed & (1 << 2) else value_183._fields[2])
                                        value_185 = local_t2p_l6879_4eee3bd5b5_3.get()
                                        value_186 = value_184 == value_185
                                        value_187 = value_186
                                        if value_186:
                                            value_188 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.get()
                                            if value_188 is None:
                                                raise PortableFault(1, None)
                                            value_189 = value_188.get()
                                            value_190 = (value_189._fields[3].get() if value_189._addressed & (1 << 3) else value_189._fields[3])
                                            value_187 = value_190
                                        return value_187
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
                                value_191 = local_t2p_l6885_24c2d71962_113
                                value_192 = value_191 == "disabled"
                                value_193 = value_192
                                if not value_192:
                                    value_194 = local_t2p_l6885_24c2d71962_113
                                    value_195 = value_194 == "enabled"
                                    value_193 = value_195
                                if value_193:
                                    _stmt_stack.append([])
                                    try:
                                        value_196 = local_t2p_l6878_83334cf74f_2.get()
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = _Cell(value_196)
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = local_t2p_l6879_4eee3bd5b5_3.get()
                                        value_199 = _Cell(value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = fn_t2p_rt_css_selectors_ts_cssControlState__530a1e0426(state, value_197, value_199)
                                        value_201 = local_t2p_l6885_24c2d71962_113
                                        value_202 = value_201 == "disabled"
                                        if value_202:
                                            value_203 = 1.0
                                        else:
                                            value_203 = 0.0
                                        value_204 = value_200 == value_203
                                        return value_204
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_205 = local_t2p_l6885_24c2d71962_113
                                value_206 = value_205 == "lang"
                                if value_206:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_207 = local_t2p_l6876_a18496cc25_0.get()
                                            _stmt_stack[-1].append(value_207)
                                            value_208 = _Cell(value_207)
                                            _stmt_stack[-1].append(value_208)
                                            value_209 = local_t2p_l6876_a18496cc25_0.get()
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = _Cell(value_209)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = local_t2p_l6877_0dfc253d02_1.get()
                                            value_212 = _Cell(value_211)
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = _Cell("children")
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_210, value_212, value_213)
                                            value_215 = _Cell(value_214)
                                            _stmt_stack[-1].append(value_215)
                                            value_216 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_208, value_215)
                                            _stmt_stack[-1].append(value_216)
                                            local_t2p_l6887_730c0214f9_216 = value_216
                                            _roots.scopes[-1].append(local_t2p_l6887_730c0214f9_216)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_218 = local_t2p_l6887_730c0214f9_216
                                            if value_218 is None:
                                                raise PortableFault(1, None)
                                            value_219 = value_218.get()
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = len(value_219.cells)
                                            value_221 = int(value_220) & ((1 << 64) - 1)
                                            value_222 = float(value_221)
                                            value_223 = value_222 != 1.0
                                            if value_223:
                                                def value_224():
                                                    nonlocal local_t2p_l6881_1792e28af6_16, local_t2p_l6885_24c2d71962_113
                                                    with _roots.heap.statement_context:
                                                        value_225 = _Cell("t2p: language selector lists require their native matching profile")
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                value_224()
                                            else:
                                                pass
                                        try:
                                            value_227 = local_t2p_l6887_730c0214f9_216
                                            if value_227 is None:
                                                raise PortableFault(1, None)
                                            value_228 = value_227.get()
                                            value_229 = 0.0
                                            if math.isnan(value_229):
                                                value_229 = 0
                                            elif math.isinf(value_229):
                                                value_229 = ((1 << 64) - 1) if value_229 > 0 else 0
                                            else:
                                                value_229 = int(value_229)
                                            value_230 = int(value_229) & ((1 << 64) - 1)
                                            if value_230 < 0 or value_230 >= len(value_228.cells):
                                                raise PortableFault(1, None)
                                            value_231 = value_228.cells[value_230].get()
                                            local_t2p_l6888_b91ea132c7_231 = value_231
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_233 = local_t2p_l6876_a18496cc25_0.get()
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = _Cell(value_233)
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = local_t2p_l6888_b91ea132c7_231
                                            value_236 = _Cell(value_235)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell("type")
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_234, value_236, value_237)
                                            local_t2p_l6889_9ec9d5742e_238 = value_238
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_240 = local_t2p_l6876_a18496cc25_0.get()
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = _Cell(value_240)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = local_t2p_l6888_b91ea132c7_231
                                            value_243 = _Cell(value_242)
                                            _stmt_stack[-1].append(value_243)
                                            value_244 = local_t2p_l6889_9ec9d5742e_238
                                            value_245 = value_244 == "String"
                                            if value_245:
                                                value_246 = "value"
                                            else:
                                                value_246 = "name"
                                            value_247 = _Cell(value_246)
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_241, value_243, value_247)
                                            value_249 = _Cell(value_248)
                                            _stmt_stack[-1].append(value_249)
                                            value_250 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_249)
                                            local_t2p_l6890_5a083e9aba_250 = value_250
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_252 = local_t2p_l6879_4eee3bd5b5_3.get()
                                            local_t2p_l6891_45b0384eab_252 = value_252
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            while True:
                                                try:
                                                    value_254 = local_t2p_l6891_45b0384eab_252
                                                    value_255 = value_254 >= 0.0
                                                    value_256 = value_255
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_256:
                                                    break
                                                try:
                                                    def value_257():
                                                        nonlocal local_t2p_l6881_1792e28af6_16, local_t2p_l6885_24c2d71962_113, local_t2p_l6888_b91ea132c7_231, local_t2p_l6889_9ec9d5742e_238, local_t2p_l6890_5a083e9aba_250, local_t2p_l6891_45b0384eab_252
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_258 = local_t2p_l6878_83334cf74f_2.get()
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = local_t2p_l6891_45b0384eab_252
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = _Cell("lang")
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994(state, value_259, value_261, value_262)
                                                                _stmt_stack[-1].append(value_263)
                                                                local_t2p_l6892_c1c3b51dd3_263 = value_263
                                                                _roots.scopes[-1].append(local_t2p_l6892_c1c3b51dd3_263)
                                                            with _roots.heap.statement_context:
                                                                value_265 = local_t2p_l6892_c1c3b51dd3_263
                                                                value_266 = _storage._read_tag_722c8d56560652(value_265, _roots.operands[-1])
                                                                value_267 = value_266 == 4
                                                                if value_267:
                                                                    with _roots.heap.statement_context:
                                                                        value_268 = local_t2p_l6892_c1c3b51dd3_263
                                                                        if value_268.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_269 = value_268._read(0)
                                                                        value_270 = _Cell(value_269)
                                                                        _stmt_stack[-1].append(value_270)
                                                                        value_271 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_270)
                                                                        value_272 = _Cell(value_271)
                                                                        _stmt_stack[-1].append(value_272)
                                                                        value_273 = local_t2p_l6890_5a083e9aba_250
                                                                        value_274 = _Cell(value_273)
                                                                        _stmt_stack[-1].append(value_274)
                                                                        value_275 = _Cell("|=")
                                                                        _stmt_stack[-1].append(value_275)
                                                                        value_276 = fn_t2p_rt_css_selectors_ts_part_3054____d1ea59529e(state, value_272, value_274, value_275)
                                                                        return (value_276,)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_277 = local_t2p_l6878_83334cf74f_2.get()
                                                                _stmt_stack[-1].append(value_277)
                                                                value_278 = _Cell(value_277)
                                                                _stmt_stack[-1].append(value_278)
                                                                value_279 = local_t2p_l6891_45b0384eab_252
                                                                value_280 = _Cell(value_279)
                                                                _stmt_stack[-1].append(value_280)
                                                                value_281 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_278, value_280)
                                                                _stmt_stack[-1].append(value_281)
                                                                if value_281 is None:
                                                                    raise PortableFault(1, None)
                                                                value_282 = value_281.get()
                                                                _stmt_stack[-1].append(value_282)
                                                                value_283 = (value_282._fields[5].get() if value_282._addressed & (1 << 5) else value_282._fields[5])
                                                                local_t2p_l6891_45b0384eab_252 = value_283
                                                    _forwarded = value_257()
                                                    if _forwarded is not None:
                                                        return _forwarded[0]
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
                                        try:
                                            return False
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    pass
                        else:
                            pass
                    _stmt_stack.append([])
                    try:
                        value_284 = local_t2p_l6885_24c2d71962_113
                        value_285 = value_284 == "root"
                        if value_285:
                            try:
                                value_286 = local_t2p_l6880_f1efe11b72_9.get()
                                if value_286 is None:
                                    raise PortableFault(1, None)
                                value_287 = value_286.get()
                                value_288 = (value_287._fields[5].get() if value_287._addressed & (1 << 5) else value_287._fields[5])
                                value_289 = value_288 == 0.0
                                return value_289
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
                        value_290 = local_t2p_l6885_24c2d71962_113
                        value_291 = value_290 == "empty"
                        if value_291:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l6893_048f582952_291 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_293 = local_t2p_l6893_048f582952_291
                                            value_294 = local_t2p_l6880_f1efe11b72_9.get()
                                            if value_294 is None:
                                                raise PortableFault(1, None)
                                            value_295 = value_294.get()
                                            value_296 = (value_295._fields[6].get() if value_295._addressed & (1 << 6) else value_295._fields[6])
                                            if value_296 is None:
                                                raise PortableFault(1, None)
                                            value_297 = value_296.get()
                                            value_298 = len(value_297.cells)
                                            value_299 = int(value_298) & ((1 << 64) - 1)
                                            value_300 = float(value_299)
                                            value_301 = value_293 < value_300
                                            value_302 = value_301
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_302:
                                            break
                                        try:
                                            def value_303():
                                                nonlocal local_t2p_l6881_1792e28af6_16, local_t2p_l6885_24c2d71962_113, local_t2p_l6893_048f582952_291
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_304 = local_t2p_l6878_83334cf74f_2.get()
                                                        _stmt_stack[-1].append(value_304)
                                                        value_305 = _Cell(value_304)
                                                        _stmt_stack[-1].append(value_305)
                                                        value_306 = local_t2p_l6880_f1efe11b72_9.get()
                                                        _stmt_stack[-1].append(value_306)
                                                        if value_306 is None:
                                                            raise PortableFault(1, None)
                                                        value_307 = value_306.get()
                                                        _stmt_stack[-1].append(value_307)
                                                        value_308 = (value_307._fields[6].get() if value_307._addressed & (1 << 6) else value_307._fields[6])
                                                        _stmt_stack[-1].append(value_308)
                                                        if value_308 is None:
                                                            raise PortableFault(1, None)
                                                        value_309 = value_308.get()
                                                        _stmt_stack[-1].append(value_309)
                                                        value_310 = local_t2p_l6893_048f582952_291
                                                        value_311 = value_310
                                                        if math.isnan(value_311):
                                                            value_311 = 0
                                                        elif math.isinf(value_311):
                                                            value_311 = ((1 << 64) - 1) if value_311 > 0 else 0
                                                        else:
                                                            value_311 = int(value_311)
                                                        value_312 = int(value_311) & ((1 << 64) - 1)
                                                        if value_312 < 0 or value_312 >= len(value_309.cells):
                                                            raise PortableFault(1, None)
                                                        value_313 = value_309.cells[value_312].get()
                                                        value_314 = _Cell(value_313)
                                                        _stmt_stack[-1].append(value_314)
                                                        value_315 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_305, value_314)
                                                        _stmt_stack[-1].append(value_315)
                                                        local_t2p_l6894_4f0f8886ca_315 = value_315
                                                        _roots.scopes[-1].append(local_t2p_l6894_4f0f8886ca_315)
                                                    with _roots.heap.statement_context:
                                                        value_317 = local_t2p_l6894_4f0f8886ca_315
                                                        if value_317 is None:
                                                            raise PortableFault(1, None)
                                                        value_318 = value_317.get()
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = (value_318._fields[2].get() if value_318._addressed & (1 << 2) else value_318._fields[2])
                                                        value_320 = value_319 != ""
                                                        value_321 = value_320
                                                        if not value_320:
                                                            value_322 = local_t2p_l6894_4f0f8886ca_315
                                                            if value_322 is None:
                                                                raise PortableFault(1, None)
                                                            value_323 = value_322.get()
                                                            _stmt_stack[-1].append(value_323)
                                                            value_324 = (value_323._fields[1].get() if value_323._addressed & (1 << 1) else value_323._fields[1])
                                                            value_325 = value_324 == "#text"
                                                            value_326 = value_325
                                                            if value_325:
                                                                value_327 = local_t2p_l6894_4f0f8886ca_315
                                                                if value_327 is None:
                                                                    raise PortableFault(1, None)
                                                                value_328 = value_327.get()
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = (value_328._fields[4].get() if value_328._addressed & (1 << 4) else value_328._fields[4])
                                                                value_330 = value_329 != ""
                                                                value_326 = value_330
                                                            value_321 = value_326
                                                        if value_321:
                                                            with _roots.heap.statement_context:
                                                                return (False,)
                                                        else:
                                                            pass
                                            _forwarded = value_303()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_331():
                                                nonlocal local_t2p_l6881_1792e28af6_16, local_t2p_l6885_24c2d71962_113, local_t2p_l6893_048f582952_291
                                                try:
                                                    value_332 = local_t2p_l6893_048f582952_291
                                                    value_333 = value_332 + 1.0
                                                    local_t2p_l6893_048f582952_291 = value_333
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_331()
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
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_334 = local_t2p_l6885_24c2d71962_113
                        value_335 = value_334 == "has"
                        if value_335:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_336 = local_t2p_l6876_a18496cc25_0.get()
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = local_t2p_l6876_a18496cc25_0.get()
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = local_t2p_l6877_0dfc253d02_1.get()
                                    value_341 = _Cell(value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = _Cell("children")
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_339, value_341, value_342)
                                    value_344 = _Cell(value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_337, value_344)
                                    _stmt_stack[-1].append(value_345)
                                    local_t2p_l6895_91b54014d8_345 = value_345
                                    _roots.scopes[-1].append(local_t2p_l6895_91b54014d8_345)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_347 = local_t2p_l6895_91b54014d8_345
                                    if value_347 is None:
                                        raise PortableFault(1, None)
                                    value_348 = value_347.get()
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = len(value_348.cells)
                                    value_350 = int(value_349) & ((1 << 64) - 1)
                                    value_351 = float(value_350)
                                    value_352 = value_351 != 1.0
                                    value_353 = value_352
                                    if not value_352:
                                        value_354 = local_t2p_l6876_a18496cc25_0.get()
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = _Cell(value_354)
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = local_t2p_l6895_91b54014d8_345
                                        if value_356 is None:
                                            raise PortableFault(1, None)
                                        value_357 = value_356.get()
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = 0.0
                                        if math.isnan(value_358):
                                            value_358 = 0
                                        elif math.isinf(value_358):
                                            value_358 = ((1 << 64) - 1) if value_358 > 0 else 0
                                        else:
                                            value_358 = int(value_358)
                                        value_359 = int(value_358) & ((1 << 64) - 1)
                                        if value_359 < 0 or value_359 >= len(value_357.cells):
                                            raise PortableFault(1, None)
                                        value_360 = value_357.cells[value_359].get()
                                        value_361 = _Cell(value_360)
                                        _stmt_stack[-1].append(value_361)
                                        value_362 = _Cell("type")
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_355, value_361, value_362)
                                        value_364 = value_363 != "SelectorList"
                                        value_353 = value_364
                                    if value_353:
                                        def value_365():
                                            nonlocal local_t2p_l6881_1792e28af6_16, local_t2p_l6885_24c2d71962_113
                                            _stmt_stack.append([])
                                            try:
                                                value_366 = _Cell("t2p: :has requires its relative selector list")
                                                _stmt_stack[-1].append(value_366)
                                                value_367 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_366)
                                                _stmt_stack[-1].append(value_367)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_365()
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
                                    value_368 = local_t2p_l6876_a18496cc25_0.get()
                                    _stmt_stack[-1].append(value_368)
                                    value_369 = _Cell(value_368)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = local_t2p_l6876_a18496cc25_0.get()
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = _Cell(value_370)
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = local_t2p_l6895_91b54014d8_345
                                    if value_372 is None:
                                        raise PortableFault(1, None)
                                    value_373 = value_372.get()
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = 0.0
                                    if math.isnan(value_374):
                                        value_374 = 0
                                    elif math.isinf(value_374):
                                        value_374 = ((1 << 64) - 1) if value_374 > 0 else 0
                                    else:
                                        value_374 = int(value_374)
                                    value_375 = int(value_374) & ((1 << 64) - 1)
                                    if value_375 < 0 or value_375 >= len(value_373.cells):
                                        raise PortableFault(1, None)
                                    value_376 = value_373.cells[value_375].get()
                                    value_377 = _Cell(value_376)
                                    _stmt_stack[-1].append(value_377)
                                    value_378 = _Cell("children")
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_371, value_377, value_378)
                                    value_380 = _Cell(value_379)
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_369, value_380)
                                    _stmt_stack[-1].append(value_381)
                                    local_t2p_l6896_c3e074250c_381 = _roots.bind(_Cell(value_381))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l6897_964c012035_382 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_384 = local_t2p_l6897_964c012035_382
                                                value_385 = local_t2p_l6896_c3e074250c_381.get()
                                                if value_385 is None:
                                                    raise PortableFault(1, None)
                                                value_386 = value_385.get()
                                                value_387 = len(value_386.cells)
                                                value_388 = int(value_387) & ((1 << 64) - 1)
                                                value_389 = float(value_388)
                                                value_390 = value_384 < value_389
                                                value_391 = value_390
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_391:
                                                break
                                            try:
                                                def value_392():
                                                    nonlocal local_t2p_l6881_1792e28af6_16, local_t2p_l6885_24c2d71962_113, local_t2p_l6897_964c012035_382
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_393 = local_t2p_l6876_a18496cc25_0.get()
                                                            _stmt_stack[-1].append(value_393)
                                                            value_394 = _Cell(value_393)
                                                            _stmt_stack[-1].append(value_394)
                                                            value_395 = local_t2p_l6876_a18496cc25_0.get()
                                                            _stmt_stack[-1].append(value_395)
                                                            value_396 = _Cell(value_395)
                                                            _stmt_stack[-1].append(value_396)
                                                            value_397 = local_t2p_l6896_c3e074250c_381.get()
                                                            _stmt_stack[-1].append(value_397)
                                                            if value_397 is None:
                                                                raise PortableFault(1, None)
                                                            value_398 = value_397.get()
                                                            _stmt_stack[-1].append(value_398)
                                                            value_399 = local_t2p_l6897_964c012035_382
                                                            value_400 = value_399
                                                            if math.isnan(value_400):
                                                                value_400 = 0
                                                            elif math.isinf(value_400):
                                                                value_400 = ((1 << 64) - 1) if value_400 > 0 else 0
                                                            else:
                                                                value_400 = int(value_400)
                                                            value_401 = int(value_400) & ((1 << 64) - 1)
                                                            if value_401 < 0 or value_401 >= len(value_398.cells):
                                                                raise PortableFault(1, None)
                                                            value_402 = value_398.cells[value_401].get()
                                                            value_403 = _Cell(value_402)
                                                            _stmt_stack[-1].append(value_403)
                                                            value_404 = _Cell("children")
                                                            _stmt_stack[-1].append(value_404)
                                                            value_405 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_396, value_403, value_404)
                                                            value_406 = _Cell(value_405)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_394, value_406)
                                                            _stmt_stack[-1].append(value_407)
                                                            local_t2p_l6898_002b5ede22_407 = value_407
                                                            _roots.scopes[-1].append(local_t2p_l6898_002b5ede22_407)
                                                        with _roots.heap.statement_context:
                                                            value_409 = local_t2p_l6876_a18496cc25_0.get()
                                                            _stmt_stack[-1].append(value_409)
                                                            value_410 = _Cell(value_409)
                                                            _stmt_stack[-1].append(value_410)
                                                            value_411 = local_t2p_l6898_002b5ede22_407
                                                            value_412 = _Cell(value_411)
                                                            _stmt_stack[-1].append(value_412)
                                                            value_413 = _Cell(0.0)
                                                            _stmt_stack[-1].append(value_413)
                                                            value_414 = local_t2p_l6878_83334cf74f_2.get()
                                                            _stmt_stack[-1].append(value_414)
                                                            value_415 = _Cell(value_414)
                                                            _stmt_stack[-1].append(value_415)
                                                            value_416 = local_t2p_l6879_4eee3bd5b5_3.get()
                                                            value_417 = _Cell(value_416)
                                                            _stmt_stack[-1].append(value_417)
                                                            value_418 = fn_t2p_rt_css_selectors_ts_relativeMatches__13eb4c8d35(state, value_410, value_412, value_413, value_415, value_417)
                                                            if value_418:
                                                                with _roots.heap.statement_context:
                                                                    return (True,)
                                                            else:
                                                                pass
                                                _forwarded = value_392()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_419():
                                                    nonlocal local_t2p_l6881_1792e28af6_16, local_t2p_l6885_24c2d71962_113, local_t2p_l6897_964c012035_382
                                                    try:
                                                        value_420 = local_t2p_l6897_964c012035_382
                                                        value_421 = value_420 + 1.0
                                                        local_t2p_l6897_964c012035_382 = value_421
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_419()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    return False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            pass
                    _stmt_stack.append([])
                    try:
                        value_422 = local_t2p_l6885_24c2d71962_113
                        value_423 = value_422 == "not"
                        value_424 = value_423
                        if not value_423:
                            value_425 = local_t2p_l6885_24c2d71962_113
                            value_426 = value_425 == "is"
                            value_424 = value_426
                        value_427 = value_424
                        if not value_424:
                            value_428 = local_t2p_l6885_24c2d71962_113
                            value_429 = value_428 == "where"
                            value_427 = value_429
                        if value_427:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_430 = local_t2p_l6876_a18496cc25_0.get()
                                    _stmt_stack[-1].append(value_430)
                                    value_431 = _Cell(value_430)
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = local_t2p_l6876_a18496cc25_0.get()
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = _Cell(value_432)
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = local_t2p_l6877_0dfc253d02_1.get()
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = _Cell("children")
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_433, value_435, value_436)
                                    value_438 = _Cell(value_437)
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_431, value_438)
                                    _stmt_stack[-1].append(value_439)
                                    local_t2p_l6899_08711dff7e_439 = value_439
                                    _roots.scopes[-1].append(local_t2p_l6899_08711dff7e_439)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_441 = local_t2p_l6899_08711dff7e_439
                                    if value_441 is None:
                                        raise PortableFault(1, None)
                                    value_442 = value_441.get()
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = len(value_442.cells)
                                    value_444 = int(value_443) & ((1 << 64) - 1)
                                    value_445 = float(value_444)
                                    value_446 = value_445 != 1.0
                                    value_447 = value_446
                                    if not value_446:
                                        value_448 = local_t2p_l6876_a18496cc25_0.get()
                                        _stmt_stack[-1].append(value_448)
                                        value_449 = _Cell(value_448)
                                        _stmt_stack[-1].append(value_449)
                                        value_450 = local_t2p_l6899_08711dff7e_439
                                        if value_450 is None:
                                            raise PortableFault(1, None)
                                        value_451 = value_450.get()
                                        _stmt_stack[-1].append(value_451)
                                        value_452 = 0.0
                                        if math.isnan(value_452):
                                            value_452 = 0
                                        elif math.isinf(value_452):
                                            value_452 = ((1 << 64) - 1) if value_452 > 0 else 0
                                        else:
                                            value_452 = int(value_452)
                                        value_453 = int(value_452) & ((1 << 64) - 1)
                                        if value_453 < 0 or value_453 >= len(value_451.cells):
                                            raise PortableFault(1, None)
                                        value_454 = value_451.cells[value_453].get()
                                        value_455 = _Cell(value_454)
                                        _stmt_stack[-1].append(value_455)
                                        value_456 = _Cell("type")
                                        _stmt_stack[-1].append(value_456)
                                        value_457 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_449, value_455, value_456)
                                        value_458 = value_457 != "SelectorList"
                                        value_447 = value_458
                                    if value_447:
                                        def value_459():
                                            nonlocal local_t2p_l6881_1792e28af6_16, local_t2p_l6885_24c2d71962_113
                                            _stmt_stack.append([])
                                            try:
                                                value_460 = _Cell("t2p: CSS selector function requires its original list")
                                                _stmt_stack[-1].append(value_460)
                                                value_461 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_460)
                                                _stmt_stack[-1].append(value_461)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_459()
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
                                    value_462 = local_t2p_l6876_a18496cc25_0.get()
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = _Cell(value_462)
                                    _stmt_stack[-1].append(value_463)
                                    value_464 = local_t2p_l6899_08711dff7e_439
                                    if value_464 is None:
                                        raise PortableFault(1, None)
                                    value_465 = value_464.get()
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = 0.0
                                    if math.isnan(value_466):
                                        value_466 = 0
                                    elif math.isinf(value_466):
                                        value_466 = ((1 << 64) - 1) if value_466 > 0 else 0
                                    else:
                                        value_466 = int(value_466)
                                    value_467 = int(value_466) & ((1 << 64) - 1)
                                    if value_467 < 0 or value_467 >= len(value_465.cells):
                                        raise PortableFault(1, None)
                                    value_468 = value_465.cells[value_467].get()
                                    value_469 = _Cell(value_468)
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = local_t2p_l6878_83334cf74f_2.get()
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = _Cell(value_470)
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = local_t2p_l6879_4eee3bd5b5_3.get()
                                    value_473 = _Cell(value_472)
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = fn_t2p_rt_css_selectors_ts_cssMatchesList_1_526c5f22e3(state, value_463, value_469, value_471, value_473)
                                    local_t2p_l6900_9194a25e76_474 = value_474
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_476 = local_t2p_l6885_24c2d71962_113
                                    value_477 = value_476 == "not"
                                    if value_477:
                                        value_479 = local_t2p_l6900_9194a25e76_474
                                        value_480 = not (value_479)
                                        value_478 = value_480
                                    else:
                                        value_481 = local_t2p_l6900_9194a25e76_474
                                        value_478 = value_481
                                    return value_478
                                except (_Return, _Thrown) as _stmt_error:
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
                        value_482 = local_t2p_l6885_24c2d71962_113
                        value_483 = "t2p: CSS dynamic selector requires its original state: " + value_482
                        value_484 = _Cell(value_483)
                        _stmt_stack[-1].append(value_484)
                        value_485 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_484)
                        _stmt_stack[-1].append(value_485)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_486 = local_t2p_l6881_1792e28af6_16
                value_487 = "t2p: CSS selector syntax is not admitted: " + value_486
                value_488 = _Cell(value_487)
                _stmt_stack[-1].append(value_488)
                value_489 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_488)
                _stmt_stack[-1].append(value_489)
            except (_Return, _Thrown) as _stmt_error:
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
                return False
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

def fn_t2p_rt_css_selectors_ts_previous_9891____48c487a8c0(state, local_t2p_l6901_278405ffde_0, local_t2p_l6902_fc1e4aef99_1) -> float:
    "Generated function: fn_t2p_rt_css_selectors_ts_previous_9891____48c487a8c0"
    with state._heap.frame(state, (local_t2p_l6901_278405ffde_0, local_t2p_l6902_fc1e4aef99_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6901_278405ffde_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6902_fc1e4aef99_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l6903_a0eb429ec4_7 = value_7
                _roots.scopes[-1].append(local_t2p_l6903_a0eb429ec4_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l6903_a0eb429ec4_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = value_11 < 0.0
                if value_12:
                    try:
                        value_13 = -(1.0)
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
                value_14 = local_t2p_l6901_278405ffde_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6903_a0eb429ec4_7
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_15, value_19)
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                _stmt_stack[-1].append(value_22)
                local_t2p_l6904_9253c1ead3_22 = value_22
                _roots.scopes[-1].append(local_t2p_l6904_9253c1ead3_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = -(1.0)
                local_t2p_l6905_330868561d_24 = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6906_e9f491a4d0_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l6906_e9f491a4d0_25
                            value_28 = local_t2p_l6904_9253c1ead3_22
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l6904_9253c1ead3_22
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l6906_e9f491a4d0_25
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
                                value_41 = local_t2p_l6902_fc1e4aef99_1.get()
                                value_42 = value_40 == value_41
                                if value_42:
                                    try:
                                        value_43 = local_t2p_l6905_330868561d_24
                                        return value_43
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
                                value_44 = local_t2p_l6901_278405ffde_0.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l6904_9253c1ead3_22
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l6906_e9f491a4d0_25
                                value_49 = value_48
                                if math.isnan(value_49):
                                    value_49 = 0
                                elif math.isinf(value_49):
                                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                else:
                                    value_49 = int(value_49)
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                if value_50 < 0 or value_50 >= len(value_47.cells):
                                    raise PortableFault(1, None)
                                value_51 = value_47.cells[value_50].get()
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_45, value_52)
                                _stmt_stack[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                value_56 = value_55 != ""
                                if value_56:
                                    try:
                                        value_57 = local_t2p_l6904_9253c1ead3_22
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        value_59 = local_t2p_l6906_e9f491a4d0_25
                                        value_60 = value_59
                                        if math.isnan(value_60):
                                            value_60 = 0
                                        elif math.isinf(value_60):
                                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                        else:
                                            value_60 = int(value_60)
                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                        if value_61 < 0 or value_61 >= len(value_58.cells):
                                            raise PortableFault(1, None)
                                        value_62 = value_58.cells[value_61].get()
                                        local_t2p_l6905_330868561d_24 = value_62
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
                                value_63 = local_t2p_l6906_e9f491a4d0_25
                                value_64 = value_63 + 1.0
                                local_t2p_l6906_e9f491a4d0_25 = value_64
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
                value_65 = -(1.0)
                return value_65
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

_linked_fn_t2p_rt_css_selectors_ts_relativeMatches__13eb4c8d35 = False
def fn_t2p_rt_css_selectors_ts_relativeMatches__13eb4c8d35(state, local_t2p_l6907_4279a7ff70_0, local_t2p_l6908_2d2cec6172_1, local_t2p_l6909_2826a54cad_2, local_t2p_l6910_c67520a1b4_3, local_t2p_l6911_34a31fb16b_4) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_relativeMatches__13eb4c8d35"
    global _linked_fn_t2p_rt_css_selectors_ts_relativeMatches__13eb4c8d35, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_selectors_ts_relativeMatches__13eb4c8d35:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_selectors_ts_relativeMatches__13eb4c8d35 = True
    with state._heap.frame(state, (local_t2p_l6907_4279a7ff70_0, local_t2p_l6908_2d2cec6172_1, local_t2p_l6909_2826a54cad_2, local_t2p_l6910_c67520a1b4_3, local_t2p_l6911_34a31fb16b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l6912_2f12276bd6_5 = " "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6909_2826a54cad_2.get()
                value_8 = local_t2p_l6908_2d2cec6172_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_7 < value_12
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l6907_4279a7ff70_0.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l6908_2d2cec6172_1.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = local_t2p_l6909_2826a54cad_2.get()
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
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell("type")
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_16, value_23, value_24)
                    value_26 = value_25 == "Combinator"
                    value_14 = value_26
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l6907_4279a7ff70_0.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l6908_2d2cec6172_1.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l6909_2826a54cad_2.get()
                        value_32 = value_31
                        if math.isnan(value_32):
                            value_32 = 0
                        elif math.isinf(value_32):
                            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                        else:
                            value_32 = int(value_32)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        if value_33 < 0 or value_33 >= len(value_30.cells):
                            raise PortableFault(1, None)
                        value_34 = value_30.cells[value_33].get()
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("name")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_28, value_35, value_36)
                        local_t2p_l6912_2f12276bd6_5 = value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = local_t2p_l6909_2826a54cad_2.get()
                        value_39 = value_38 + 1.0
                        local_t2p_l6909_2826a54cad_2.value = value_39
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
                value_40 = local_t2p_l6909_2826a54cad_2.get()
                local_t2p_l6913_c6b5bac291_40 = value_40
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
                        value_42 = local_t2p_l6913_c6b5bac291_40
                        value_43 = local_t2p_l6908_2d2cec6172_1.get()
                        _stmt_stack[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = len(value_44.cells)
                        value_46 = int(value_45) & ((1 << 64) - 1)
                        value_47 = float(value_46)
                        value_48 = value_42 < value_47
                        value_49 = value_48
                        if value_48:
                            value_50 = local_t2p_l6907_4279a7ff70_0.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l6908_2d2cec6172_1.get()
                            _stmt_stack[-1].append(value_52)
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l6913_c6b5bac291_40
                            value_55 = value_54
                            if math.isnan(value_55):
                                value_55 = 0
                            elif math.isinf(value_55):
                                value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                            else:
                                value_55 = int(value_55)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            if value_56 < 0 or value_56 >= len(value_53.cells):
                                raise PortableFault(1, None)
                            value_57 = value_53.cells[value_56].get()
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell("type")
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_51, value_58, value_59)
                            value_61 = value_60 != "Combinator"
                            value_49 = value_61
                        value_62 = value_49
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_62:
                        break
                    try:
                        try:
                            value_63 = local_t2p_l6913_c6b5bac291_40
                            value_64 = value_63 + 1.0
                            local_t2p_l6913_c6b5bac291_40 = value_64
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
                        pass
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
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l6913_c6b5bac291_40
                value_66 = local_t2p_l6909_2826a54cad_2.get()
                value_67 = value_65 == value_66
                if value_67:
                    _stmt_stack.append([])
                    try:
                        value_68 = _Cell("t2p: empty relative selector compound")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_68)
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
                value_70 = local_t2p_l6910_c67520a1b4_3.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l6911_34a31fb16b_4.get()
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_71, value_73)
                _stmt_stack[-1].append(value_74)
                local_t2p_l6914_eebb279e0e_74 = _roots.bind(_Cell(value_74))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_76 = _Vector([], 0)
                        local_t2p_l6915_ce7424d069_76 = _roots.bind(_Cell(value_76))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = _roots.keep(local_t2p_l6915_ce7424d069_76)
                    value_79 = value_78
                local_t2p_l6916_0cbfc424d4_79 = _roots.bind(_Cell(value_79))
            except (_Return, _Thrown) as _stmt_error:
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
                value_81 = local_t2p_l6912_2f12276bd6_5
                value_82 = value_81 == "+"
                value_83 = value_82
                if not value_82:
                    value_84 = local_t2p_l6912_2f12276bd6_5
                    value_85 = value_84 == "~"
                    value_83 = value_85
                if value_83:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_86 = local_t2p_l6914_eebb279e0e_74.get()
                            _stmt_stack[-1].append(value_86)
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = (value_87._fields[5].get() if value_87._addressed & (1 << 5) else value_87._fields[5])
                            value_89 = value_88 < 0.0
                            if value_89:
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
                            value_90 = local_t2p_l6910_c67520a1b4_3.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l6914_eebb279e0e_74.get()
                            _stmt_stack[-1].append(value_92)
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = (value_93._fields[5].get() if value_93._addressed & (1 << 5) else value_93._fields[5])
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_91, value_95)
                            _stmt_stack[-1].append(value_96)
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = (value_97._fields[6].get() if value_97._addressed & (1 << 6) else value_97._fields[6])
                            _stmt_stack[-1].append(value_98)
                            local_t2p_l6917_35afb9b769_98 = _roots.bind(_Cell(value_98))
                        except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l6918_6251e6737b_99 = False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l6919_064c98b6c6_100 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_102 = local_t2p_l6919_064c98b6c6_100
                                        value_103 = local_t2p_l6917_35afb9b769_98.get()
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        value_105 = len(value_104.cells)
                                        value_106 = int(value_105) & ((1 << 64) - 1)
                                        value_107 = float(value_106)
                                        value_108 = value_102 < value_107
                                        value_109 = value_108
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_109:
                                        break
                                    try:
                                        def value_110():
                                            nonlocal local_t2p_l6912_2f12276bd6_5, local_t2p_l6913_c6b5bac291_40, local_t2p_l6918_6251e6737b_99, local_t2p_l6919_064c98b6c6_100
                                            try:
                                                value_111 = local_t2p_l6917_35afb9b769_98.get()
                                                if value_111 is None:
                                                    raise PortableFault(1, None)
                                                value_112 = value_111.get()
                                                value_113 = local_t2p_l6919_064c98b6c6_100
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
                                                local_t2p_l6920_35c8da5f1c_116 = value_116
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_118 = local_t2p_l6920_35c8da5f1c_116
                                                value_119 = local_t2p_l6911_34a31fb16b_4.get()
                                                value_120 = value_118 == value_119
                                                if value_120:
                                                    try:
                                                        local_t2p_l6918_6251e6737b_99 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_121 = local_t2p_l6918_6251e6737b_99
                                                        value_122 = value_121
                                                        if value_121:
                                                            value_123 = local_t2p_l6910_c67520a1b4_3.get()
                                                            _stmt_stack[-1].append(value_123)
                                                            value_124 = _Cell(value_123)
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = local_t2p_l6920_35c8da5f1c_116
                                                            value_126 = _Cell(value_125)
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_124, value_126)
                                                            _stmt_stack[-1].append(value_127)
                                                            if value_127 is None:
                                                                raise PortableFault(1, None)
                                                            value_128 = value_127.get()
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = (value_128._fields[2].get() if value_128._addressed & (1 << 2) else value_128._fields[2])
                                                            value_130 = value_129 != ""
                                                            value_122 = value_130
                                                        if value_122:
                                                            with _roots.heap.statement_context:
                                                                value_131 = local_t2p_l6916_0cbfc424d4_79.get()
                                                                _stmt_stack[-1].append(value_131)
                                                                if value_131 is None:
                                                                    raise PortableFault(1, None)
                                                                value_132 = value_131.get()
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = local_t2p_l6920_35c8da5f1c_116
                                                                value_134 = value_132.capacity
                                                                try:
                                                                    value_132.cells.append(_Cell(value_133))
                                                                    value_135 = len(value_132.cells)
                                                                    value_132.capacity = value_134 if value_135 <= value_134 else max(value_135, max(1, value_134 * 2))
                                                                    if value_132.capacity != value_134:
                                                                        value_132.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                            with _roots.heap.statement_context:
                                                                value_136 = local_t2p_l6912_2f12276bd6_5
                                                                value_137 = value_136 == "+"
                                                                if value_137:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                                else:
                                                                    pass
                                                        else:
                                                            pass
                                        value_110()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_138():
                                            nonlocal local_t2p_l6912_2f12276bd6_5, local_t2p_l6913_c6b5bac291_40, local_t2p_l6918_6251e6737b_99, local_t2p_l6919_064c98b6c6_100
                                            try:
                                                value_139 = local_t2p_l6919_064c98b6c6_100
                                                value_140 = value_139 + 1.0
                                                local_t2p_l6919_064c98b6c6_100 = value_140
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_138()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    with _roots.heap.statement_context:
                        value_141 = local_t2p_l6912_2f12276bd6_5
                        value_142 = value_141 == ">"
                        value_143 = value_142
                        if not value_142:
                            value_144 = local_t2p_l6912_2f12276bd6_5
                            value_145 = value_144 == " "
                            value_143 = value_145
                        if value_143:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l6921_ff9dd064a7_145 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_147 = local_t2p_l6921_ff9dd064a7_145
                                            value_148 = local_t2p_l6914_eebb279e0e_74.get()
                                            if value_148 is None:
                                                raise PortableFault(1, None)
                                            value_149 = value_148.get()
                                            value_150 = (value_149._fields[6].get() if value_149._addressed & (1 << 6) else value_149._fields[6])
                                            if value_150 is None:
                                                raise PortableFault(1, None)
                                            value_151 = value_150.get()
                                            value_152 = len(value_151.cells)
                                            value_153 = int(value_152) & ((1 << 64) - 1)
                                            value_154 = float(value_153)
                                            value_155 = value_147 < value_154
                                            value_156 = value_155
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_156:
                                            break
                                        try:
                                            def value_157():
                                                nonlocal local_t2p_l6912_2f12276bd6_5, local_t2p_l6913_c6b5bac291_40, local_t2p_l6921_ff9dd064a7_145
                                                with _roots.heap.statement_context:
                                                    value_158 = local_t2p_l6916_0cbfc424d4_79.get()
                                                    _stmt_stack[-1].append(value_158)
                                                    if value_158 is None:
                                                        raise PortableFault(1, None)
                                                    value_159 = value_158.get()
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = local_t2p_l6914_eebb279e0e_74.get()
                                                    _stmt_stack[-1].append(value_160)
                                                    if value_160 is None:
                                                        raise PortableFault(1, None)
                                                    value_161 = value_160.get()
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = (value_161._fields[6].get() if value_161._addressed & (1 << 6) else value_161._fields[6])
                                                    _stmt_stack[-1].append(value_162)
                                                    if value_162 is None:
                                                        raise PortableFault(1, None)
                                                    value_163 = value_162.get()
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = local_t2p_l6921_ff9dd064a7_145
                                                    value_165 = value_164
                                                    if math.isnan(value_165):
                                                        value_165 = 0
                                                    elif math.isinf(value_165):
                                                        value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                                                    else:
                                                        value_165 = int(value_165)
                                                    value_166 = int(value_165) & ((1 << 64) - 1)
                                                    if value_166 < 0 or value_166 >= len(value_163.cells):
                                                        raise PortableFault(1, None)
                                                    value_167 = value_163.cells[value_166].get()
                                                    value_168 = value_159.capacity
                                                    try:
                                                        value_159.cells.append(_Cell(value_167))
                                                        value_169 = len(value_159.cells)
                                                        value_159.capacity = value_168 if value_169 <= value_168 else max(value_169, max(1, value_168 * 2))
                                                        if value_159.capacity != value_168:
                                                            value_159.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_157()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_170():
                                                nonlocal local_t2p_l6912_2f12276bd6_5, local_t2p_l6913_c6b5bac291_40, local_t2p_l6921_ff9dd064a7_145
                                                try:
                                                    value_171 = local_t2p_l6921_ff9dd064a7_145
                                                    value_172 = value_171 + 1.0
                                                    local_t2p_l6921_ff9dd064a7_145 = value_172
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_170()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            _stmt_stack.append([])
                            try:
                                value_173 = _Cell("t2p: unsupported relative selector combinator")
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6922_eb9843ff16_174 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_176 = local_t2p_l6922_eb9843ff16_174
                            value_177 = local_t2p_l6916_0cbfc424d4_79.get()
                            if value_177 is None:
                                raise PortableFault(1, None)
                            value_178 = value_177.get()
                            value_179 = len(value_178.cells)
                            value_180 = int(value_179) & ((1 << 64) - 1)
                            value_181 = float(value_180)
                            value_182 = value_176 < value_181
                            value_183 = value_182
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_183:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_184 = local_t2p_l6916_0cbfc424d4_79.get()
                                    if value_184 is None:
                                        raise PortableFault(1, None)
                                    value_185 = value_184.get()
                                    value_186 = local_t2p_l6922_eb9843ff16_174
                                    value_187 = value_186
                                    if math.isnan(value_187):
                                        value_187 = 0
                                    elif math.isinf(value_187):
                                        value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                                    else:
                                        value_187 = int(value_187)
                                    value_188 = int(value_187) & ((1 << 64) - 1)
                                    if value_188 < 0 or value_188 >= len(value_185.cells):
                                        raise PortableFault(1, None)
                                    value_189 = value_185.cells[value_188].get()
                                    local_t2p_l6923_7b93615e67_189 = value_189
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_191 = local_t2p_l6910_c67520a1b4_3.get()
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = local_t2p_l6923_7b93615e67_189
                                    value_194 = _Cell(value_193)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_192, value_194)
                                    _stmt_stack[-1].append(value_195)
                                    local_t2p_l6924_6c98e25b59_195 = _roots.bind(_Cell(value_195))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_197 = local_t2p_l6924_6c98e25b59_195.get()
                                    _stmt_stack[-1].append(value_197)
                                    if value_197 is None:
                                        raise PortableFault(1, None)
                                    value_198 = value_197.get()
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = (value_198._fields[2].get() if value_198._addressed & (1 << 2) else value_198._fields[2])
                                    value_200 = value_199 == ""
                                    if value_200:
                                        def value_201():
                                            nonlocal local_t2p_l6912_2f12276bd6_5, local_t2p_l6913_c6b5bac291_40, local_t2p_l6922_eb9843ff16_174, local_t2p_l6923_7b93615e67_189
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
                                        value_201()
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
                                    local_t2p_l6925_b9520478e4_201 = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        value_203 = local_t2p_l6909_2826a54cad_2.get()
                                        local_t2p_l6926_0bcec5f1d3_203 = value_203
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_205 = local_t2p_l6926_0bcec5f1d3_203
                                                value_206 = local_t2p_l6913_c6b5bac291_40
                                                value_207 = value_205 < value_206
                                                value_208 = value_207
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_208:
                                                break
                                            try:
                                                def value_209():
                                                    nonlocal local_t2p_l6912_2f12276bd6_5, local_t2p_l6913_c6b5bac291_40, local_t2p_l6922_eb9843ff16_174, local_t2p_l6923_7b93615e67_189, local_t2p_l6925_b9520478e4_201, local_t2p_l6926_0bcec5f1d3_203
                                                    with _roots.heap.statement_context:
                                                        value_210 = local_t2p_l6907_4279a7ff70_0.get()
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = local_t2p_l6908_2d2cec6172_1.get()
                                                        _stmt_stack[-1].append(value_212)
                                                        if value_212 is None:
                                                            raise PortableFault(1, None)
                                                        value_213 = value_212.get()
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = local_t2p_l6926_0bcec5f1d3_203
                                                        value_215 = value_214
                                                        if math.isnan(value_215):
                                                            value_215 = 0
                                                        elif math.isinf(value_215):
                                                            value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                                                        else:
                                                            value_215 = int(value_215)
                                                        value_216 = int(value_215) & ((1 << 64) - 1)
                                                        if value_216 < 0 or value_216 >= len(value_213.cells):
                                                            raise PortableFault(1, None)
                                                        value_217 = value_213.cells[value_216].get()
                                                        value_218 = _Cell(value_217)
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = local_t2p_l6910_c67520a1b4_3.get()
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = _Cell(value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = local_t2p_l6923_7b93615e67_189
                                                        value_222 = _Cell(value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = fn_t2p_rt_css_selectors_ts_simple_6332____3f4be0950c(state, value_211, value_218, value_220, value_222)
                                                        value_224 = not (value_223)
                                                        if value_224:
                                                            try:
                                                                local_t2p_l6925_b9520478e4_201 = False
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                value_209()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_225():
                                                    nonlocal local_t2p_l6912_2f12276bd6_5, local_t2p_l6913_c6b5bac291_40, local_t2p_l6922_eb9843ff16_174, local_t2p_l6923_7b93615e67_189, local_t2p_l6925_b9520478e4_201, local_t2p_l6926_0bcec5f1d3_203
                                                    try:
                                                        value_226 = local_t2p_l6926_0bcec5f1d3_203
                                                        value_227 = value_226 + 1.0
                                                        local_t2p_l6926_0bcec5f1d3_203 = value_227
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_225()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_228 = local_t2p_l6925_b9520478e4_201
                                    value_229 = value_228
                                    if value_228:
                                        value_230 = local_t2p_l6913_c6b5bac291_40
                                        value_231 = local_t2p_l6908_2d2cec6172_1.get()
                                        _stmt_stack[-1].append(value_231)
                                        if value_231 is None:
                                            raise PortableFault(1, None)
                                        value_232 = value_231.get()
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = len(value_232.cells)
                                        value_234 = int(value_233) & ((1 << 64) - 1)
                                        value_235 = float(value_234)
                                        value_236 = value_230 == value_235
                                        value_237 = value_236
                                        if not value_236:
                                            value_238 = local_t2p_l6907_4279a7ff70_0.get()
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _Cell(value_238)
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = local_t2p_l6908_2d2cec6172_1.get()
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = _Cell(value_240)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = local_t2p_l6913_c6b5bac291_40
                                            value_243 = _Cell(value_242)
                                            _stmt_stack[-1].append(value_243)
                                            value_244 = local_t2p_l6910_c67520a1b4_3.get()
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = _Cell(value_244)
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = local_t2p_l6923_7b93615e67_189
                                            value_247 = _Cell(value_246)
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = fn_t2p_rt_css_selectors_ts_relativeMatches__13eb4c8d35(state, value_239, value_241, value_243, value_245, value_247)
                                            value_237 = value_248
                                        value_229 = value_237
                                    if value_229:
                                        def value_249():
                                            nonlocal local_t2p_l6912_2f12276bd6_5, local_t2p_l6913_c6b5bac291_40, local_t2p_l6922_eb9843ff16_174, local_t2p_l6923_7b93615e67_189, local_t2p_l6925_b9520478e4_201
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_249()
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
                                    value_250 = local_t2p_l6912_2f12276bd6_5
                                    value_251 = value_250 == " "
                                    if value_251:
                                        def value_252():
                                            nonlocal local_t2p_l6912_2f12276bd6_5, local_t2p_l6913_c6b5bac291_40, local_t2p_l6922_eb9843ff16_174, local_t2p_l6923_7b93615e67_189, local_t2p_l6925_b9520478e4_201
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l6927_d55b06c766_252 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_254 = local_t2p_l6927_d55b06c766_252
                                                            value_255 = local_t2p_l6924_6c98e25b59_195.get()
                                                            if value_255 is None:
                                                                raise PortableFault(1, None)
                                                            value_256 = value_255.get()
                                                            value_257 = (value_256._fields[6].get() if value_256._addressed & (1 << 6) else value_256._fields[6])
                                                            if value_257 is None:
                                                                raise PortableFault(1, None)
                                                            value_258 = value_257.get()
                                                            value_259 = len(value_258.cells)
                                                            value_260 = int(value_259) & ((1 << 64) - 1)
                                                            value_261 = float(value_260)
                                                            value_262 = value_254 < value_261
                                                            value_263 = value_262
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_263:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_264 = local_t2p_l6916_0cbfc424d4_79.get()
                                                                _stmt_stack[-1].append(value_264)
                                                                if value_264 is None:
                                                                    raise PortableFault(1, None)
                                                                value_265 = value_264.get()
                                                                _stmt_stack[-1].append(value_265)
                                                                value_266 = local_t2p_l6924_6c98e25b59_195.get()
                                                                _stmt_stack[-1].append(value_266)
                                                                if value_266 is None:
                                                                    raise PortableFault(1, None)
                                                                value_267 = value_266.get()
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = (value_267._fields[6].get() if value_267._addressed & (1 << 6) else value_267._fields[6])
                                                                _stmt_stack[-1].append(value_268)
                                                                if value_268 is None:
                                                                    raise PortableFault(1, None)
                                                                value_269 = value_268.get()
                                                                _stmt_stack[-1].append(value_269)
                                                                value_270 = local_t2p_l6927_d55b06c766_252
                                                                value_271 = value_270
                                                                if math.isnan(value_271):
                                                                    value_271 = 0
                                                                elif math.isinf(value_271):
                                                                    value_271 = ((1 << 64) - 1) if value_271 > 0 else 0
                                                                else:
                                                                    value_271 = int(value_271)
                                                                value_272 = int(value_271) & ((1 << 64) - 1)
                                                                if value_272 < 0 or value_272 >= len(value_269.cells):
                                                                    raise PortableFault(1, None)
                                                                value_273 = value_269.cells[value_272].get()
                                                                value_274 = value_265.capacity
                                                                try:
                                                                    value_265.cells.append(_Cell(value_273))
                                                                    value_275 = len(value_265.cells)
                                                                    value_265.capacity = value_274 if value_275 <= value_274 else max(value_275, max(1, value_274 * 2))
                                                                    if value_265.capacity != value_274:
                                                                        value_265.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_276 = local_t2p_l6927_d55b06c766_252
                                                                value_277 = value_276 + 1.0
                                                                local_t2p_l6927_d55b06c766_252 = value_277
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_252()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_278 = local_t2p_l6922_eb9843ff16_174
                                value_279 = value_278 + 1.0
                                local_t2p_l6922_eb9843ff16_174 = value_279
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
                return False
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

_linked_fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971 = False
def fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971(state, local_t2p_l6928_002e5f64a5_0, local_t2p_l6929_916985469d_1, local_t2p_l6930_94eb40f00e_2, local_t2p_l6931_0e41ee909d_3, local_t2p_l6932_f92e1c0101_4) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971"
    global _linked_fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971 = True
    with state._heap.frame(state, (local_t2p_l6928_002e5f64a5_0, local_t2p_l6929_916985469d_1, local_t2p_l6930_94eb40f00e_2, local_t2p_l6931_0e41ee909d_3, local_t2p_l6932_f92e1c0101_4,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.match_at(state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2, local_t2p_l6928_002e5f64a5_0, local_t2p_l6929_916985469d_1, local_t2p_l6930_94eb40f00e_2, local_t2p_l6931_0e41ee909d_3, local_t2p_l6932_f92e1c0101_4)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6932_f92e1c0101_4.get()
                value_7 = value_6 < 0.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l6931_0e41ee909d_3.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = local_t2p_l6932_f92e1c0101_4.get()
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_10, value_12)
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                    value_16 = value_15 == ""
                    value_8 = value_16
                if value_8:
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
            try:
                value_17 = local_t2p_l6930_94eb40f00e_2.get()
                local_t2p_l6933_342398d4c0_17 = value_17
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
                        value_19 = local_t2p_l6933_342398d4c0_17
                        value_20 = value_19 > 0.0
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l6928_002e5f64a5_0.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l6929_916985469d_1.get()
                            _stmt_stack[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l6933_342398d4c0_17
                            value_27 = value_26 - 1.0
                            value_28 = value_27
                            if math.isnan(value_28):
                                value_28 = 0
                            elif math.isinf(value_28):
                                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                            else:
                                value_28 = int(value_28)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            if value_29 < 0 or value_29 >= len(value_25.cells):
                                raise PortableFault(1, None)
                            value_30 = value_25.cells[value_29].get()
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("type")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_23, value_31, value_32)
                            value_34 = value_33 != "Combinator"
                            value_21 = value_34
                        value_35 = value_21
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_35:
                        break
                    try:
                        try:
                            value_36 = local_t2p_l6933_342398d4c0_17
                            value_37 = value_36 - 1.0
                            local_t2p_l6933_342398d4c0_17 = value_37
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
                        pass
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
            _stmt_stack.append([])
            try:
                try:
                    value_38 = local_t2p_l6933_342398d4c0_17
                    local_t2p_l6934_8b77bc8877_38 = value_38
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_40 = local_t2p_l6934_8b77bc8877_38
                            value_41 = local_t2p_l6930_94eb40f00e_2.get()
                            value_42 = value_40 < value_41
                            value_43 = value_42
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_43:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l6928_002e5f64a5_0.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l6929_916985469d_1.get()
                                _stmt_stack[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l6934_8b77bc8877_38
                                value_49 = value_48
                                if math.isnan(value_49):
                                    value_49 = 0
                                elif math.isinf(value_49):
                                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                else:
                                    value_49 = int(value_49)
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                if value_50 < 0 or value_50 >= len(value_47.cells):
                                    raise PortableFault(1, None)
                                value_51 = value_47.cells[value_50].get()
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l6931_0e41ee909d_3.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l6932_f92e1c0101_4.get()
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = fn_t2p_rt_css_selectors_ts_simple_6332____3f4be0950c(state, value_45, value_52, value_54, value_56)
                                value_58 = not (value_57)
                                if value_58:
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
                                value_59 = local_t2p_l6934_8b77bc8877_38
                                value_60 = value_59 + 1.0
                                local_t2p_l6934_8b77bc8877_38 = value_60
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
                value_61 = local_t2p_l6933_342398d4c0_17
                value_62 = value_61 == 0.0
                if value_62:
                    try:
                        return True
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
                value_63 = local_t2p_l6928_002e5f64a5_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l6929_916985469d_1.get()
                _stmt_stack[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l6933_342398d4c0_17
                value_68 = value_67 - 1.0
                value_69 = value_68
                if math.isnan(value_69):
                    value_69 = 0
                elif math.isinf(value_69):
                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                else:
                    value_69 = int(value_69)
                value_70 = int(value_69) & ((1 << 64) - 1)
                if value_70 < 0 or value_70 >= len(value_66.cells):
                    raise PortableFault(1, None)
                value_71 = value_66.cells[value_70].get()
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("name")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_64, value_72, value_73)
                local_t2p_l6935_88d952c5c5_74 = value_74
            except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l6933_342398d4c0_17
                value_77 = value_76 - 1.0
                local_t2p_l6936_46ca3a9036_77 = value_77
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l6935_88d952c5c5_74
                value_80 = value_79 == ">"
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l6928_002e5f64a5_0.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l6929_916985469d_1.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l6936_46ca3a9036_77
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l6931_0e41ee909d_3.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l6931_0e41ee909d_3.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l6932_f92e1c0101_4.get()
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_90, value_92)
                        _stmt_stack[-1].append(value_93)
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = (value_94._fields[5].get() if value_94._addressed & (1 << 5) else value_94._fields[5])
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971(state, value_82, value_84, value_86, value_88, value_96)
                        return value_97
                    except (_Return, _Thrown) as _stmt_error:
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
                value_98 = local_t2p_l6935_88d952c5c5_74
                value_99 = value_98 == " "
                if value_99:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l6931_0e41ee909d_3.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l6932_f92e1c0101_4.get()
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_101, value_103)
                        _stmt_stack[-1].append(value_104)
                        if value_104 is None:
                            raise PortableFault(1, None)
                        value_105 = value_104.get()
                        _stmt_stack[-1].append(value_105)
                        value_106 = (value_105._fields[5].get() if value_105._addressed & (1 << 5) else value_105._fields[5])
                        local_t2p_l6937_b4be1474aa_106 = value_106
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_108 = local_t2p_l6937_b4be1474aa_106
                                value_109 = value_108 >= 0.0
                                value_110 = value_109
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_110:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l6928_002e5f64a5_0.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l6929_916985469d_1.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l6936_46ca3a9036_77
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l6931_0e41ee909d_3.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l6937_b4be1474aa_106
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971(state, value_112, value_114, value_116, value_118, value_120)
                                    if value_121:
                                        def value_122():
                                            nonlocal local_t2p_l6933_342398d4c0_17, local_t2p_l6935_88d952c5c5_74, local_t2p_l6936_46ca3a9036_77, local_t2p_l6937_b4be1474aa_106
                                            with _roots.heap.statement_context:
                                                return (True,)
                                        _forwarded = value_122()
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
                                    value_123 = local_t2p_l6931_0e41ee909d_3.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l6937_b4be1474aa_106
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = fn_t2p_rt_css_selectors_ts_readNode_4235____bfe2b86f7d(state, value_124, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    if value_127 is None:
                                        raise PortableFault(1, None)
                                    value_128 = value_127.get()
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = (value_128._fields[5].get() if value_128._addressed & (1 << 5) else value_128._fields[5])
                                    local_t2p_l6937_b4be1474aa_106 = value_129
                                except (_Return, _Thrown) as _stmt_error:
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
                                pass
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
                value_130 = local_t2p_l6935_88d952c5c5_74
                value_131 = value_130 == "+"
                if value_131:
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l6928_002e5f64a5_0.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l6929_916985469d_1.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l6936_46ca3a9036_77
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l6931_0e41ee909d_3.get()
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l6931_0e41ee909d_3.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l6932_f92e1c0101_4.get()
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = fn_t2p_rt_css_selectors_ts_previous_9891____48c487a8c0(state, value_141, value_143)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971(state, value_133, value_135, value_137, value_139, value_145)
                        return value_146
                    except (_Return, _Thrown) as _stmt_error:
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
                value_147 = local_t2p_l6935_88d952c5c5_74
                value_148 = value_147 == "~"
                if value_148:
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l6931_0e41ee909d_3.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l6932_f92e1c0101_4.get()
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = fn_t2p_rt_css_selectors_ts_previous_9891____48c487a8c0(state, value_150, value_152)
                        local_t2p_l6938_3da2d68dc3_153 = value_153
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_155 = local_t2p_l6938_3da2d68dc3_153
                                value_156 = value_155 >= 0.0
                                value_157 = value_156
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_157:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l6928_002e5f64a5_0.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = local_t2p_l6929_916985469d_1.get()
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = local_t2p_l6936_46ca3a9036_77
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = local_t2p_l6931_0e41ee909d_3.get()
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = local_t2p_l6938_3da2d68dc3_153
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971(state, value_159, value_161, value_163, value_165, value_167)
                                    if value_168:
                                        def value_169():
                                            nonlocal local_t2p_l6933_342398d4c0_17, local_t2p_l6935_88d952c5c5_74, local_t2p_l6936_46ca3a9036_77, local_t2p_l6938_3da2d68dc3_153
                                            with _roots.heap.statement_context:
                                                return (True,)
                                        _forwarded = value_169()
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
                                    value_170 = local_t2p_l6931_0e41ee909d_3.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = local_t2p_l6938_3da2d68dc3_153
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = fn_t2p_rt_css_selectors_ts_previous_9891____48c487a8c0(state, value_171, value_173)
                                    local_t2p_l6938_3da2d68dc3_153 = value_174
                                except (_Return, _Thrown) as _stmt_error:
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
                                pass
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
                value_175 = _Cell("t2p: CSS combinator requires its original protocol")
                _stmt_stack[-1].append(value_175)
                value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_175)
                _stmt_stack[-1].append(value_176)
            except (_Return, _Thrown) as _stmt_error:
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
                return False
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

_linked_fn_t2p_rt_css_selectors_ts_cssMatches_12936_582201f75b = False
def fn_t2p_rt_css_selectors_ts_cssMatches_12936_582201f75b(state, local_t2p_l6939_926f7b1324_0, local_t2p_l6940_73a2f333eb_1, local_t2p_l6941_0bd144af07_2, local_t2p_l6942_a77d90166b_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatches_12936_582201f75b"
    global _linked_fn_t2p_rt_css_selectors_ts_cssMatches_12936_582201f75b, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_selectors_ts_cssMatches_12936_582201f75b:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_selectors_ts_cssMatches_12936_582201f75b = True
    with state._heap.frame(state, (local_t2p_l6939_926f7b1324_0, local_t2p_l6940_73a2f333eb_1, local_t2p_l6941_0bd144af07_2, local_t2p_l6942_a77d90166b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6941_0bd144af07_2.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                value_8 = value_7 != "no-quirks"
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: CSS selector matching requires the admitted document mode")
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
                value_11 = local_t2p_l6939_926f7b1324_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6940_73a2f333eb_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("type")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_12, value_14, value_15)
                value_17 = value_16 != "Selector"
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: native CSS selector node missing")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_18)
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
                value_20 = local_t2p_l6939_926f7b1324_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l6939_926f7b1324_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l6940_73a2f333eb_1.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("children")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_23, value_25, value_26)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_21, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l6943_cc4eaef3e8_29 = value_29
                _roots.scopes[-1].append(local_t2p_l6943_cc4eaef3e8_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l6943_cc4eaef3e8_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_35 != 0.0
                value_37 = value_36
                if value_36:
                    value_38 = local_t2p_l6939_926f7b1324_0.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l6943_cc4eaef3e8_29
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l6943_cc4eaef3e8_29
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = len(value_43.cells)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    value_46 = float(value_45)
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l6941_0bd144af07_2.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l6942_a77d90166b_3.get()
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = fn_t2p_rt_css_selectors_ts_matchAt_11901____e817939971(state, value_39, value_41, value_47, value_49, value_51)
                    value_37 = value_52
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

_linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_1_526c5f22e3 = False
def fn_t2p_rt_css_selectors_ts_cssMatchesList_1_526c5f22e3(state, local_t2p_l6944_02a6daef81_0, local_t2p_l6945_c5bc2759b8_1, local_t2p_l6946_6f4cff8fc8_2, local_t2p_l6947_fc52ab0661_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatchesList_1_526c5f22e3"
    global _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_1_526c5f22e3, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_1_526c5f22e3:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_1_526c5f22e3 = True
    with state._heap.frame(state, (local_t2p_l6944_02a6daef81_0, local_t2p_l6945_c5bc2759b8_1, local_t2p_l6946_6f4cff8fc8_2, local_t2p_l6947_fc52ab0661_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6944_02a6daef81_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6944_02a6daef81_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6945_c5bc2759b8_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("children")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_8, value_10, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_6, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l6948_26cf595b48_14 = value_14
                _roots.scopes[-1].append(local_t2p_l6948_26cf595b48_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l6949_baf8406556_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l6949_baf8406556_15
                            value_18 = local_t2p_l6948_26cf595b48_14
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
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l6944_02a6daef81_0.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l6948_26cf595b48_14
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l6949_baf8406556_15
                                value_30 = value_29
                                if math.isnan(value_30):
                                    value_30 = 0
                                elif math.isinf(value_30):
                                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                else:
                                    value_30 = int(value_30)
                                value_31 = int(value_30) & ((1 << 64) - 1)
                                if value_31 < 0 or value_31 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_32 = value_28.cells[value_31].get()
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l6946_6f4cff8fc8_2.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l6947_fc52ab0661_3.get()
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = fn_t2p_rt_css_selectors_ts_cssMatches_12936_582201f75b(state, value_26, value_33, value_35, value_37)
                                if value_38:
                                    try:
                                        return True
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
                                value_39 = local_t2p_l6949_baf8406556_15
                                value_40 = value_39 + 1.0
                                local_t2p_l6949_baf8406556_15 = value_40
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
                return False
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

_linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_09d3e44ff1 = False
def fn_t2p_rt_css_selectors_ts_cssSpecificity_1_09d3e44ff1(state, local_t2p_l6950_6686cd2221_0, local_t2p_l6951_8c9e690a74_1):
    "Generated function: fn_t2p_rt_css_selectors_ts_cssSpecificity_1_09d3e44ff1"
    global _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_09d3e44ff1, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_09d3e44ff1:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_09d3e44ff1 = True
    with state._heap.frame(state, (local_t2p_l6950_6686cd2221_0, local_t2p_l6951_8c9e690a74_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
                        local_t2p_l6952_cfbc250225_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l6952_cfbc250225_3)
                    value_6 = value_5
                local_t2p_l6953_35481ac164_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l6950_6686cd2221_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6950_6686cd2221_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6951_8c9e690a74_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("children")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_11, value_13, value_14)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_9, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l6954_988215dbdc_17 = value_17
                _roots.scopes[-1].append(local_t2p_l6954_988215dbdc_17)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l6955_33fee13fb0_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_20 = local_t2p_l6955_33fee13fb0_18
                            value_21 = local_t2p_l6954_988215dbdc_17
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            try:
                                value_28 = local_t2p_l6954_988215dbdc_17
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                value_30 = local_t2p_l6955_33fee13fb0_18
                                value_31 = value_30
                                if math.isnan(value_31):
                                    value_31 = 0
                                elif math.isinf(value_31):
                                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                else:
                                    value_31 = int(value_31)
                                value_32 = int(value_31) & ((1 << 64) - 1)
                                if value_32 < 0 or value_32 >= len(value_29.cells):
                                    raise PortableFault(1, None)
                                value_33 = value_29.cells[value_32].get()
                                local_t2p_l6956_ea06cc128a_33 = value_33
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l6950_6686cd2221_0.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l6956_ea06cc128a_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell("type")
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_36, value_38, value_39)
                                local_t2p_l6957_aa469a174d_40 = value_40
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_42 = local_t2p_l6957_aa469a174d_40
                                value_43 = value_42 == "IdSelector"
                                if value_43:
                                    try:
                                        value_44 = None
                                        try:
                                            value_46 = local_t2p_l6953_35481ac164_6.get()
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_45 = value_47
                                        except PortableFault as value_48:
                                            value_44 = value_48
                                            value_45 = None
                                        value_49 = local_t2p_l6953_35481ac164_6.get()
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                        value_52 = value_51 + 1.0
                                        if value_44 is not None:
                                            raise value_44
                                        value_45._cell(0).value = value_52
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l6957_aa469a174d_40
                                        value_54 = value_53 == "ClassSelector"
                                        value_55 = value_54
                                        if not value_54:
                                            value_56 = local_t2p_l6957_aa469a174d_40
                                            value_57 = value_56 == "AttributeSelector"
                                            value_55 = value_57
                                        if value_55:
                                            def value_58():
                                                nonlocal local_t2p_l6955_33fee13fb0_18, local_t2p_l6956_ea06cc128a_33, local_t2p_l6957_aa469a174d_40
                                                try:
                                                    value_59 = None
                                                    try:
                                                        value_61 = local_t2p_l6953_35481ac164_6.get()
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.get()
                                                        value_60 = value_62
                                                    except PortableFault as value_63:
                                                        value_59 = value_63
                                                        value_60 = None
                                                    value_64 = local_t2p_l6953_35481ac164_6.get()
                                                    if value_64 is None:
                                                        raise PortableFault(1, None)
                                                    value_65 = value_64.get()
                                                    value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                                                    value_67 = value_66 + 1.0
                                                    if value_59 is not None:
                                                        raise value_59
                                                    value_60._cell(1).value = value_67
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_58()
                                        else:
                                            def value_68():
                                                nonlocal local_t2p_l6955_33fee13fb0_18, local_t2p_l6956_ea06cc128a_33, local_t2p_l6957_aa469a174d_40
                                                with _roots.heap.statement_context:
                                                    value_69 = local_t2p_l6957_aa469a174d_40
                                                    value_70 = value_69 == "TypeSelector"
                                                    if value_70:
                                                        with _roots.heap.statement_context:
                                                            value_71 = local_t2p_l6950_6686cd2221_0.get()
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = _Cell(value_71)
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = local_t2p_l6956_ea06cc128a_33
                                                            value_74 = _Cell(value_73)
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = _Cell("name")
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_72, value_74, value_75)
                                                            value_77 = value_76 != "*"
                                                            if value_77:
                                                                try:
                                                                    value_78 = None
                                                                    try:
                                                                        value_80 = local_t2p_l6953_35481ac164_6.get()
                                                                        if value_80 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_81 = value_80.get()
                                                                        value_79 = value_81
                                                                    except PortableFault as value_82:
                                                                        value_78 = value_82
                                                                        value_79 = None
                                                                    value_83 = local_t2p_l6953_35481ac164_6.get()
                                                                    if value_83 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_84 = value_83.get()
                                                                    value_85 = (value_84._fields[2].get() if value_84._addressed & (1 << 2) else value_84._fields[2])
                                                                    value_86 = value_85 + 1.0
                                                                    if value_78 is not None:
                                                                        raise value_78
                                                                    value_79._cell(2).value = value_86
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l6957_aa469a174d_40
                                                            value_88 = value_87 == "PseudoElementSelector"
                                                            if value_88:
                                                                try:
                                                                    value_89 = None
                                                                    try:
                                                                        value_91 = local_t2p_l6953_35481ac164_6.get()
                                                                        if value_91 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_92 = value_91.get()
                                                                        value_90 = value_92
                                                                    except PortableFault as value_93:
                                                                        value_89 = value_93
                                                                        value_90 = None
                                                                    value_94 = local_t2p_l6953_35481ac164_6.get()
                                                                    if value_94 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_95 = value_94.get()
                                                                    value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                                                                    value_97 = value_96 + 1.0
                                                                    if value_89 is not None:
                                                                        raise value_89
                                                                    value_90._cell(2).value = value_97
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_98 = local_t2p_l6957_aa469a174d_40
                                                                    value_99 = value_98 == "PseudoClassSelector"
                                                                    if value_99:
                                                                        with _roots.heap.statement_context:
                                                                            value_100 = local_t2p_l6950_6686cd2221_0.get()
                                                                            _stmt_stack[-1].append(value_100)
                                                                            value_101 = _Cell(value_100)
                                                                            _stmt_stack[-1].append(value_101)
                                                                            value_102 = local_t2p_l6956_ea06cc128a_33
                                                                            value_103 = _Cell(value_102)
                                                                            _stmt_stack[-1].append(value_103)
                                                                            value_104 = _Cell("name")
                                                                            _stmt_stack[-1].append(value_104)
                                                                            value_105 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_101, value_103, value_104)
                                                                            value_106 = _Cell(value_105)
                                                                            _stmt_stack[-1].append(value_106)
                                                                            value_107 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_106)
                                                                            local_t2p_l6958_e5c604ac04_107 = value_107
                                                                        with _roots.heap.statement_context:
                                                                            value_109 = local_t2p_l6958_e5c604ac04_107
                                                                            value_110 = value_109 == "where"
                                                                            if value_110:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Continue()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_111 = local_t2p_l6958_e5c604ac04_107
                                                                            value_112 = value_111 == "is"
                                                                            value_113 = value_112
                                                                            if not value_112:
                                                                                value_114 = local_t2p_l6958_e5c604ac04_107
                                                                                value_115 = value_114 == "not"
                                                                                value_113 = value_115
                                                                            value_116 = value_113
                                                                            if not value_113:
                                                                                value_117 = local_t2p_l6958_e5c604ac04_107
                                                                                value_118 = value_117 == "has"
                                                                                value_116 = value_118
                                                                            if value_116:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_119 = local_t2p_l6950_6686cd2221_0.get()
                                                                                        _stmt_stack[-1].append(value_119)
                                                                                        value_120 = _Cell(value_119)
                                                                                        _stmt_stack[-1].append(value_120)
                                                                                        value_121 = local_t2p_l6950_6686cd2221_0.get()
                                                                                        _stmt_stack[-1].append(value_121)
                                                                                        value_122 = _Cell(value_121)
                                                                                        _stmt_stack[-1].append(value_122)
                                                                                        value_123 = local_t2p_l6956_ea06cc128a_33
                                                                                        value_124 = _Cell(value_123)
                                                                                        _stmt_stack[-1].append(value_124)
                                                                                        value_125 = _Cell("children")
                                                                                        _stmt_stack[-1].append(value_125)
                                                                                        value_126 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_122, value_124, value_125)
                                                                                        value_127 = _Cell(value_126)
                                                                                        _stmt_stack[-1].append(value_127)
                                                                                        value_128 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_120, value_127)
                                                                                        _stmt_stack[-1].append(value_128)
                                                                                        local_t2p_l6959_5d39d05d06_128 = value_128
                                                                                        _roots.scopes[-1].append(local_t2p_l6959_5d39d05d06_128)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_130 = local_t2p_l6950_6686cd2221_0.get()
                                                                                        _stmt_stack[-1].append(value_130)
                                                                                        value_131 = _Cell(value_130)
                                                                                        _stmt_stack[-1].append(value_131)
                                                                                        value_132 = local_t2p_l6950_6686cd2221_0.get()
                                                                                        _stmt_stack[-1].append(value_132)
                                                                                        value_133 = _Cell(value_132)
                                                                                        _stmt_stack[-1].append(value_133)
                                                                                        value_134 = local_t2p_l6959_5d39d05d06_128
                                                                                        if value_134 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_135 = value_134.get()
                                                                                        _stmt_stack[-1].append(value_135)
                                                                                        value_136 = 0.0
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
                                                                                        value_139 = _Cell(value_138)
                                                                                        _stmt_stack[-1].append(value_139)
                                                                                        value_140 = _Cell("children")
                                                                                        _stmt_stack[-1].append(value_140)
                                                                                        value_141 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_133, value_139, value_140)
                                                                                        value_142 = _Cell(value_141)
                                                                                        _stmt_stack[-1].append(value_142)
                                                                                        value_143 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_131, value_142)
                                                                                        _stmt_stack[-1].append(value_143)
                                                                                        local_t2p_l6960_e541034e45_143 = _roots.bind(_Cell(value_143))
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_145():
                                                                                            nonlocal local_t2p_l6955_33fee13fb0_18, local_t2p_l6956_ea06cc128a_33, local_t2p_l6957_aa469a174d_40, local_t2p_l6958_e5c604ac04_107
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_146 = Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
                                                                                                    local_t2p_l6961_98ac622fb6_146 = _roots.bind(_Cell(value_146))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_148 = _roots.keep(local_t2p_l6961_98ac622fb6_146)
                                                                                                value_149 = value_148
                                                                                            return value_149
                                                                                        value_150 = _roots.keep(value_145())
                                                                                        local_t2p_l6962_fe9d277f57_150 = _roots.bind(_Cell(value_150))
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_152():
                                                                                            nonlocal local_t2p_l6955_33fee13fb0_18, local_t2p_l6956_ea06cc128a_33, local_t2p_l6957_aa469a174d_40, local_t2p_l6958_e5c604ac04_107
                                                                                            try:
                                                                                                local_t2p_l6963_4a59a26d25_152 = 0.0
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            with _roots.heap.statement_context:
                                                                                                while True:
                                                                                                    try:
                                                                                                        value_154 = local_t2p_l6963_4a59a26d25_152
                                                                                                        value_155 = local_t2p_l6960_e541034e45_143.get()
                                                                                                        if value_155 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_156 = value_155.get()
                                                                                                        value_157 = len(value_156.cells)
                                                                                                        value_158 = int(value_157) & ((1 << 64) - 1)
                                                                                                        value_159 = float(value_158)
                                                                                                        value_160 = value_154 < value_159
                                                                                                        value_161 = value_160
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    if not value_161:
                                                                                                        break
                                                                                                    try:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_162 = local_t2p_l6950_6686cd2221_0.get()
                                                                                                                _stmt_stack[-1].append(value_162)
                                                                                                                value_163 = _Cell(value_162)
                                                                                                                _stmt_stack[-1].append(value_163)
                                                                                                                value_164 = local_t2p_l6960_e541034e45_143.get()
                                                                                                                _stmt_stack[-1].append(value_164)
                                                                                                                if value_164 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_165 = value_164.get()
                                                                                                                _stmt_stack[-1].append(value_165)
                                                                                                                value_166 = local_t2p_l6963_4a59a26d25_152
                                                                                                                value_167 = value_166
                                                                                                                if math.isnan(value_167):
                                                                                                                    value_167 = 0
                                                                                                                elif math.isinf(value_167):
                                                                                                                    value_167 = ((1 << 64) - 1) if value_167 > 0 else 0
                                                                                                                else:
                                                                                                                    value_167 = int(value_167)
                                                                                                                value_168 = int(value_167) & ((1 << 64) - 1)
                                                                                                                if value_168 < 0 or value_168 >= len(value_165.cells):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_169 = value_165.cells[value_168].get()
                                                                                                                value_170 = _Cell(value_169)
                                                                                                                _stmt_stack[-1].append(value_170)
                                                                                                                value_171 = fn_t2p_rt_css_selectors_ts_cssSpecificity_1_09d3e44ff1(state, value_163, value_170)
                                                                                                                _stmt_stack[-1].append(value_171)
                                                                                                                local_t2p_l6964_da5fd9159a_171 = value_171
                                                                                                                _roots.scopes[-1].append(local_t2p_l6964_da5fd9159a_171)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_173 = local_t2p_l6964_da5fd9159a_171
                                                                                                                value_174 = _Cell(value_173)
                                                                                                                _stmt_stack[-1].append(value_174)
                                                                                                                value_175 = local_t2p_l6962_fe9d277f57_150.get()
                                                                                                                _stmt_stack[-1].append(value_175)
                                                                                                                value_176 = _Cell(value_175)
                                                                                                                _stmt_stack[-1].append(value_176)
                                                                                                                value_177 = fn_t2p_rt_css_selectors_ts_cssWeightGreater_cb7df98b4c(state, value_174, value_176)
                                                                                                                if value_177:
                                                                                                                    try:
                                                                                                                        value_178 = local_t2p_l6964_da5fd9159a_171
                                                                                                                        local_t2p_l6962_fe9d277f57_150.value = value_178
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
                                                                                                            value_179 = local_t2p_l6963_4a59a26d25_152
                                                                                                            value_180 = value_179 + 1.0
                                                                                                            local_t2p_l6963_4a59a26d25_152 = value_180
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                    except _Continue:
                                                                                                        continue
                                                                                                    except _Break:
                                                                                                        break
                                                                                        value_152()
                                                                                    try:
                                                                                        value_181 = None
                                                                                        try:
                                                                                            value_183 = local_t2p_l6953_35481ac164_6.get()
                                                                                            if value_183 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_184 = value_183.get()
                                                                                            value_182 = value_184
                                                                                        except PortableFault as value_185:
                                                                                            value_181 = value_185
                                                                                            value_182 = None
                                                                                        value_186 = local_t2p_l6953_35481ac164_6.get()
                                                                                        if value_186 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_187 = value_186.get()
                                                                                        value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                                                                        value_189 = local_t2p_l6962_fe9d277f57_150.get()
                                                                                        if value_189 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_190 = value_189.get()
                                                                                        value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
                                                                                        value_192 = value_188 + value_191
                                                                                        if value_181 is not None:
                                                                                            raise value_181
                                                                                        value_182._cell(0).value = value_192
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    try:
                                                                                        value_193 = None
                                                                                        try:
                                                                                            value_195 = local_t2p_l6953_35481ac164_6.get()
                                                                                            if value_195 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_196 = value_195.get()
                                                                                            value_194 = value_196
                                                                                        except PortableFault as value_197:
                                                                                            value_193 = value_197
                                                                                            value_194 = None
                                                                                        value_198 = local_t2p_l6953_35481ac164_6.get()
                                                                                        if value_198 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_199 = value_198.get()
                                                                                        value_200 = (value_199._fields[1].get() if value_199._addressed & (1 << 1) else value_199._fields[1])
                                                                                        value_201 = local_t2p_l6962_fe9d277f57_150.get()
                                                                                        if value_201 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_202 = value_201.get()
                                                                                        value_203 = (value_202._fields[1].get() if value_202._addressed & (1 << 1) else value_202._fields[1])
                                                                                        value_204 = value_200 + value_203
                                                                                        if value_193 is not None:
                                                                                            raise value_193
                                                                                        value_194._cell(1).value = value_204
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    try:
                                                                                        value_205 = None
                                                                                        try:
                                                                                            value_207 = local_t2p_l6953_35481ac164_6.get()
                                                                                            if value_207 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_208 = value_207.get()
                                                                                            value_206 = value_208
                                                                                        except PortableFault as value_209:
                                                                                            value_205 = value_209
                                                                                            value_206 = None
                                                                                        value_210 = local_t2p_l6953_35481ac164_6.get()
                                                                                        if value_210 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_211 = value_210.get()
                                                                                        value_212 = (value_211._fields[2].get() if value_211._addressed & (1 << 2) else value_211._fields[2])
                                                                                        value_213 = local_t2p_l6962_fe9d277f57_150.get()
                                                                                        if value_213 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_214 = value_213.get()
                                                                                        value_215 = (value_214._fields[2].get() if value_214._addressed & (1 << 2) else value_214._fields[2])
                                                                                        value_216 = value_212 + value_215
                                                                                        if value_205 is not None:
                                                                                            raise value_205
                                                                                        value_206._cell(2).value = value_216
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                            else:
                                                                                try:
                                                                                    value_217 = None
                                                                                    try:
                                                                                        value_219 = local_t2p_l6953_35481ac164_6.get()
                                                                                        if value_219 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_220 = value_219.get()
                                                                                        value_218 = value_220
                                                                                    except PortableFault as value_221:
                                                                                        value_217 = value_221
                                                                                        value_218 = None
                                                                                    value_222 = local_t2p_l6953_35481ac164_6.get()
                                                                                    if value_222 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_223 = value_222.get()
                                                                                    value_224 = (value_223._fields[1].get() if value_223._addressed & (1 << 1) else value_223._fields[1])
                                                                                    value_225 = value_224 + 1.0
                                                                                    if value_217 is not None:
                                                                                        raise value_217
                                                                                    value_218._cell(1).value = value_225
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_226 = local_t2p_l6957_aa469a174d_40
                                                                            value_227 = value_226 != "Combinator"
                                                                            if value_227:
                                                                                with _roots.heap.statement_context:
                                                                                    value_228 = _Cell("t2p: CSS specificity syntax requires admission")
                                                                                    _stmt_stack[-1].append(value_228)
                                                                                    value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_228)
                                                                                    _stmt_stack[-1].append(value_229)
                                                                            else:
                                                                                pass
                                            value_68()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_230 = local_t2p_l6955_33fee13fb0_18
                                value_231 = value_230 + 1.0
                                local_t2p_l6955_33fee13fb0_18 = value_231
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
                value_232 = local_t2p_l6953_35481ac164_6.get()
                _roots.operands[0].append(value_232)
                return value_232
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

def fn_t2p_rt_css_selectors_ts_observation_754__c640282e7a(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_observation_754__c640282e7a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = -(1.0)
                        value_2 = -(1.0)
                        value_3 = -(1.0)
                        value_4 = Type_t2p_rt_css_selectors_ts_CssSelectorObser_57451bbd36(False, value_1, value_2, False, value_3)
                        local_t2p_l71387_bb5a102783_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l71387_bb5a102783_4)
                    value_7 = value_6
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

def fn_t2p_rt_css_selectors_ts_reads_4005___ini_6388381067(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_reads_4005___ini_6388381067"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = -(1.0)
                        with _roots.heap.scope_context:
                            try:
                                value_2 = _Vector([], 0)
                                local_t2p_l71388_b58f36c39a_2 = _roots.bind(_Cell(value_2))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_4 = _roots.keep(local_t2p_l71388_b58f36c39a_2)
                            value_5 = value_4
                        with _roots.heap.scope_context:
                            try:
                                value_6 = _Vector([], 0)
                                local_t2p_l71389_ddaeebe66e_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l71389_ddaeebe66e_6)
                            value_9 = value_8
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l71390_84a4a178ac_10 = _roots.bind(_Cell(value_10))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_12 = _roots.keep(local_t2p_l71390_84a4a178ac_10)
                            value_13 = value_12
                        value_14 = _roots.keep(Type_t2p_rt_css_selectors_ts_CssSelectorReads_7cf978a4b0(value_1, value_5, value_9, value_13))
                        local_t2p_l71391_f2dd1e8f8f_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l71391_f2dd1e8f8f_14)
                    value_17 = value_16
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_cb29900b89(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_cb29900b89"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_css_selectors_ts_observation_754__c640282e7a(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_dbb36d4cdb(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_dbb36d4cdb"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_css_selectors_ts_reads_4005___ini_6388381067(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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
