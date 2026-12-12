# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_presentation_ts_RuleText__79e3cc7d7d(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663730373236353733363536653734363137343639366636653566373437335f733532373536633635353436353738373435663333333633383332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_weight_0844df8fee(self):
        return self._cell(0)

    @property
    def _slot_json_02bd175f32(self):
        return self._cell(1)

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(2)

    @property
    def _slot_conditionsKnown_4d06e87c8f(self):
        return self._cell(3)

    @property
    def _slot_enabled_fb9cf75606(self):
        return self._cell(4)

    @property
    def _slot_specificities_bfa22cc7a8(self):
        return self._cell(5)

class Type_t2p_rt_browser_presentation_ts_SheetFram_a251f510eb(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663730373236353733363536653734363137343639366636653566373437335f73353336383635363537343436373236313664363535663333333833313332"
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

class Type_t2p_rt_browser_presentation_ts_NodeFrame_4bfdcd3de1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663730373236353733363536653734363137343639366636653566373437335f7334653666363436353436373236313664363535663334333033363331"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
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

_linked_fn_t2p_rt_browser_presentation_ts_active_90_467062c7d2 = False
def fn_t2p_rt_browser_presentation_ts_active_90_467062c7d2(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_active_90_467062c7d2"
    global _linked_fn_t2p_rt_browser_presentation_ts_active_90_467062c7d2, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_presentation_ts_active_90_467062c7d2:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_presentation_ts_active_90_467062c7d2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_browser_presentation_ts_checked_8_a0fae3c28c.get()
                value_2 = _roots.keep(not (value_1))
                if value_2:
                    with _roots.heap.scope_context:
                        try:
                            state.global_t2p_rt_browser_presentation_ts_checked_8_a0fae3c28c.value = True
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_3 = _Cell("TAGC_PRESENTATION")
                            _roots.operands[-1].append(value_3)
                            value_4 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_3)
                            _roots.operands[-1].append(value_4)
                            local_t2p_l7008_3bd97c5991_4 = _roots.bind(_Cell(value_4))
                        try:
                            value_6 = local_t2p_l7008_3bd97c5991_4.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                            value_9 = value_8
                            if value_8:
                                value_10 = local_t2p_l7008_3bd97c5991_4.get()
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                                value_13 = value_12 == "1"
                                value_9 = value_13
                            state.global_t2p_rt_browser_presentation_ts_enabled_8_385fa049d8.value = value_9
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            try:
                value_14 = state.global_t2p_rt_browser_presentation_ts_enabled_8_385fa049d8.get()
                return value_14
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_0fb2b06b95 = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_0fb2b06b95(state, local_t2p_l7009_78c9aeb9cc_0) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_0fb2b06b95"
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_0fb2b06b95, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_0fb2b06b95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_0fb2b06b95 = True
    with state._heap.frame(state, (local_t2p_l7009_78c9aeb9cc_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_browser_presentation_ts_active_90_467062c7d2(state)
                value_3 = _roots.keep(not (value_2))
                if value_3:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = local_t2p_l7009_78c9aeb9cc_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("width")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l7010_0be1c7b1fe_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l7009_78c9aeb9cc_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("height")
                _roots.operands[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l7011_d14cc40046_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l7009_78c9aeb9cc_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("title")
                _roots.operands[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l7012_c2e11f42b1_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l7010_0be1c7b1fe_8.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 == 3
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l7011_d14cc40046_14.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                    value_28 = value_27 == 3
                    value_25 = value_28
                value_29 = value_25
                if value_25:
                    value_30 = local_t2p_l7010_0be1c7b1fe_8.get()
                    _roots.operands[-1].append(value_30)
                    if value_30.tag != 3:
                        raise PortableFault(1, None)
                    value_31 = value_30._read(0)
                    value_32 = value_31 > 0.0
                    value_29 = value_32
                value_33 = value_29
                if value_29:
                    value_34 = local_t2p_l7011_d14cc40046_14.get()
                    _roots.operands[-1].append(value_34)
                    if value_34.tag != 3:
                        raise PortableFault(1, None)
                    value_35 = value_34._read(0)
                    value_36 = value_35 > 0.0
                    value_33 = value_36
                if value_33:
                    try:
                        value_37 = local_t2p_l7010_0be1c7b1fe_8.get()
                        if value_37.tag != 3:
                            raise PortableFault(1, None)
                        value_38 = value_37._read(0)
                        state.global_t2p_rt_browser_presentation_ts_width_868_463a3dd5a7.value = value_38
                    finally:
                        _roots.heap.poll()
                    try:
                        value_39 = local_t2p_l7011_d14cc40046_14.get()
                        if value_39.tag != 3:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        state.global_t2p_rt_browser_presentation_ts_height_87_b20c98cd43.value = value_40
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l7012_c2e11f42b1_20.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                value_43 = value_42 == 4
                if value_43:
                    try:
                        value_44 = local_t2p_l7012_c2e11f42b1_20.get()
                        if value_44.tag != 4:
                            raise PortableFault(1, None)
                        value_45 = value_44._read(0)
                        state.global_t2p_rt_browser_presentation_ts_title_889_8d1c54ca53.value = value_45
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_text_1371_7534acf465 = False
def fn_t2p_rt_browser_presentation_ts_text_1371_7534acf465(state, local_t2p_l7013_42177df12b_0, local_t2p_l7014_0ddd8e5a9e_1) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_text_1371_7534acf465"
    global _linked_fn_t2p_rt_browser_presentation_ts_text_1371_7534acf465, unit_0e067794d24b, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_presentation_ts_text_1371_7534acf465:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_presentation_ts_text_1371_7534acf465 = True
    with state._heap.frame(state, (local_t2p_l7013_42177df12b_0, local_t2p_l7014_0ddd8e5a9e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l7013_42177df12b_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l7014_0ddd8e5a9e_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("type")
                _roots.operands[-1].append(value_7)
                value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_4, value_6, value_7)
                local_t2p_l7015_fb205841fa_8 = value_8
            with _roots.heap.statement_context:
                value_10 = local_t2p_l7015_fb205841fa_8
                value_11 = value_10 == "Raw"
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l7015_fb205841fa_8
                    value_14 = value_13 == "Number"
                    value_12 = value_14
                if value_12:
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l7013_42177df12b_0.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l7014_0ddd8e5a9e_1.get()
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell("value")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_16, value_18, value_19)
                        return value_20
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l7015_fb205841fa_8
                value_22 = value_21 == "Identifier"
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l7013_42177df12b_0.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l7014_0ddd8e5a9e_1.get()
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell("name")
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_24, value_26, value_27)
                        return value_28
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l7015_fb205841fa_8
                value_30 = value_29 == "Dimension"
                if value_30:
                    with _roots.heap.statement_context:
                        value_31 = local_t2p_l7013_42177df12b_0.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l7014_0ddd8e5a9e_1.get()
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell("value")
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_32, value_34, value_35)
                        value_37 = local_t2p_l7013_42177df12b_0.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = local_t2p_l7014_0ddd8e5a9e_1.get()
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell("unit")
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_38, value_40, value_41)
                        value_43 = value_36 + value_42
                        return value_43
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l7015_fb205841fa_8
                value_45 = value_44 == "Percentage"
                if value_45:
                    with _roots.heap.statement_context:
                        value_46 = local_t2p_l7013_42177df12b_0.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = local_t2p_l7014_0ddd8e5a9e_1.get()
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell("value")
                        _roots.operands[-1].append(value_50)
                        value_51 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_47, value_49, value_50)
                        value_52 = value_51 + "%"
                        return value_52
                else:
                    pass
            with _roots.heap.statement_context:
                value_53 = local_t2p_l7015_fb205841fa_8
                value_54 = value_53 == "Hash"
                if value_54:
                    with _roots.heap.statement_context:
                        value_55 = local_t2p_l7013_42177df12b_0.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l7014_0ddd8e5a9e_1.get()
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell("value")
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_56, value_58, value_59)
                        value_61 = "#" + value_60
                        return value_61
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = local_t2p_l7015_fb205841fa_8
                value_63 = value_62 == "Operator"
                if value_63:
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l7013_42177df12b_0.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = local_t2p_l7014_0ddd8e5a9e_1.get()
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell("value")
                        _roots.operands[-1].append(value_68)
                        value_69 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_65, value_67, value_68)
                        return value_69
                else:
                    pass
            with _roots.heap.statement_context:
                value_70 = local_t2p_l7015_fb205841fa_8
                value_71 = value_70 == "String"
                if value_71:
                    with _roots.heap.statement_context:
                        value_72 = local_t2p_l7013_42177df12b_0.get()
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l7014_0ddd8e5a9e_1.get()
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell("value")
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_73, value_75, value_76)
                        value_78 = "\"" + value_77
                        value_79 = value_78 + "\""
                        return value_79
                else:
                    pass
            with _roots.heap.statement_context:
                value_80 = local_t2p_l7015_fb205841fa_8
                value_81 = value_80 == "Url"
                if value_81:
                    with _roots.heap.statement_context:
                        value_82 = local_t2p_l7013_42177df12b_0.get()
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = local_t2p_l7014_0ddd8e5a9e_1.get()
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell("value")
                        _roots.operands[-1].append(value_86)
                        value_87 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_83, value_85, value_86)
                        value_88 = "url(\"" + value_87
                        value_89 = value_88 + "\")"
                        return value_89
                else:
                    pass
            with _roots.heap.statement_context:
                value_90 = local_t2p_l7015_fb205841fa_8
                value_91 = value_90 == "Value"
                value_92 = value_91
                if not value_91:
                    value_93 = local_t2p_l7015_fb205841fa_8
                    value_94 = value_93 == "Function"
                    value_92 = value_94
                value_95 = value_92
                if not value_92:
                    value_96 = local_t2p_l7015_fb205841fa_8
                    value_97 = value_96 == "Parentheses"
                    value_95 = value_97
                if value_95:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_98 = local_t2p_l7013_42177df12b_0.get()
                            _roots.operands[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = local_t2p_l7013_42177df12b_0.get()
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _roots.operands[-1].append(value_101)
                            value_102 = local_t2p_l7014_0ddd8e5a9e_1.get()
                            value_103 = _Cell(value_102)
                            _roots.operands[-1].append(value_103)
                            value_104 = _Cell("children")
                            _roots.operands[-1].append(value_104)
                            value_105 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_101, value_103, value_104)
                            value_106 = _Cell(value_105)
                            _roots.operands[-1].append(value_106)
                            value_107 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_99, value_106)
                            _roots.operands[-1].append(value_107)
                            local_t2p_l7016_a0af89e712_107 = _roots.bind(_Cell(value_107))
                        try:
                            local_t2p_l7017_7b6c1bac02_108 = ""
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l7018_44291ea16a_109 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_111 = local_t2p_l7018_44291ea16a_109
                                        value_112 = local_t2p_l7016_a0af89e712_107.get()
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        value_114 = len(value_113.cells)
                                        value_115 = int(value_114) & ((1 << 64) - 1)
                                        value_116 = float(value_115)
                                        value_117 = value_111 < value_116
                                        value_118 = value_117
                                    finally:
                                        _roots.heap.poll()
                                    if not value_118:
                                        break
                                    try:
                                        def value_119():
                                            nonlocal local_t2p_l7015_fb205841fa_8, local_t2p_l7017_7b6c1bac02_108, local_t2p_l7018_44291ea16a_109
                                            with _roots.heap.statement_context:
                                                value_120 = local_t2p_l7018_44291ea16a_109
                                                value_121 = value_120 != 0.0
                                                if value_121:
                                                    try:
                                                        value_122 = local_t2p_l7017_7b6c1bac02_108
                                                        value_123 = value_122 + " "
                                                        local_t2p_l7017_7b6c1bac02_108 = value_123
                                                    finally:
                                                        _roots.heap.poll()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_124 = local_t2p_l7017_7b6c1bac02_108
                                                value_125 = local_t2p_l7013_42177df12b_0.get()
                                                _roots.operands[-1].append(value_125)
                                                value_126 = _Cell(value_125)
                                                _roots.operands[-1].append(value_126)
                                                value_127 = local_t2p_l7016_a0af89e712_107.get()
                                                _roots.operands[-1].append(value_127)
                                                if value_127 is None:
                                                    raise PortableFault(1, None)
                                                value_128 = value_127.get()
                                                _roots.operands[-1].append(value_128)
                                                value_129 = local_t2p_l7018_44291ea16a_109
                                                value_130 = _roots.keep(value_129)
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
                                                _roots.operands[-1].append(value_133)
                                                value_134 = fn_t2p_rt_browser_presentation_ts_text_1371_7534acf465(state, value_126, value_133)
                                                value_135 = value_124 + value_134
                                                local_t2p_l7017_7b6c1bac02_108 = value_135
                                        value_119()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_136():
                                            nonlocal local_t2p_l7015_fb205841fa_8, local_t2p_l7017_7b6c1bac02_108, local_t2p_l7018_44291ea16a_109
                                            try:
                                                value_137 = local_t2p_l7018_44291ea16a_109
                                                value_138 = value_137 + 1.0
                                                local_t2p_l7018_44291ea16a_109 = value_138
                                            finally:
                                                _roots.heap.poll()
                                        value_136()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_139 = local_t2p_l7015_fb205841fa_8
                            value_140 = value_139 == "Value"
                            if value_140:
                                value_142 = local_t2p_l7017_7b6c1bac02_108
                                value_141 = value_142
                            else:
                                value_143 = local_t2p_l7015_fb205841fa_8
                                value_144 = value_143 == "Function"
                                if value_144:
                                    value_146 = local_t2p_l7013_42177df12b_0.get()
                                    _roots.operands[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _roots.operands[-1].append(value_147)
                                    value_148 = local_t2p_l7014_0ddd8e5a9e_1.get()
                                    value_149 = _Cell(value_148)
                                    _roots.operands[-1].append(value_149)
                                    value_150 = _Cell("name")
                                    _roots.operands[-1].append(value_150)
                                    value_151 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_147, value_149, value_150)
                                    value_152 = value_151 + "("
                                    value_153 = local_t2p_l7017_7b6c1bac02_108
                                    value_154 = value_152 + value_153
                                    value_155 = value_154 + ")"
                                    value_145 = value_155
                                else:
                                    value_156 = local_t2p_l7017_7b6c1bac02_108
                                    value_157 = "(" + value_156
                                    value_158 = value_157 + ")"
                                    value_145 = value_158
                                value_141 = value_145
                            return value_141
                else:
                    pass
            with _roots.heap.statement_context:
                value_159 = local_t2p_l7015_fb205841fa_8
                value_160 = "t2p: presentation CSS token requires admission: " + value_159
                value_161 = _Cell(value_160)
                _roots.operands[-1].append(value_161)
                value_162 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_161)
                _roots.operands[-1].append(value_162)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, local_t2p_l7019_17b051795f_0) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16"
    with state._heap.frame(state, (local_t2p_l7019_17b051795f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l7019_17b051795f_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l7020_3180f588ba_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l7020_3180f588ba_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l7021_d45d7ccd21_8 = _roots.bind(_Cell(value_8))
            try:
                local_t2p_l7022_8c46d2a7df_9 = 0.0
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l7023_e300ee62bc_10 = "\""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7024_f6ecba527a_11 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l7024_f6ecba527a_11
                            value_14 = local_t2p_l7021_d45d7ccd21_8.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            _roots.heap.poll()
                        if not value_20:
                            break
                        try:
                            try:
                                value_21 = local_t2p_l7021_d45d7ccd21_8.get()
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                value_23 = local_t2p_l7024_f6ecba527a_11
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
                                local_t2p_l7025_1f2ca035b4_26 = value_26
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_28 = local_t2p_l7025_1f2ca035b4_26
                                value_29 = value_28 >= 32.0
                                value_30 = value_29
                                if value_29:
                                    value_31 = local_t2p_l7025_1f2ca035b4_26
                                    value_32 = value_31 != 34.0
                                    value_30 = value_32
                                value_33 = value_30
                                if value_30:
                                    value_34 = local_t2p_l7025_1f2ca035b4_26
                                    value_35 = value_34 != 92.0
                                    value_33 = value_35
                                if value_33:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_36 = local_t2p_l7023_e300ee62bc_10
                                value_37 = local_t2p_l7021_d45d7ccd21_8.get()
                                _roots.operands[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = local_t2p_l7022_8c46d2a7df_9
                                value_40 = _roots.keep(value_39)
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                value_42 = local_t2p_l7024_f6ecba527a_11
                                value_43 = _roots.keep(value_42)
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
                                    value_48 = _roots.keep(int(value_47))
                                    value_45.append(value_48 & 255)
                                    value_45.append(value_48 >> 8)
                                try:
                                    value_49 = value_45.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_50 = value_36 + value_49
                                local_t2p_l7023_e300ee62bc_10 = value_50
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l7025_1f2ca035b4_26
                                value_52 = value_51 == 34.0
                                if value_52:
                                    try:
                                        value_53 = local_t2p_l7023_e300ee62bc_10
                                        value_54 = value_53 + "\\\""
                                        local_t2p_l7023_e300ee62bc_10 = value_54
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l7025_1f2ca035b4_26
                                        value_56 = value_55 == 92.0
                                        if value_56:
                                            def value_57():
                                                nonlocal local_t2p_l7022_8c46d2a7df_9, local_t2p_l7023_e300ee62bc_10, local_t2p_l7024_f6ecba527a_11, local_t2p_l7025_1f2ca035b4_26
                                                try:
                                                    value_58 = local_t2p_l7023_e300ee62bc_10
                                                    value_59 = value_58 + "\\\\"
                                                    local_t2p_l7023_e300ee62bc_10 = value_59
                                                finally:
                                                    _roots.heap.poll()
                                            value_57()
                                        else:
                                            def value_60():
                                                nonlocal local_t2p_l7022_8c46d2a7df_9, local_t2p_l7023_e300ee62bc_10, local_t2p_l7024_f6ecba527a_11, local_t2p_l7025_1f2ca035b4_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_61 = "0123456789abcdef".encode('utf-16-le')
                                                                def value_62(raw):
                                                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                value_63 = value_62(value_61)
                                                                local_t2p_l7026_a406908421_63 = _roots.bind(_Cell(value_63))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_65 = _roots.keep(local_t2p_l7026_a406908421_63)
                                                            value_66 = _roots.keep(value_65)
                                                        local_t2p_l7027_6cb12894df_66 = _roots.bind(_Cell(value_66))
                                                    try:
                                                        value_68 = local_t2p_l7025_1f2ca035b4_26
                                                        value_69 = local_t2p_l7025_1f2ca035b4_26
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
                                                        local_t2p_l7028_9a9bf47ce7_72 = value_72
                                                    finally:
                                                        _roots.heap.poll()
                                                    try:
                                                        value_74 = local_t2p_l7025_1f2ca035b4_26
                                                        if 16.0 == 0.0:
                                                            value_75 = float('nan')
                                                        else:
                                                            try:
                                                                value_75 = math.fmod(value_74, 16.0)
                                                            except ValueError:
                                                                value_75 = float('nan')
                                                        local_t2p_l7029_35f0fbf362_75 = value_75
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_77 = local_t2p_l7023_e300ee62bc_10
                                                        value_78 = local_t2p_l7027_6cb12894df_66.get()
                                                        _roots.operands[-1].append(value_78)
                                                        if value_78 is None:
                                                            raise PortableFault(1, None)
                                                        value_79 = value_78.get()
                                                        _roots.operands[-1].append(value_79)
                                                        value_80 = local_t2p_l7028_9a9bf47ce7_72
                                                        value_81 = _roots.keep(value_80)
                                                        if math.isnan(value_81):
                                                            value_81 = 0
                                                        elif math.isinf(value_81):
                                                            value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                                        else:
                                                            value_81 = int(value_81)
                                                        value_82 = int(value_81) & ((1 << 64) - 1)
                                                        value_83 = local_t2p_l7028_9a9bf47ce7_72
                                                        value_84 = value_83 + 1.0
                                                        value_85 = _roots.keep(value_84)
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
                                                            value_90 = _roots.keep(int(value_89))
                                                            value_87.append(value_90 & 255)
                                                            value_87.append(value_90 >> 8)
                                                        try:
                                                            value_91 = value_87.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_92 = "\\u00" + value_91
                                                        value_93 = local_t2p_l7027_6cb12894df_66.get()
                                                        _roots.operands[-1].append(value_93)
                                                        if value_93 is None:
                                                            raise PortableFault(1, None)
                                                        value_94 = value_93.get()
                                                        _roots.operands[-1].append(value_94)
                                                        value_95 = local_t2p_l7029_35f0fbf362_75
                                                        value_96 = _roots.keep(value_95)
                                                        if math.isnan(value_96):
                                                            value_96 = 0
                                                        elif math.isinf(value_96):
                                                            value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                                        else:
                                                            value_96 = int(value_96)
                                                        value_97 = int(value_96) & ((1 << 64) - 1)
                                                        value_98 = local_t2p_l7029_35f0fbf362_75
                                                        value_99 = value_98 + 1.0
                                                        value_100 = _roots.keep(value_99)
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
                                                            value_105 = _roots.keep(int(value_104))
                                                            value_102.append(value_105 & 255)
                                                            value_102.append(value_105 >> 8)
                                                        try:
                                                            value_106 = value_102.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_107 = value_92 + value_106
                                                        value_108 = value_77 + value_107
                                                        local_t2p_l7023_e300ee62bc_10 = value_108
                                            value_60()
                            try:
                                value_109 = local_t2p_l7024_f6ecba527a_11
                                value_110 = value_109 + 1.0
                                local_t2p_l7022_8c46d2a7df_9 = value_110
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_111 = local_t2p_l7024_f6ecba527a_11
                                value_112 = value_111 + 1.0
                                local_t2p_l7024_f6ecba527a_11 = value_112
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_113 = local_t2p_l7022_8c46d2a7df_9
                value_114 = value_113 == 0.0
                if value_114:
                    try:
                        value_115 = local_t2p_l7019_17b051795f_0.get()
                        value_116 = "\"" + value_115
                        value_117 = value_116 + "\""
                        return value_117
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_118 = local_t2p_l7023_e300ee62bc_10
                value_119 = local_t2p_l7021_d45d7ccd21_8.get()
                _roots.operands[-1].append(value_119)
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _roots.operands[-1].append(value_120)
                value_121 = local_t2p_l7022_8c46d2a7df_9
                value_122 = _roots.keep(value_121)
                if math.isnan(value_122):
                    value_122 = 0
                elif math.isinf(value_122):
                    value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                else:
                    value_122 = int(value_122)
                value_123 = int(value_122) & ((1 << 64) - 1)
                value_124 = local_t2p_l7021_d45d7ccd21_8.get()
                _roots.operands[-1].append(value_124)
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124.get()
                _roots.operands[-1].append(value_125)
                value_126 = _roots.keep(len(value_125.cells))
                value_127 = int(value_126) & ((1 << 64) - 1)
                value_128 = float(value_127)
                value_129 = _roots.keep(value_128)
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
                    value_134 = _roots.keep(int(value_133))
                    value_131.append(value_134 & 255)
                    value_131.append(value_134 >> 8)
                try:
                    value_135 = value_131.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_136 = value_118 + value_135
                value_137 = value_136 + "\""
                return value_137
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_imageRefe_b74f8bbe50 = False
def fn_t2p_rt_browser_presentation_ts_imageRefe_b74f8bbe50(state, local_t2p_l7030_e1fce23696_0) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_imageRefe_b74f8bbe50"
    global _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_b74f8bbe50, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_b74f8bbe50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_b74f8bbe50 = True
    with state._heap.frame(state, (local_t2p_l7030_e1fce23696_0,)) as _roots:
        try:
            try:
                local_t2p_l7031_1480188109_1 = "["
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7032_85101f8b8a_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        with _roots.heap.statement_context:
                            value_4 = local_t2p_l7032_85101f8b8a_2
                            value_5 = local_t2p_l7030_e1fce23696_0.get()
                            _roots.operands[-1].append(value_5)
                            value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                            _roots.operands[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_7)
                            value_9 = value_4 < value_8
                            value_10 = value_9
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_11 = local_t2p_l7030_e1fce23696_0.get()
                                    _roots.operands[-1].append(value_11)
                                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                                    _roots.operands[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _roots.operands[-1].append(value_13)
                                    value_14 = local_t2p_l7032_85101f8b8a_2
                                    value_15 = _Cell(value_14)
                                    _roots.operands[-1].append(value_15)
                                    value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_13, value_15)
                                    _roots.operands[-1].append(value_16)
                                    local_t2p_l7033_14fa6fe9fb_16 = _roots.bind(_Cell(value_16))
                                with _roots.heap.statement_context:
                                    value_18 = local_t2p_l7033_14fa6fe9fb_16.get()
                                    _roots.operands[-1].append(value_18)
                                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                    _roots.operands[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _roots.operands[-1].append(value_20)
                                    value_21 = _Cell("sha256")
                                    _roots.operands[-1].append(value_21)
                                    value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                                    _roots.operands[-1].append(value_22)
                                    local_t2p_l7034_4f7d2418db_22 = _roots.bind(_Cell(value_22))
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l7033_14fa6fe9fb_16.get()
                                    _roots.operands[-1].append(value_24)
                                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _roots.operands[-1].append(value_26)
                                    value_27 = _Cell("pixels_sha256")
                                    _roots.operands[-1].append(value_27)
                                    value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_26, value_27)
                                    _roots.operands[-1].append(value_28)
                                    local_t2p_l7035_783021d3e4_28 = _roots.bind(_Cell(value_28))
                                with _roots.heap.statement_context:
                                    value_30 = local_t2p_l7034_4f7d2418db_22.get()
                                    _roots.operands[-1].append(value_30)
                                    value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                                    value_32 = value_31 != 4
                                    value_33 = value_32
                                    if not value_32:
                                        value_34 = local_t2p_l7035_783021d3e4_28.get()
                                        _roots.operands[-1].append(value_34)
                                        value_35 = _storage._read_tag_37f69ecb266d05(value_34, _roots.operands[-1])
                                        value_36 = value_35 != 4
                                        value_33 = value_36
                                    if value_33:
                                        def value_37():
                                            nonlocal local_t2p_l7031_1480188109_1, local_t2p_l7032_85101f8b8a_2
                                            with _roots.heap.statement_context:
                                                value_38 = _Cell("t2p: native image catalog requires verified image digests")
                                                _roots.operands[-1].append(value_38)
                                                value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
                                                _roots.operands[-1].append(value_39)
                                            with _roots.heap.statement_context:
                                                raise _Return("")
                                        value_37()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_40 = local_t2p_l7032_85101f8b8a_2
                                    value_41 = value_40 != 0.0
                                    if value_41:
                                        def value_42():
                                            nonlocal local_t2p_l7031_1480188109_1, local_t2p_l7032_85101f8b8a_2
                                            try:
                                                value_43 = local_t2p_l7031_1480188109_1
                                                value_44 = value_43 + ","
                                                local_t2p_l7031_1480188109_1 = value_44
                                            finally:
                                                _roots.heap.poll()
                                        value_42()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_45 = local_t2p_l7031_1480188109_1
                                    value_46 = local_t2p_l7034_4f7d2418db_22.get()
                                    _roots.operands[-1].append(value_46)
                                    if value_46.tag != 4:
                                        raise PortableFault(1, None)
                                    value_47 = value_46._read(0)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_48)
                                    value_50 = "[" + value_49
                                    value_51 = value_50 + ","
                                    value_52 = local_t2p_l7035_783021d3e4_28.get()
                                    _roots.operands[-1].append(value_52)
                                    if value_52.tag != 4:
                                        raise PortableFault(1, None)
                                    value_53 = value_52._read(0)
                                    value_54 = _Cell(value_53)
                                    _roots.operands[-1].append(value_54)
                                    value_55 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_54)
                                    value_56 = value_51 + value_55
                                    value_57 = value_56 + "]"
                                    value_58 = value_45 + value_57
                                    local_t2p_l7031_1480188109_1 = value_58
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_59 = local_t2p_l7032_85101f8b8a_2
                                value_60 = value_59 + 1.0
                                local_t2p_l7032_85101f8b8a_2 = value_60
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_61 = local_t2p_l7031_1480188109_1
                value_62 = value_61 + "]"
                return value_62
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_renderNod_00de732003 = False
def fn_t2p_rt_browser_presentation_ts_renderNod_00de732003(state, local_t2p_l7036_f7d5d4f63b_0, local_t2p_l7037_2aaee52e1c_1, local_t2p_l7038_8faf7e179e_2, local_t2p_l7039_1e2598332d_3) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_renderNod_00de732003"
    global _linked_fn_t2p_rt_browser_presentation_ts_renderNod_00de732003, unit_0e067794d24b, unit_3aedb8bf3be5, unit_79b938eedb28
    if not _linked_fn_t2p_rt_browser_presentation_ts_renderNod_00de732003:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        _linked_fn_t2p_rt_browser_presentation_ts_renderNod_00de732003 = True
    with state._heap.frame(state, (local_t2p_l7036_f7d5d4f63b_0, local_t2p_l7037_2aaee52e1c_1, local_t2p_l7038_8faf7e179e_2, local_t2p_l7039_1e2598332d_3,)) as _roots:
        try:
            try:
                value_5 = local_t2p_l7036_f7d5d4f63b_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l7040_2a06050d6a_9 = _roots.bind(_Cell(value_9))
            finally:
                _roots.heap.poll()
            try:
                value_11 = local_t2p_l7040_2a06050d6a_9.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = local_t2p_l7037_2aaee52e1c_1.get()
                value_16 = value_15
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_17 < 0 or value_17 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_18 = value_14.cells[value_17].get()
                local_t2p_l7041_5392dbb209_18 = _roots.bind(_Cell(value_18))
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l7042_2ea273042c_19 = ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_21 = local_t2p_l7042_2ea273042c_19
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l7037_2aaee52e1c_1.get()
                        local_t2p_l7043_cacfdb2bf4_22 = value_22
                    finally:
                        _roots.heap.poll()
                    value_24 = local_t2p_l7043_cacfdb2bf4_22
                    value_25 = value_24 == 0.0
                    if value_25:
                        value_26 = "0"
                    else:
                        value_27 = local_t2p_l7043_cacfdb2bf4_22
                        value_28 = _roots.keep(_t2p_float_text(value_27, 64, "Decimal"))
                        value_26 = value_28
                    value_29 = _roots.keep(value_26)
                value_30 = "{\"index\":" + value_29
                value_31 = value_30 + ",\"parent\":"
                with _roots.heap.scope_context:
                    try:
                        value_32 = local_t2p_l7041_5392dbb209_18.get()
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                        local_t2p_l7044_e791bc36b0_34 = value_34
                    finally:
                        _roots.heap.poll()
                    value_36 = local_t2p_l7044_e791bc36b0_34
                    value_37 = value_36 == 0.0
                    if value_37:
                        value_38 = "0"
                    else:
                        value_39 = local_t2p_l7044_e791bc36b0_34
                        value_40 = _roots.keep(_t2p_float_text(value_39, 64, "Decimal"))
                        value_38 = value_40
                    value_41 = _roots.keep(value_38)
                value_42 = value_31 + value_41
                value_43 = value_42 + ",\"tag\":"
                value_44 = local_t2p_l7041_5392dbb209_18.get()
                _roots.operands[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _roots.operands[-1].append(value_45)
                value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_47)
                value_49 = value_43 + value_48
                value_50 = value_49 + ",\"name\":"
                value_51 = local_t2p_l7041_5392dbb209_18.get()
                _roots.operands[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _roots.operands[-1].append(value_52)
                value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_54)
                value_56 = value_50 + value_55
                value_57 = value_56 + ",\"text\":"
                value_58 = local_t2p_l7041_5392dbb209_18.get()
                _roots.operands[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _roots.operands[-1].append(value_59)
                value_60 = (value_59._fields[4].get() if value_59._addressed & (1 << 4) else value_59._fields[4])
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_61)
                value_63 = value_57 + value_62
                value_64 = value_63 + ",\"attributes\":{"
                value_65 = value_21 + value_64
                local_t2p_l7042_2ea273042c_19 = value_65
            try:
                local_t2p_l7045_a9f98369d0_65 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7046_4b139a2684_66 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_68 = local_t2p_l7046_4b139a2684_66
                            value_69 = local_t2p_l7041_5392dbb209_18.get()
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            value_71 = (value_70._fields[8].get() if value_70._addressed & (1 << 8) else value_70._fields[8])
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_73 = len(value_72.cells)
                            value_74 = int(value_73) & ((1 << 64) - 1)
                            value_75 = float(value_74)
                            value_76 = value_68 < value_75
                            value_77 = value_76
                        finally:
                            _roots.heap.poll()
                        if not value_77:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_78 = local_t2p_l7041_5392dbb209_18.get()
                                _roots.operands[-1].append(value_78)
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                _roots.operands[-1].append(value_79)
                                value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                                value_81 = value_80 == "input"
                                value_82 = value_81
                                if value_81:
                                    value_83 = local_t2p_l7041_5392dbb209_18.get()
                                    _roots.operands[-1].append(value_83)
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_83.get()
                                    _roots.operands[-1].append(value_84)
                                    value_85 = (value_84._fields[8].get() if value_84._addressed & (1 << 8) else value_84._fields[8])
                                    _roots.operands[-1].append(value_85)
                                    if value_85 is None:
                                        raise PortableFault(1, None)
                                    value_86 = value_85.get()
                                    _roots.operands[-1].append(value_86)
                                    value_87 = local_t2p_l7046_4b139a2684_66
                                    value_88 = _roots.keep(value_87)
                                    if math.isnan(value_88):
                                        value_88 = 0
                                    elif math.isinf(value_88):
                                        value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                    else:
                                        value_88 = int(value_88)
                                    value_89 = int(value_88) & ((1 << 64) - 1)
                                    if value_89 < 0 or value_89 >= len(value_86.cells):
                                        raise PortableFault(1, None)
                                    value_90 = value_86.cells[value_89].get()
                                    _roots.operands[-1].append(value_90)
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    _roots.operands[-1].append(value_91)
                                    value_92 = (value_91._fields[0].get() if value_91._addressed & (1 << 0) else value_91._fields[0])
                                    value_93 = value_92 == "type"
                                    value_82 = value_93
                                value_94 = value_82
                                if value_82:
                                    value_95 = local_t2p_l7041_5392dbb209_18.get()
                                    _roots.operands[-1].append(value_95)
                                    if value_95 is None:
                                        raise PortableFault(1, None)
                                    value_96 = value_95.get()
                                    _roots.operands[-1].append(value_96)
                                    value_97 = (value_96._fields[8].get() if value_96._addressed & (1 << 8) else value_96._fields[8])
                                    _roots.operands[-1].append(value_97)
                                    if value_97 is None:
                                        raise PortableFault(1, None)
                                    value_98 = value_97.get()
                                    _roots.operands[-1].append(value_98)
                                    value_99 = local_t2p_l7046_4b139a2684_66
                                    value_100 = _roots.keep(value_99)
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
                                    _roots.operands[-1].append(value_102)
                                    if value_102 is None:
                                        raise PortableFault(1, None)
                                    value_103 = value_102.get()
                                    _roots.operands[-1].append(value_103)
                                    value_104 = (value_103._fields[1].get() if value_103._addressed & (1 << 1) else value_103._fields[1])
                                    value_105 = value_104 == "password"
                                    value_94 = value_105
                                if value_94:
                                    try:
                                        local_t2p_l7045_a9f98369d0_65 = True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_106 = local_t2p_l7046_4b139a2684_66
                                value_107 = value_106 + 1.0
                                local_t2p_l7046_4b139a2684_66 = value_107
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7047_8ba71cdec0_107 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_109 = local_t2p_l7047_8ba71cdec0_107
                            value_110 = local_t2p_l7041_5392dbb209_18.get()
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110.get()
                            value_112 = (value_111._fields[8].get() if value_111._addressed & (1 << 8) else value_111._fields[8])
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            value_114 = len(value_113.cells)
                            value_115 = int(value_114) & ((1 << 64) - 1)
                            value_116 = float(value_115)
                            value_117 = value_109 < value_116
                            value_118 = value_117
                        finally:
                            _roots.heap.poll()
                        if not value_118:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_119 = local_t2p_l7041_5392dbb209_18.get()
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    value_121 = (value_120._fields[8].get() if value_120._addressed & (1 << 8) else value_120._fields[8])
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    value_123 = local_t2p_l7047_8ba71cdec0_107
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
                                    local_t2p_l7048_9bab9c9c06_126 = _roots.bind(_Cell(value_126))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_128 = local_t2p_l7047_8ba71cdec0_107
                                    value_129 = value_128 != 0.0
                                    if value_129:
                                        def value_130():
                                            nonlocal local_t2p_l7042_2ea273042c_19, local_t2p_l7045_a9f98369d0_65, local_t2p_l7047_8ba71cdec0_107
                                            try:
                                                value_131 = local_t2p_l7042_2ea273042c_19
                                                value_132 = value_131 + ","
                                                local_t2p_l7042_2ea273042c_19 = value_132
                                            finally:
                                                _roots.heap.poll()
                                        value_130()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_133 = local_t2p_l7042_2ea273042c_19
                                    value_134 = local_t2p_l7048_9bab9c9c06_126.get()
                                    _roots.operands[-1].append(value_134)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    _roots.operands[-1].append(value_135)
                                    value_136 = (value_135._fields[0].get() if value_135._addressed & (1 << 0) else value_135._fields[0])
                                    value_137 = _Cell(value_136)
                                    _roots.operands[-1].append(value_137)
                                    value_138 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_137)
                                    value_139 = value_138 + ":"
                                    value_140 = local_t2p_l7045_a9f98369d0_65
                                    value_141 = value_140
                                    if value_140:
                                        value_142 = local_t2p_l7048_9bab9c9c06_126.get()
                                        _roots.operands[-1].append(value_142)
                                        if value_142 is None:
                                            raise PortableFault(1, None)
                                        value_143 = value_142.get()
                                        _roots.operands[-1].append(value_143)
                                        value_144 = (value_143._fields[0].get() if value_143._addressed & (1 << 0) else value_143._fields[0])
                                        value_145 = value_144 == "value"
                                        value_141 = value_145
                                    if value_141:
                                        value_146 = ""
                                    else:
                                        value_147 = local_t2p_l7048_9bab9c9c06_126.get()
                                        _roots.operands[-1].append(value_147)
                                        if value_147 is None:
                                            raise PortableFault(1, None)
                                        value_148 = value_147.get()
                                        _roots.operands[-1].append(value_148)
                                        value_149 = (value_148._fields[1].get() if value_148._addressed & (1 << 1) else value_148._fields[1])
                                        value_146 = value_149
                                    value_150 = _Cell(value_146)
                                    _roots.operands[-1].append(value_150)
                                    value_151 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_150)
                                    value_152 = value_139 + value_151
                                    value_153 = value_133 + value_152
                                    local_t2p_l7042_2ea273042c_19 = value_153
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_154 = local_t2p_l7047_8ba71cdec0_107
                                value_155 = value_154 + 1.0
                                local_t2p_l7047_8ba71cdec0_107 = value_155
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_156 = local_t2p_l7042_2ea273042c_19
                value_157 = value_156 + "},\"children\":["
                local_t2p_l7042_2ea273042c_19 = value_157
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7049_bff6c5006b_157 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_159 = local_t2p_l7049_bff6c5006b_157
                            value_160 = local_t2p_l7041_5392dbb209_18.get()
                            if value_160 is None:
                                raise PortableFault(1, None)
                            value_161 = value_160.get()
                            value_162 = (value_161._fields[6].get() if value_161._addressed & (1 << 6) else value_161._fields[6])
                            if value_162 is None:
                                raise PortableFault(1, None)
                            value_163 = value_162.get()
                            value_164 = len(value_163.cells)
                            value_165 = int(value_164) & ((1 << 64) - 1)
                            value_166 = float(value_165)
                            value_167 = value_159 < value_166
                            value_168 = value_167
                        finally:
                            _roots.heap.poll()
                        if not value_168:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_169 = local_t2p_l7049_bff6c5006b_157
                                value_170 = value_169 != 0.0
                                if value_170:
                                    try:
                                        value_171 = local_t2p_l7042_2ea273042c_19
                                        value_172 = value_171 + ","
                                        local_t2p_l7042_2ea273042c_19 = value_172
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_173 = local_t2p_l7042_2ea273042c_19
                                with _roots.heap.scope_context:
                                    try:
                                        value_174 = local_t2p_l7041_5392dbb209_18.get()
                                        if value_174 is None:
                                            raise PortableFault(1, None)
                                        value_175 = value_174.get()
                                        value_176 = (value_175._fields[6].get() if value_175._addressed & (1 << 6) else value_175._fields[6])
                                        if value_176 is None:
                                            raise PortableFault(1, None)
                                        value_177 = value_176.get()
                                        value_178 = local_t2p_l7049_bff6c5006b_157
                                        value_179 = value_178
                                        if math.isnan(value_179):
                                            value_179 = 0
                                        elif math.isinf(value_179):
                                            value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                        else:
                                            value_179 = int(value_179)
                                        value_180 = int(value_179) & ((1 << 64) - 1)
                                        if value_180 < 0 or value_180 >= len(value_177.cells):
                                            raise PortableFault(1, None)
                                        value_181 = value_177.cells[value_180].get()
                                        local_t2p_l7050_79eac2393e_181 = value_181
                                    finally:
                                        _roots.heap.poll()
                                    value_183 = local_t2p_l7050_79eac2393e_181
                                    value_184 = value_183 == 0.0
                                    if value_184:
                                        value_185 = "0"
                                    else:
                                        value_186 = local_t2p_l7050_79eac2393e_181
                                        value_187 = _roots.keep(_t2p_float_text(value_186, 64, "Decimal"))
                                        value_185 = value_187
                                    value_188 = _roots.keep(value_185)
                                value_189 = value_173 + value_188
                                local_t2p_l7042_2ea273042c_19 = value_189
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_190 = local_t2p_l7049_bff6c5006b_157
                                value_191 = value_190 + 1.0
                                local_t2p_l7049_bff6c5006b_157 = value_191
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_192 = local_t2p_l7042_2ea273042c_19
                value_193 = value_192 + "],\"styles\":["
                local_t2p_l7042_2ea273042c_19 = value_193
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l7051_ac913e4996_193 = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_195 = local_t2p_l7041_5392dbb209_18.get()
                _roots.operands[-1].append(value_195)
                if value_195 is None:
                    raise PortableFault(1, None)
                value_196 = value_195.get()
                _roots.operands[-1].append(value_196)
                value_197 = (value_196._fields[2].get() if value_196._addressed & (1 << 2) else value_196._fields[2])
                value_198 = value_197 != ""
                if value_198:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l7052_1e66c7969d_198 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_200 = local_t2p_l7052_1e66c7969d_198
                                    value_201 = local_t2p_l7036_f7d5d4f63b_0.get()
                                    if value_201 is None:
                                        raise PortableFault(1, None)
                                    value_202 = value_201.get()
                                    value_203 = (value_202._fields[12].get() if value_202._addressed & (1 << 12) else value_202._fields[12])
                                    if value_203 is None:
                                        raise PortableFault(1, None)
                                    value_204 = value_203.get()
                                    value_205 = len(value_204.cells)
                                    value_206 = int(value_205) & ((1 << 64) - 1)
                                    value_207 = float(value_206)
                                    value_208 = value_200 < value_207
                                    value_209 = value_208
                                finally:
                                    _roots.heap.poll()
                                if not value_209:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_210 = local_t2p_l7036_f7d5d4f63b_0.get()
                                            if value_210 is None:
                                                raise PortableFault(1, None)
                                            value_211 = value_210.get()
                                            value_212 = (value_211._fields[12].get() if value_211._addressed & (1 << 12) else value_211._fields[12])
                                            if value_212 is None:
                                                raise PortableFault(1, None)
                                            value_213 = value_212.get()
                                            value_214 = local_t2p_l7052_1e66c7969d_198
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
                                            local_t2p_l7053_a817eb1f71_217 = _roots.bind(_Cell(value_217))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            def value_219():
                                                nonlocal local_t2p_l7042_2ea273042c_19, local_t2p_l7045_a9f98369d0_65, local_t2p_l7051_ac913e4996_193, local_t2p_l7052_1e66c7969d_198
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_220 = local_t2p_l7053_a817eb1f71_217.get()
                                                        if value_220 is None:
                                                            raise PortableFault(1, None)
                                                        value_221 = value_220.get()
                                                        value_222 = (value_221._fields[2].get() if value_221._addressed & (1 << 2) else value_221._fields[2])
                                                        if value_222 is None:
                                                            raise PortableFault(1, None)
                                                        value_223 = value_222.get()
                                                        value_224 = (value_223._fields[0].get() if value_223._addressed & (1 << 0) else value_223._fields[0])
                                                        value_225 = local_t2p_l7053_a817eb1f71_217.get()
                                                        if value_225 is None:
                                                            raise PortableFault(1, None)
                                                        value_226 = value_225.get()
                                                        value_227 = (value_226._fields[2].get() if value_226._addressed & (1 << 2) else value_226._fields[2])
                                                        if value_227 is None:
                                                            raise PortableFault(1, None)
                                                        value_228 = value_227.get()
                                                        value_229 = (value_228._fields[1].get() if value_228._addressed & (1 << 1) else value_228._fields[1])
                                                        value_230 = state.global_t2p_rt_browser_presentation_ts_width_868_463a3dd5a7.get()
                                                        value_231 = state.global_t2p_rt_browser_presentation_ts_height_87_b20c98cd43.get()
                                                        value_232 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(value_224, value_229, value_230, value_231)
                                                        local_t2p_l7054_3cbc23e2ff_232 = _roots.bind(_Cell(value_232))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_234 = _roots.keep(local_t2p_l7054_3cbc23e2ff_232)
                                                    value_235 = _roots.keep(value_234)
                                                return value_235
                                            value_236 = _roots.keep(value_219())
                                            local_t2p_l7055_ce7645f2fb_236 = _roots.bind(_Cell(value_236))
                                        with _roots.heap.statement_context:
                                            def value_238():
                                                nonlocal local_t2p_l7042_2ea273042c_19, local_t2p_l7045_a9f98369d0_65, local_t2p_l7051_ac913e4996_193, local_t2p_l7052_1e66c7969d_198
                                                try:
                                                    local_t2p_l7056_378321b0b5_238 = 0.0
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_240 = local_t2p_l7056_378321b0b5_238
                                                            value_241 = local_t2p_l7053_a817eb1f71_217.get()
                                                            if value_241 is None:
                                                                raise PortableFault(1, None)
                                                            value_242 = value_241.get()
                                                            value_243 = (value_242._fields[1].get() if value_242._addressed & (1 << 1) else value_242._fields[1])
                                                            if value_243 is None:
                                                                raise PortableFault(1, None)
                                                            value_244 = value_243.get()
                                                            value_245 = (value_244._fields[1].get() if value_244._addressed & (1 << 1) else value_244._fields[1])
                                                            if value_245 is None:
                                                                raise PortableFault(1, None)
                                                            value_246 = value_245.get()
                                                            value_247 = len(value_246.cells)
                                                            value_248 = int(value_247) & ((1 << 64) - 1)
                                                            value_249 = float(value_248)
                                                            value_250 = value_240 < value_249
                                                            value_251 = value_250
                                                        finally:
                                                            _roots.heap.poll()
                                                        if not value_251:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_252 = local_t2p_l7053_a817eb1f71_217.get()
                                                                    if value_252 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_253 = value_252.get()
                                                                    value_254 = (value_253._fields[1].get() if value_253._addressed & (1 << 1) else value_253._fields[1])
                                                                    if value_254 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_255 = value_254.get()
                                                                    value_256 = (value_255._fields[1].get() if value_255._addressed & (1 << 1) else value_255._fields[1])
                                                                    if value_256 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_257 = value_256.get()
                                                                    value_258 = local_t2p_l7056_378321b0b5_238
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
                                                                    local_t2p_l7057_52460ac236_261 = _roots.bind(_Cell(value_261))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                try:
                                                                    value_263 = local_t2p_l7039_1e2598332d_3.get()
                                                                    if value_263 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_264 = value_263.get()
                                                                    value_265 = local_t2p_l7052_1e66c7969d_198
                                                                    value_266 = value_265
                                                                    if math.isnan(value_266):
                                                                        value_266 = 0
                                                                    elif math.isinf(value_266):
                                                                        value_266 = ((1 << 64) - 1) if value_266 > 0 else 0
                                                                    else:
                                                                        value_266 = int(value_266)
                                                                    value_267 = int(value_266) & ((1 << 64) - 1)
                                                                    if value_267 < 0 or value_267 >= len(value_264.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_268 = value_264.cells[value_267].get()
                                                                    if value_268 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_269 = value_268.get()
                                                                    value_270 = (value_269._fields[3].get() if value_269._addressed & (1 << 3) else value_269._fields[3])
                                                                    if value_270 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_271 = value_270.get()
                                                                    value_272 = local_t2p_l7056_378321b0b5_238
                                                                    value_273 = value_272
                                                                    if math.isnan(value_273):
                                                                        value_273 = 0
                                                                    elif math.isinf(value_273):
                                                                        value_273 = ((1 << 64) - 1) if value_273 > 0 else 0
                                                                    else:
                                                                        value_273 = int(value_273)
                                                                    value_274 = int(value_273) & ((1 << 64) - 1)
                                                                    if value_274 < 0 or value_274 >= len(value_271.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_275 = value_271.cells[value_274].get()
                                                                    local_t2p_l7058_084a31372a_275 = _roots.bind(_Cell(value_275))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    value_277 = local_t2p_l7058_084a31372a_275.get()
                                                                    _roots.operands[-1].append(value_277)
                                                                    if value_277 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_278 = value_277.get()
                                                                    _roots.operands[-1].append(value_278)
                                                                    value_279 = (value_278._fields[3].get() if value_278._addressed & (1 << 3) else value_278._fields[3])
                                                                    value_280 = _roots.keep(not (value_279))
                                                                    if value_280:
                                                                        with _roots.heap.statement_context:
                                                                            value_281 = _roots.keep(None)
                                                                            try:
                                                                                value_283 = local_t2p_l7058_084a31372a_275.get()
                                                                                _roots.operands[-1].append(value_283)
                                                                                if value_283 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_284 = value_283.get()
                                                                                _roots.operands[-1].append(value_284)
                                                                                value_282 = value_284
                                                                            except PortableFault as value_285:
                                                                                value_281 = value_285
                                                                                value_282 = None
                                                                            value_286 = local_t2p_l7057_52460ac236_261.get()
                                                                            _roots.operands[-1].append(value_286)
                                                                            if value_286 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_287 = value_286.get()
                                                                            _roots.operands[-1].append(value_287)
                                                                            value_288 = (value_287._fields[3].get() if value_287._addressed & (1 << 3) else value_287._fields[3])
                                                                            _roots.operands[-1].append(value_288)
                                                                            value_289 = _Cell(value_288)
                                                                            _roots.operands[-1].append(value_289)
                                                                            value_290 = local_t2p_l7055_ce7645f2fb_236.get()
                                                                            _roots.operands[-1].append(value_290)
                                                                            value_291 = _Cell(value_290)
                                                                            _roots.operands[-1].append(value_291)
                                                                            value_292 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssConditions_4180_f1305076e7(state, value_289, value_291)
                                                                            if value_281 is not None:
                                                                                raise value_281
                                                                            value_282._cell(4).value = value_292
                                                                        try:
                                                                            value_293 = None
                                                                            try:
                                                                                value_295 = local_t2p_l7058_084a31372a_275.get()
                                                                                if value_295 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_296 = value_295.get()
                                                                                value_294 = value_296
                                                                            except PortableFault as value_297:
                                                                                value_293 = value_297
                                                                                value_294 = None
                                                                            if value_293 is not None:
                                                                                raise value_293
                                                                            value_294._cell(3).value = True
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_298 = local_t2p_l7058_084a31372a_275.get()
                                                                    _roots.operands[-1].append(value_298)
                                                                    if value_298 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_299 = value_298.get()
                                                                    _roots.operands[-1].append(value_299)
                                                                    value_300 = (value_299._fields[4].get() if value_299._addressed & (1 << 4) else value_299._fields[4])
                                                                    value_301 = _roots.keep(not (value_300))
                                                                    if value_301:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                try:
                                                                    local_t2p_l7059_9bfca27e89_301 = False
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_303 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(0.0, 0.0, 0.0)
                                                                            local_t2p_l7060_058051c4f6_303 = _roots.bind(_Cell(value_303))
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        value_305 = _roots.keep(local_t2p_l7060_058051c4f6_303)
                                                                        value_306 = _roots.keep(value_305)
                                                                    local_t2p_l7061_f5adcade20_306 = _roots.bind(_Cell(value_306))
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        local_t2p_l7062_ccc372905c_307 = 0.0
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_309 = local_t2p_l7062_ccc372905c_307
                                                                                value_310 = local_t2p_l7057_52460ac236_261.get()
                                                                                if value_310 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_311 = value_310.get()
                                                                                value_312 = (value_311._fields[1].get() if value_311._addressed & (1 << 1) else value_311._fields[1])
                                                                                if value_312 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_313 = value_312.get()
                                                                                value_314 = len(value_313.cells)
                                                                                value_315 = int(value_314) & ((1 << 64) - 1)
                                                                                value_316 = float(value_315)
                                                                                value_317 = value_309 < value_316
                                                                                value_318 = value_317
                                                                            finally:
                                                                                _roots.heap.poll()
                                                                            if not value_318:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_319 = local_t2p_l7057_52460ac236_261.get()
                                                                                    _roots.operands[-1].append(value_319)
                                                                                    if value_319 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_320 = value_319.get()
                                                                                    _roots.operands[-1].append(value_320)
                                                                                    value_321 = (value_320._fields[0].get() if value_320._addressed & (1 << 0) else value_320._fields[0])
                                                                                    _roots.operands[-1].append(value_321)
                                                                                    value_322 = _Cell(value_321)
                                                                                    _roots.operands[-1].append(value_322)
                                                                                    value_323 = local_t2p_l7057_52460ac236_261.get()
                                                                                    _roots.operands[-1].append(value_323)
                                                                                    if value_323 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_324 = value_323.get()
                                                                                    _roots.operands[-1].append(value_324)
                                                                                    value_325 = (value_324._fields[1].get() if value_324._addressed & (1 << 1) else value_324._fields[1])
                                                                                    _roots.operands[-1].append(value_325)
                                                                                    if value_325 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_326 = value_325.get()
                                                                                    _roots.operands[-1].append(value_326)
                                                                                    value_327 = local_t2p_l7062_ccc372905c_307
                                                                                    value_328 = _roots.keep(value_327)
                                                                                    if math.isnan(value_328):
                                                                                        value_328 = 0
                                                                                    elif math.isinf(value_328):
                                                                                        value_328 = ((1 << 64) - 1) if value_328 > 0 else 0
                                                                                    else:
                                                                                        value_328 = int(value_328)
                                                                                    value_329 = int(value_328) & ((1 << 64) - 1)
                                                                                    if value_329 < 0 or value_329 >= len(value_326.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_330 = value_326.cells[value_329].get()
                                                                                    value_331 = _Cell(value_330)
                                                                                    _roots.operands[-1].append(value_331)
                                                                                    value_332 = local_t2p_l7040_2a06050d6a_9.get()
                                                                                    _roots.operands[-1].append(value_332)
                                                                                    value_333 = _Cell(value_332)
                                                                                    _roots.operands[-1].append(value_333)
                                                                                    value_334 = local_t2p_l7037_2aaee52e1c_1.get()
                                                                                    value_335 = _Cell(value_334)
                                                                                    _roots.operands[-1].append(value_335)
                                                                                    value_336 = local_t2p_l7038_8faf7e179e_2.get()
                                                                                    _roots.operands[-1].append(value_336)
                                                                                    value_337 = _Cell(value_336)
                                                                                    _roots.operands[-1].append(value_337)
                                                                                    value_338 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssMatchesObserv_1032a649bf(state, value_322, value_331, value_333, value_335, value_337)
                                                                                    if value_338:
                                                                                        def value_339():
                                                                                            nonlocal local_t2p_l7042_2ea273042c_19, local_t2p_l7045_a9f98369d0_65, local_t2p_l7051_ac913e4996_193, local_t2p_l7052_1e66c7969d_198, local_t2p_l7056_378321b0b5_238, local_t2p_l7059_9bfca27e89_301, local_t2p_l7062_ccc372905c_307
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    while True:
                                                                                                        try:
                                                                                                            value_340 = local_t2p_l7058_084a31372a_275.get()
                                                                                                            if value_340 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_341 = value_340.get()
                                                                                                            value_342 = (value_341._fields[5].get() if value_341._addressed & (1 << 5) else value_341._fields[5])
                                                                                                            if value_342 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_343 = value_342.get()
                                                                                                            value_344 = len(value_343.cells)
                                                                                                            value_345 = int(value_344) & ((1 << 64) - 1)
                                                                                                            value_346 = float(value_345)
                                                                                                            value_347 = local_t2p_l7062_ccc372905c_307
                                                                                                            value_348 = value_346 <= value_347
                                                                                                            value_349 = value_348
                                                                                                        finally:
                                                                                                            _roots.heap.poll()
                                                                                                        if not value_349:
                                                                                                            break
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_350 = local_t2p_l7058_084a31372a_275.get()
                                                                                                                _roots.operands[-1].append(value_350)
                                                                                                                if value_350 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_351 = value_350.get()
                                                                                                                _roots.operands[-1].append(value_351)
                                                                                                                value_352 = (value_351._fields[5].get() if value_351._addressed & (1 << 5) else value_351._fields[5])
                                                                                                                _roots.operands[-1].append(value_352)
                                                                                                                if value_352 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_353 = value_352.get()
                                                                                                                _roots.operands[-1].append(value_353)
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    try:
                                                                                                                        value_354 = -(1.0)
                                                                                                                        value_355 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(value_354, 0.0, 0.0)
                                                                                                                        local_t2p_l7063_dae55d0cef_355 = _roots.bind(_Cell(value_355))
                                                                                                                    finally:
                                                                                                                        _roots.heap.poll()
                                                                                                                    value_357 = _roots.keep(local_t2p_l7063_dae55d0cef_355)
                                                                                                                    value_358 = _roots.keep(value_357)
                                                                                                                value_359 = _roots.keep(value_353.capacity)
                                                                                                                try:
                                                                                                                    value_353.cells.append(_Cell(value_358))
                                                                                                                    value_360 = _roots.keep(len(value_353.cells))
                                                                                                                    value_353.capacity = value_359 if value_360 <= value_359 else max(value_360, max(1, value_359 * 2))
                                                                                                                    if value_353.capacity != value_359:
                                                                                                                        value_353.owner = object()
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
                                                                                                    value_361 = local_t2p_l7058_084a31372a_275.get()
                                                                                                    _roots.operands[-1].append(value_361)
                                                                                                    if value_361 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_362 = value_361.get()
                                                                                                    _roots.operands[-1].append(value_362)
                                                                                                    value_363 = (value_362._fields[5].get() if value_362._addressed & (1 << 5) else value_362._fields[5])
                                                                                                    _roots.operands[-1].append(value_363)
                                                                                                    if value_363 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_364 = value_363.get()
                                                                                                    _roots.operands[-1].append(value_364)
                                                                                                    value_365 = local_t2p_l7062_ccc372905c_307
                                                                                                    value_366 = _roots.keep(value_365)
                                                                                                    if math.isnan(value_366):
                                                                                                        value_366 = 0
                                                                                                    elif math.isinf(value_366):
                                                                                                        value_366 = ((1 << 64) - 1) if value_366 > 0 else 0
                                                                                                    else:
                                                                                                        value_366 = int(value_366)
                                                                                                    value_367 = int(value_366) & ((1 << 64) - 1)
                                                                                                    if value_367 < 0 or value_367 >= len(value_364.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_368 = value_364.cells[value_367].get()
                                                                                                    _roots.operands[-1].append(value_368)
                                                                                                    if value_368 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_369 = value_368.get()
                                                                                                    _roots.operands[-1].append(value_369)
                                                                                                    value_370 = (value_369._fields[0].get() if value_369._addressed & (1 << 0) else value_369._fields[0])
                                                                                                    value_371 = value_370 < 0.0
                                                                                                    if value_371:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_372 = _roots.keep(None)
                                                                                                            try:
                                                                                                                value_374 = local_t2p_l7058_084a31372a_275.get()
                                                                                                                _roots.operands[-1].append(value_374)
                                                                                                                if value_374 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_375 = value_374.get()
                                                                                                                _roots.operands[-1].append(value_375)
                                                                                                                value_376 = (value_375._fields[5].get() if value_375._addressed & (1 << 5) else value_375._fields[5])
                                                                                                                _roots.operands[-1].append(value_376)
                                                                                                                if value_376 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_377 = value_376.get()
                                                                                                                _roots.operands[-1].append(value_377)
                                                                                                                value_373 = value_377
                                                                                                            except PortableFault as value_378:
                                                                                                                value_372 = value_378
                                                                                                                value_373 = None
                                                                                                            value_379 = local_t2p_l7062_ccc372905c_307
                                                                                                            value_380 = _roots.keep(value_379)
                                                                                                            if math.isnan(value_380):
                                                                                                                value_380 = 0
                                                                                                            elif math.isinf(value_380):
                                                                                                                value_380 = ((1 << 64) - 1) if value_380 > 0 else 0
                                                                                                            else:
                                                                                                                value_380 = int(value_380)
                                                                                                            value_381 = int(value_380) & ((1 << 64) - 1)
                                                                                                            value_382 = local_t2p_l7057_52460ac236_261.get()
                                                                                                            _roots.operands[-1].append(value_382)
                                                                                                            if value_382 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_383 = value_382.get()
                                                                                                            _roots.operands[-1].append(value_383)
                                                                                                            value_384 = (value_383._fields[0].get() if value_383._addressed & (1 << 0) else value_383._fields[0])
                                                                                                            _roots.operands[-1].append(value_384)
                                                                                                            value_385 = _Cell(value_384)
                                                                                                            _roots.operands[-1].append(value_385)
                                                                                                            value_386 = local_t2p_l7057_52460ac236_261.get()
                                                                                                            _roots.operands[-1].append(value_386)
                                                                                                            if value_386 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_387 = value_386.get()
                                                                                                            _roots.operands[-1].append(value_387)
                                                                                                            value_388 = (value_387._fields[1].get() if value_387._addressed & (1 << 1) else value_387._fields[1])
                                                                                                            _roots.operands[-1].append(value_388)
                                                                                                            if value_388 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_389 = value_388.get()
                                                                                                            _roots.operands[-1].append(value_389)
                                                                                                            value_390 = local_t2p_l7062_ccc372905c_307
                                                                                                            value_391 = _roots.keep(value_390)
                                                                                                            if math.isnan(value_391):
                                                                                                                value_391 = 0
                                                                                                            elif math.isinf(value_391):
                                                                                                                value_391 = ((1 << 64) - 1) if value_391 > 0 else 0
                                                                                                            else:
                                                                                                                value_391 = int(value_391)
                                                                                                            value_392 = int(value_391) & ((1 << 64) - 1)
                                                                                                            if value_392 < 0 or value_392 >= len(value_389.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_393 = value_389.cells[value_392].get()
                                                                                                            value_394 = _Cell(value_393)
                                                                                                            _roots.operands[-1].append(value_394)
                                                                                                            value_395 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssSpecificity_1_5c0521b4c2(state, value_385, value_394)
                                                                                                            _roots.operands[-1].append(value_395)
                                                                                                            if value_372 is not None:
                                                                                                                raise value_372
                                                                                                            if value_381 < 0 or value_381 >= len(value_373.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_373.cells[value_381].value = value_395
                                                                                                    else:
                                                                                                        pass
                                                                                                try:
                                                                                                    value_396 = local_t2p_l7058_084a31372a_275.get()
                                                                                                    if value_396 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_397 = value_396.get()
                                                                                                    value_398 = (value_397._fields[5].get() if value_397._addressed & (1 << 5) else value_397._fields[5])
                                                                                                    if value_398 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_399 = value_398.get()
                                                                                                    value_400 = local_t2p_l7062_ccc372905c_307
                                                                                                    value_401 = value_400
                                                                                                    if math.isnan(value_401):
                                                                                                        value_401 = 0
                                                                                                    elif math.isinf(value_401):
                                                                                                        value_401 = ((1 << 64) - 1) if value_401 > 0 else 0
                                                                                                    else:
                                                                                                        value_401 = int(value_401)
                                                                                                    value_402 = int(value_401) & ((1 << 64) - 1)
                                                                                                    if value_402 < 0 or value_402 >= len(value_399.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_403 = value_399.cells[value_402].get()
                                                                                                    local_t2p_l7064_1687488e83_403 = _roots.bind(_Cell(value_403))
                                                                                                finally:
                                                                                                    _roots.heap.poll()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_405 = local_t2p_l7059_9bfca27e89_301
                                                                                                    value_406 = _roots.keep(not (value_405))
                                                                                                    value_407 = value_406
                                                                                                    if not value_406:
                                                                                                        value_408 = local_t2p_l7064_1687488e83_403.get()
                                                                                                        _roots.operands[-1].append(value_408)
                                                                                                        value_409 = _Cell(value_408)
                                                                                                        _roots.operands[-1].append(value_409)
                                                                                                        value_410 = local_t2p_l7061_f5adcade20_306.get()
                                                                                                        _roots.operands[-1].append(value_410)
                                                                                                        value_411 = _Cell(value_410)
                                                                                                        _roots.operands[-1].append(value_411)
                                                                                                        value_412 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWeightGreater_b7b2f6e7b5(state, value_409, value_411)
                                                                                                        value_407 = value_412
                                                                                                    if value_407:
                                                                                                        try:
                                                                                                            value_413 = local_t2p_l7064_1687488e83_403.get()
                                                                                                            local_t2p_l7061_f5adcade20_306.value = value_413
                                                                                                        finally:
                                                                                                            _roots.heap.poll()
                                                                                                    else:
                                                                                                        pass
                                                                                                try:
                                                                                                    local_t2p_l7059_9bfca27e89_301 = True
                                                                                                finally:
                                                                                                    _roots.heap.poll()
                                                                                        value_339()
                                                                                    else:
                                                                                        pass
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_414 = local_t2p_l7062_ccc372905c_307
                                                                                    value_415 = value_414 + 1.0
                                                                                    local_t2p_l7062_ccc372905c_307 = value_415
                                                                                finally:
                                                                                    _roots.heap.poll()
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                                with _roots.heap.statement_context:
                                                                    value_416 = local_t2p_l7059_9bfca27e89_301
                                                                    value_417 = _roots.keep(not (value_416))
                                                                    if value_417:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_418 = local_t2p_l7057_52460ac236_261.get()
                                                                    _roots.operands[-1].append(value_418)
                                                                    if value_418 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_419 = value_418.get()
                                                                    _roots.operands[-1].append(value_419)
                                                                    value_420 = (value_419._fields[2].get() if value_419._addressed & (1 << 2) else value_419._fields[2])
                                                                    _roots.operands[-1].append(value_420)
                                                                    if value_420 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_421 = value_420.get()
                                                                    _roots.operands[-1].append(value_421)
                                                                    value_422 = _roots.keep(len(value_421.cells))
                                                                    value_423 = int(value_422) & ((1 << 64) - 1)
                                                                    value_424 = float(value_423)
                                                                    value_425 = value_424 == 0.0
                                                                    if value_425:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_426 = local_t2p_l7058_084a31372a_275.get()
                                                                    _roots.operands[-1].append(value_426)
                                                                    if value_426 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_427 = value_426.get()
                                                                    _roots.operands[-1].append(value_427)
                                                                    value_428 = (value_427._fields[2].get() if value_427._addressed & (1 << 2) else value_427._fields[2])
                                                                    value_429 = _roots.keep(not (value_428))
                                                                    value_430 = value_429
                                                                    if not value_429:
                                                                        value_431 = local_t2p_l7058_084a31372a_275.get()
                                                                        _roots.operands[-1].append(value_431)
                                                                        if value_431 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_432 = value_431.get()
                                                                        _roots.operands[-1].append(value_432)
                                                                        value_433 = (value_432._fields[0].get() if value_432._addressed & (1 << 0) else value_432._fields[0])
                                                                        _roots.operands[-1].append(value_433)
                                                                        if value_433 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_434 = value_433.get()
                                                                        _roots.operands[-1].append(value_434)
                                                                        value_435 = (value_434._fields[0].get() if value_434._addressed & (1 << 0) else value_434._fields[0])
                                                                        value_436 = local_t2p_l7061_f5adcade20_306.get()
                                                                        _roots.operands[-1].append(value_436)
                                                                        if value_436 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_437 = value_436.get()
                                                                        _roots.operands[-1].append(value_437)
                                                                        value_438 = (value_437._fields[0].get() if value_437._addressed & (1 << 0) else value_437._fields[0])
                                                                        value_439 = value_435 != value_438
                                                                        value_430 = value_439
                                                                    value_440 = value_430
                                                                    if not value_430:
                                                                        value_441 = local_t2p_l7058_084a31372a_275.get()
                                                                        _roots.operands[-1].append(value_441)
                                                                        if value_441 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_442 = value_441.get()
                                                                        _roots.operands[-1].append(value_442)
                                                                        value_443 = (value_442._fields[0].get() if value_442._addressed & (1 << 0) else value_442._fields[0])
                                                                        _roots.operands[-1].append(value_443)
                                                                        if value_443 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_444 = value_443.get()
                                                                        _roots.operands[-1].append(value_444)
                                                                        value_445 = (value_444._fields[1].get() if value_444._addressed & (1 << 1) else value_444._fields[1])
                                                                        value_446 = local_t2p_l7061_f5adcade20_306.get()
                                                                        _roots.operands[-1].append(value_446)
                                                                        if value_446 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_447 = value_446.get()
                                                                        _roots.operands[-1].append(value_447)
                                                                        value_448 = (value_447._fields[1].get() if value_447._addressed & (1 << 1) else value_447._fields[1])
                                                                        value_449 = value_445 != value_448
                                                                        value_440 = value_449
                                                                    value_450 = value_440
                                                                    if not value_440:
                                                                        value_451 = local_t2p_l7058_084a31372a_275.get()
                                                                        _roots.operands[-1].append(value_451)
                                                                        if value_451 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_452 = value_451.get()
                                                                        _roots.operands[-1].append(value_452)
                                                                        value_453 = (value_452._fields[0].get() if value_452._addressed & (1 << 0) else value_452._fields[0])
                                                                        _roots.operands[-1].append(value_453)
                                                                        if value_453 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_454 = value_453.get()
                                                                        _roots.operands[-1].append(value_454)
                                                                        value_455 = (value_454._fields[2].get() if value_454._addressed & (1 << 2) else value_454._fields[2])
                                                                        value_456 = local_t2p_l7061_f5adcade20_306.get()
                                                                        _roots.operands[-1].append(value_456)
                                                                        if value_456 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_457 = value_456.get()
                                                                        _roots.operands[-1].append(value_457)
                                                                        value_458 = (value_457._fields[2].get() if value_457._addressed & (1 << 2) else value_457._fields[2])
                                                                        value_459 = value_455 != value_458
                                                                        value_450 = value_459
                                                                    if value_450:
                                                                        try:
                                                                            local_t2p_l7065_a61fa5cebc_459 = ""
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        with _roots.heap.statement_context:
                                                                            try:
                                                                                local_t2p_l7066_746385d15e_460 = 0.0
                                                                            finally:
                                                                                _roots.heap.poll()
                                                                            with _roots.heap.statement_context:
                                                                                while True:
                                                                                    try:
                                                                                        value_462 = local_t2p_l7066_746385d15e_460
                                                                                        value_463 = local_t2p_l7057_52460ac236_261.get()
                                                                                        if value_463 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_464 = value_463.get()
                                                                                        value_465 = (value_464._fields[2].get() if value_464._addressed & (1 << 2) else value_464._fields[2])
                                                                                        if value_465 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_466 = value_465.get()
                                                                                        value_467 = len(value_466.cells)
                                                                                        value_468 = int(value_467) & ((1 << 64) - 1)
                                                                                        value_469 = float(value_468)
                                                                                        value_470 = value_462 < value_469
                                                                                        value_471 = value_470
                                                                                    finally:
                                                                                        _roots.heap.poll()
                                                                                    if not value_471:
                                                                                        break
                                                                                    try:
                                                                                        def value_472():
                                                                                            nonlocal local_t2p_l7042_2ea273042c_19, local_t2p_l7045_a9f98369d0_65, local_t2p_l7051_ac913e4996_193, local_t2p_l7052_1e66c7969d_198, local_t2p_l7056_378321b0b5_238, local_t2p_l7059_9bfca27e89_301, local_t2p_l7065_a61fa5cebc_459, local_t2p_l7066_746385d15e_460
                                                                                            try:
                                                                                                value_473 = local_t2p_l7057_52460ac236_261.get()
                                                                                                if value_473 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_474 = value_473.get()
                                                                                                value_475 = (value_474._fields[2].get() if value_474._addressed & (1 << 2) else value_474._fields[2])
                                                                                                if value_475 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_476 = value_475.get()
                                                                                                value_477 = local_t2p_l7066_746385d15e_460
                                                                                                value_478 = value_477
                                                                                                if math.isnan(value_478):
                                                                                                    value_478 = 0
                                                                                                elif math.isinf(value_478):
                                                                                                    value_478 = ((1 << 64) - 1) if value_478 > 0 else 0
                                                                                                else:
                                                                                                    value_478 = int(value_478)
                                                                                                value_479 = int(value_478) & ((1 << 64) - 1)
                                                                                                if value_479 < 0 or value_479 >= len(value_476.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_480 = value_476.cells[value_479].get()
                                                                                                local_t2p_l7067_0048d86a68_480 = value_480
                                                                                            finally:
                                                                                                _roots.heap.poll()
                                                                                            with _roots.heap.statement_context:
                                                                                                value_482 = local_t2p_l7066_746385d15e_460
                                                                                                value_483 = value_482 != 0.0
                                                                                                if value_483:
                                                                                                    try:
                                                                                                        value_484 = local_t2p_l7065_a61fa5cebc_459
                                                                                                        value_485 = value_484 + ","
                                                                                                        local_t2p_l7065_a61fa5cebc_459 = value_485
                                                                                                    finally:
                                                                                                        _roots.heap.poll()
                                                                                                else:
                                                                                                    pass
                                                                                            with _roots.heap.statement_context:
                                                                                                value_486 = local_t2p_l7065_a61fa5cebc_459
                                                                                                value_487 = local_t2p_l7057_52460ac236_261.get()
                                                                                                _roots.operands[-1].append(value_487)
                                                                                                if value_487 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_488 = value_487.get()
                                                                                                _roots.operands[-1].append(value_488)
                                                                                                value_489 = (value_488._fields[0].get() if value_488._addressed & (1 << 0) else value_488._fields[0])
                                                                                                _roots.operands[-1].append(value_489)
                                                                                                value_490 = _Cell(value_489)
                                                                                                _roots.operands[-1].append(value_490)
                                                                                                value_491 = local_t2p_l7067_0048d86a68_480
                                                                                                value_492 = _Cell(value_491)
                                                                                                _roots.operands[-1].append(value_492)
                                                                                                value_493 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6(state, value_490, value_492)
                                                                                                value_494 = _Cell(value_493)
                                                                                                _roots.operands[-1].append(value_494)
                                                                                                value_495 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_494)
                                                                                                value_496 = "{\"name\":" + value_495
                                                                                                value_497 = value_496 + ",\"value\":"
                                                                                                value_498 = local_t2p_l7057_52460ac236_261.get()
                                                                                                _roots.operands[-1].append(value_498)
                                                                                                if value_498 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_499 = value_498.get()
                                                                                                _roots.operands[-1].append(value_499)
                                                                                                value_500 = (value_499._fields[0].get() if value_499._addressed & (1 << 0) else value_499._fields[0])
                                                                                                _roots.operands[-1].append(value_500)
                                                                                                value_501 = _Cell(value_500)
                                                                                                _roots.operands[-1].append(value_501)
                                                                                                value_502 = local_t2p_l7057_52460ac236_261.get()
                                                                                                _roots.operands[-1].append(value_502)
                                                                                                if value_502 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_503 = value_502.get()
                                                                                                _roots.operands[-1].append(value_503)
                                                                                                value_504 = (value_503._fields[0].get() if value_503._addressed & (1 << 0) else value_503._fields[0])
                                                                                                _roots.operands[-1].append(value_504)
                                                                                                value_505 = _Cell(value_504)
                                                                                                _roots.operands[-1].append(value_505)
                                                                                                value_506 = local_t2p_l7067_0048d86a68_480
                                                                                                value_507 = _Cell(value_506)
                                                                                                _roots.operands[-1].append(value_507)
                                                                                                value_508 = _Cell("value")
                                                                                                _roots.operands[-1].append(value_508)
                                                                                                value_509 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_505, value_507, value_508)
                                                                                                value_510 = _Cell(value_509)
                                                                                                _roots.operands[-1].append(value_510)
                                                                                                value_511 = fn_t2p_rt_browser_presentation_ts_text_1371_7534acf465(state, value_501, value_510)
                                                                                                value_512 = _Cell(value_511)
                                                                                                _roots.operands[-1].append(value_512)
                                                                                                value_513 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_512)
                                                                                                value_514 = value_497 + value_513
                                                                                                value_515 = value_514 + ",\"important\":"
                                                                                                value_516 = local_t2p_l7057_52460ac236_261.get()
                                                                                                _roots.operands[-1].append(value_516)
                                                                                                if value_516 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_517 = value_516.get()
                                                                                                _roots.operands[-1].append(value_517)
                                                                                                value_518 = (value_517._fields[0].get() if value_517._addressed & (1 << 0) else value_517._fields[0])
                                                                                                _roots.operands[-1].append(value_518)
                                                                                                value_519 = _Cell(value_518)
                                                                                                _roots.operands[-1].append(value_519)
                                                                                                value_520 = local_t2p_l7057_52460ac236_261.get()
                                                                                                _roots.operands[-1].append(value_520)
                                                                                                if value_520 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_521 = value_520.get()
                                                                                                _roots.operands[-1].append(value_521)
                                                                                                value_522 = (value_521._fields[0].get() if value_521._addressed & (1 << 0) else value_521._fields[0])
                                                                                                _roots.operands[-1].append(value_522)
                                                                                                value_523 = _Cell(value_522)
                                                                                                _roots.operands[-1].append(value_523)
                                                                                                value_524 = local_t2p_l7067_0048d86a68_480
                                                                                                value_525 = _Cell(value_524)
                                                                                                _roots.operands[-1].append(value_525)
                                                                                                value_526 = _Cell("important")
                                                                                                _roots.operands[-1].append(value_526)
                                                                                                value_527 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_523, value_525, value_526)
                                                                                                value_528 = _Cell(value_527)
                                                                                                _roots.operands[-1].append(value_528)
                                                                                                value_529 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_519, value_528)
                                                                                                _roots.operands[-1].append(value_529)
                                                                                                if value_529 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_530 = value_529.get()
                                                                                                _roots.operands[-1].append(value_530)
                                                                                                value_531 = (value_530._fields[1].get() if value_530._addressed & (1 << 1) else value_530._fields[1])
                                                                                                value_532 = value_531 == "true"
                                                                                                if value_532:
                                                                                                    value_533 = "true"
                                                                                                else:
                                                                                                    value_533 = "false"
                                                                                                value_534 = value_515 + value_533
                                                                                                value_535 = value_534 + ",\"ids\":"
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_536 = local_t2p_l7061_f5adcade20_306.get()
                                                                                                        if value_536 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_537 = value_536.get()
                                                                                                        value_538 = (value_537._fields[0].get() if value_537._addressed & (1 << 0) else value_537._fields[0])
                                                                                                        local_t2p_l7068_7e829b7964_538 = value_538
                                                                                                    finally:
                                                                                                        _roots.heap.poll()
                                                                                                    value_540 = local_t2p_l7068_7e829b7964_538
                                                                                                    value_541 = value_540 == 0.0
                                                                                                    if value_541:
                                                                                                        value_542 = "0"
                                                                                                    else:
                                                                                                        value_543 = local_t2p_l7068_7e829b7964_538
                                                                                                        value_544 = _roots.keep(_t2p_float_text(value_543, 64, "Decimal"))
                                                                                                        value_542 = value_544
                                                                                                    value_545 = _roots.keep(value_542)
                                                                                                value_546 = value_535 + value_545
                                                                                                value_547 = value_546 + ",\"classes\":"
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_548 = local_t2p_l7061_f5adcade20_306.get()
                                                                                                        if value_548 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_549 = value_548.get()
                                                                                                        value_550 = (value_549._fields[1].get() if value_549._addressed & (1 << 1) else value_549._fields[1])
                                                                                                        local_t2p_l7069_2d002f56e8_550 = value_550
                                                                                                    finally:
                                                                                                        _roots.heap.poll()
                                                                                                    value_552 = local_t2p_l7069_2d002f56e8_550
                                                                                                    value_553 = value_552 == 0.0
                                                                                                    if value_553:
                                                                                                        value_554 = "0"
                                                                                                    else:
                                                                                                        value_555 = local_t2p_l7069_2d002f56e8_550
                                                                                                        value_556 = _roots.keep(_t2p_float_text(value_555, 64, "Decimal"))
                                                                                                        value_554 = value_556
                                                                                                    value_557 = _roots.keep(value_554)
                                                                                                value_558 = value_547 + value_557
                                                                                                value_559 = value_558 + ",\"types\":"
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_560 = local_t2p_l7061_f5adcade20_306.get()
                                                                                                        if value_560 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_561 = value_560.get()
                                                                                                        value_562 = (value_561._fields[2].get() if value_561._addressed & (1 << 2) else value_561._fields[2])
                                                                                                        local_t2p_l7070_7bb1714a7d_562 = value_562
                                                                                                    finally:
                                                                                                        _roots.heap.poll()
                                                                                                    value_564 = local_t2p_l7070_7bb1714a7d_562
                                                                                                    value_565 = value_564 == 0.0
                                                                                                    if value_565:
                                                                                                        value_566 = "0"
                                                                                                    else:
                                                                                                        value_567 = local_t2p_l7070_7bb1714a7d_562
                                                                                                        value_568 = _roots.keep(_t2p_float_text(value_567, 64, "Decimal"))
                                                                                                        value_566 = value_568
                                                                                                    value_569 = _roots.keep(value_566)
                                                                                                value_570 = value_559 + value_569
                                                                                                value_571 = value_570 + "}"
                                                                                                value_572 = value_486 + value_571
                                                                                                local_t2p_l7065_a61fa5cebc_459 = value_572
                                                                                        value_472()
                                                                                    except _Continue:
                                                                                        pass
                                                                                    except _Break:
                                                                                        break
                                                                                    try:
                                                                                        def value_573():
                                                                                            nonlocal local_t2p_l7042_2ea273042c_19, local_t2p_l7045_a9f98369d0_65, local_t2p_l7051_ac913e4996_193, local_t2p_l7052_1e66c7969d_198, local_t2p_l7056_378321b0b5_238, local_t2p_l7059_9bfca27e89_301, local_t2p_l7065_a61fa5cebc_459, local_t2p_l7066_746385d15e_460
                                                                                            try:
                                                                                                value_574 = local_t2p_l7066_746385d15e_460
                                                                                                value_575 = value_574 + 1.0
                                                                                                local_t2p_l7066_746385d15e_460 = value_575
                                                                                            finally:
                                                                                                _roots.heap.poll()
                                                                                        value_573()
                                                                                    except _Continue:
                                                                                        continue
                                                                                    except _Break:
                                                                                        break
                                                                        try:
                                                                            value_576 = None
                                                                            try:
                                                                                value_578 = local_t2p_l7058_084a31372a_275.get()
                                                                                if value_578 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_579 = value_578.get()
                                                                                value_577 = value_579
                                                                            except PortableFault as value_580:
                                                                                value_576 = value_580
                                                                                value_577 = None
                                                                            value_581 = local_t2p_l7061_f5adcade20_306.get()
                                                                            if value_576 is not None:
                                                                                raise value_576
                                                                            value_577._cell(0).value = value_581
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        try:
                                                                            value_582 = None
                                                                            try:
                                                                                value_584 = local_t2p_l7058_084a31372a_275.get()
                                                                                if value_584 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_585 = value_584.get()
                                                                                value_583 = value_585
                                                                            except PortableFault as value_586:
                                                                                value_582 = value_586
                                                                                value_583 = None
                                                                            value_587 = local_t2p_l7065_a61fa5cebc_459
                                                                            if value_582 is not None:
                                                                                raise value_582
                                                                            value_583._cell(1).value = value_587
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        try:
                                                                            value_588 = None
                                                                            try:
                                                                                value_590 = local_t2p_l7058_084a31372a_275.get()
                                                                                if value_590 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_591 = value_590.get()
                                                                                value_589 = value_591
                                                                            except PortableFault as value_592:
                                                                                value_588 = value_592
                                                                                value_589 = None
                                                                            if value_588 is not None:
                                                                                raise value_588
                                                                            value_589._cell(2).value = True
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_593 = local_t2p_l7051_ac913e4996_193
                                                                    value_594 = _roots.keep(not (value_593))
                                                                    if value_594:
                                                                        try:
                                                                            value_595 = local_t2p_l7042_2ea273042c_19
                                                                            value_596 = value_595 + ","
                                                                            local_t2p_l7042_2ea273042c_19 = value_596
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                    else:
                                                                        pass
                                                                try:
                                                                    local_t2p_l7051_ac913e4996_193 = False
                                                                finally:
                                                                    _roots.heap.poll()
                                                                try:
                                                                    value_597 = local_t2p_l7042_2ea273042c_19
                                                                    value_598 = local_t2p_l7058_084a31372a_275.get()
                                                                    if value_598 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_599 = value_598.get()
                                                                    value_600 = (value_599._fields[1].get() if value_599._addressed & (1 << 1) else value_599._fields[1])
                                                                    value_601 = value_597 + value_600
                                                                    local_t2p_l7042_2ea273042c_19 = value_601
                                                                finally:
                                                                    _roots.heap.poll()
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_602 = local_t2p_l7056_378321b0b5_238
                                                                value_603 = value_602 + 1.0
                                                                local_t2p_l7056_378321b0b5_238 = value_603
                                                            finally:
                                                                _roots.heap.poll()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_238()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_604 = local_t2p_l7052_1e66c7969d_198
                                        value_605 = value_604 + 1.0
                                        local_t2p_l7052_1e66c7969d_198 = value_605
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_606 = local_t2p_l7042_2ea273042c_19
                value_607 = value_606 + "]}"
                return value_607
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_655b9f0c70 = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_655b9f0c70(state, local_t2p_l7071_ae2b0fa777_0):
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_655b9f0c70"
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_655b9f0c70, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_655b9f0c70:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_655b9f0c70 = True
    with state._heap.frame(state, (local_t2p_l7071_ae2b0fa777_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_browser_presentation_ts_active_90_467062c7d2(state)
                value_3 = _roots.keep(not (value_2))
                if value_3:
                    with _roots.heap.statement_context:
                        def value_4():
                            def invoke():
                                return fn_t2p_rt_browser_presentation_ts_t2p_stati_2883c80d95(state)
                            def clone():
                                return value_4()
                            return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_2883c80d95, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_2883c80d95), (state, ))
                        value_5 = _roots.keep(value_4())
                        _roots.operands[0].append(value_5)
                        return value_5
                else:
                    pass
            try:
                value_6 = local_t2p_l7071_ae2b0fa777_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l7072_d52099284f_10 = _roots.bind(_Cell(value_10))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_12 = _Cell("TAGC_FRAME_FULL")
                _roots.operands[-1].append(value_12)
                value_13 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l7073_77cb380c5c_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = _Cell("TAGC_FRAME_STATS")
                _roots.operands[-1].append(value_15)
                value_16 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l7074_eb2fb2357b_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l7075_4616c1c0b8_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l7075_4616c1c0b8_18)
                    value_21 = _roots.keep(value_20)
                local_t2p_l7076_7f6ef483be_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_23 = _Vector([], 0)
                        local_t2p_l7077_6168e19b1e_23 = _roots.bind(_Cell(value_23))
                    finally:
                        _roots.heap.poll()
                    value_25 = _roots.keep(local_t2p_l7077_6168e19b1e_23)
                    value_26 = _roots.keep(value_25)
                local_t2p_l7078_d22b6cb36c_26 = _roots.bind(_Cell(value_26))
            try:
                value_28 = -(1.0)
                local_t2p_l7079_0310016eca_28 = _roots.bind(_Cell(value_28))
            finally:
                _roots.heap.poll()
            try:
                value_30 = -(2.0)
                local_t2p_l7080_35b2fcf8d0_30 = _roots.bind(_Cell(value_30))
            finally:
                _roots.heap.poll()
            try:
                value_32 = -(1.0)
                local_t2p_l7081_fa7462367e_32 = _roots.bind(_Cell(value_32))
            finally:
                _roots.heap.poll()
            try:
                value_34 = -(1.0)
                local_t2p_l7082_cc112da105_34 = _roots.bind(_Cell(value_34))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_36 = local_t2p_l7071_ae2b0fa777_0.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l7072_d52099284f_10.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l7073_77cb380c5c_13.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l7074_eb2fb2357b_16.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _roots.keep(local_t2p_l7076_7f6ef483be_21)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _roots.keep(local_t2p_l7078_d22b6cb36c_26)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _roots.keep(local_t2p_l7079_0310016eca_28)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = _roots.keep(local_t2p_l7080_35b2fcf8d0_30)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _roots.keep(local_t2p_l7081_fa7462367e_32)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _roots.keep(local_t2p_l7082_cc112da105_34)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                def value_56(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9):
                    def invoke():
                        return fn_t2p_rt_browser_presentation_ts_t2p_stati_65acfc7f15(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9)
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture1.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture2.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture3.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture4.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture5.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture6.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture7.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture8.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture9.get()
                        value_76 = _Cell(value_75)
                        return value_56(value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76)
                    return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_65acfc7f15, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_65acfc7f15), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9,))
                value_77 = _roots.keep(value_56(value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55))
                _roots.operands[0].append(value_77)
                return value_77
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_jsBrowser_721a905b15(state, local_t2p_l7083_921497341c_0) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_721a905b15"
    with state._heap.frame(state, (local_t2p_l7083_921497341c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l7083_921497341c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_presentation_ts_jsBrowser_655b9f0c70(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l7084_b83fef5009_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l7084_b83fef5009_4.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_stati_2883c80d95(state) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_2883c80d95"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_stati_233fa7e0de(state, local_t2p_l7085_c134061273_0, local_t2p_l7086_f72483b8b5_1, local_t2p_l7087_0cdf0d41c8_2, local_t2p_l7088_4113321ca5_3) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_233fa7e0de"
    with state._heap.frame(state, (local_t2p_l7085_c134061273_0, local_t2p_l7086_f72483b8b5_1, local_t2p_l7087_0cdf0d41c8_2, local_t2p_l7088_4113321ca5_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l7085_c134061273_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l7088_4113321ca5_3.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l7087_0cdf0d41c8_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l7086_f72483b8b5_1.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_presentation_ts_renderNod_00de732003(state, value_6, value_8, value_10, value_13)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_65acfc7f15 = False
def fn_t2p_rt_browser_presentation_ts_t2p_stati_65acfc7f15(state, local_t2p_l7089_c4bf11a821_0, local_t2p_l7090_dc1d86bc79_1, local_t2p_l7091_4fa5cae30f_2, local_t2p_l7092_bf8075068c_3, local_t2p_l7093_062dc24d80_4, local_t2p_l7094_4017ea7fe7_5, local_t2p_l7095_908c5921b0_6, local_t2p_l7096_753c1dbaf3_7, local_t2p_l7097_a15ae886d2_8, local_t2p_l7098_55c3d76733_9) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_65acfc7f15"
    global _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_65acfc7f15, unit_3aedb8bf3be5, unit_73e301235121, unit_8bbb157562b1, unit_afafec92a2a5, unit_bc6bfd611a40, unit_be57b8cdc201
    if not _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_65acfc7f15:
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_65acfc7f15 = True
    with state._heap.frame(state, (local_t2p_l7089_c4bf11a821_0, local_t2p_l7090_dc1d86bc79_1, local_t2p_l7091_4fa5cae30f_2, local_t2p_l7092_bf8075068c_3, local_t2p_l7093_062dc24d80_4, local_t2p_l7094_4017ea7fe7_5, local_t2p_l7095_908c5921b0_6, local_t2p_l7096_753c1dbaf3_7, local_t2p_l7097_a15ae886d2_8, local_t2p_l7098_55c3d76733_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l7089_c4bf11a821_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[10].get() if value_12._addressed & (1 << 10) else value_12._fields[10])
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                if value_15:
                    value_17 = local_t2p_l7089_c4bf11a821_0.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[10].get() if value_18._addressed & (1 << 10) else value_18._fields[10])
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                    value_16 = value_21
                else:
                    value_22 = _roots.keep(-(1.0))
                    value_16 = value_22
                local_t2p_l7099_80cd15b541_22 = value_16
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_24 = -(1.0)
                        value_25 = local_t2p_l7099_80cd15b541_22
                        value_26 = -(1.0)
                        value_27 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorObser_0aadd1d6ee(True, value_24, value_25, False, value_26)
                        local_t2p_l7100_728d0f23f4_27 = _roots.bind(_Cell(value_27))
                    finally:
                        _roots.heap.poll()
                    value_29 = _roots.keep(local_t2p_l7100_728d0f23f4_27)
                    value_30 = _roots.keep(value_29)
                local_t2p_l7101_388cd65f61_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l7091_4fa5cae30f_2.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                value_35 = value_34 == "1"
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l7095_908c5921b0_6.get()
                    _roots.operands[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    value_39 = local_t2p_l7090_dc1d86bc79_1.get()
                    _roots.operands[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _roots.operands[-1].append(value_40)
                    value_41 = (value_40._fields[4].get() if value_40._addressed & (1 << 4) else value_40._fields[4])
                    value_42 = value_38 != value_41
                    value_36 = value_42
                value_43 = value_36
                if not value_36:
                    value_44 = local_t2p_l7096_753c1dbaf3_7.get()
                    _roots.operands[-1].append(value_44)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_46 = local_t2p_l7099_80cd15b541_22
                    value_47 = value_45 != value_46
                    value_43 = value_47
                value_48 = value_43
                if not value_43:
                    value_49 = local_t2p_l7097_a15ae886d2_8.get()
                    _roots.operands[-1].append(value_49)
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    value_51 = state.global_t2p_rt_browser_presentation_ts_width_868_463a3dd5a7.get()
                    value_52 = value_50 != value_51
                    value_48 = value_52
                value_53 = value_48
                if not value_48:
                    value_54 = local_t2p_l7098_55c3d76733_9.get()
                    _roots.operands[-1].append(value_54)
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_56 = state.global_t2p_rt_browser_presentation_ts_height_87_b20c98cd43.get()
                    value_57 = value_55 != value_56
                    value_53 = value_57
                value_58 = value_53
                if not value_53:
                    value_59 = local_t2p_l7093_062dc24d80_4.get()
                    _roots.operands[-1].append(value_59)
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59.get()
                    _roots.operands[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _roots.operands[-1].append(value_61)
                    value_62 = _roots.keep(len(value_61.cells))
                    value_63 = int(value_62) & ((1 << 64) - 1)
                    value_64 = float(value_63)
                    value_65 = local_t2p_l7090_dc1d86bc79_1.get()
                    _roots.operands[-1].append(value_65)
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    _roots.operands[-1].append(value_66)
                    value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                    _roots.operands[-1].append(value_67)
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67.get()
                    _roots.operands[-1].append(value_68)
                    value_69 = _roots.keep(len(value_68.cells))
                    value_70 = int(value_69) & ((1 << 64) - 1)
                    value_71 = float(value_70)
                    value_72 = value_64 != value_71
                    value_58 = value_72
                local_t2p_l7102_27c628d871_72 = value_58
            with _roots.heap.statement_context:
                value_74 = local_t2p_l7094_4017ea7fe7_5.get()
                _roots.operands[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _roots.operands[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _roots.operands[-1].append(value_76)
                value_77 = _roots.keep(len(value_76.cells))
                value_78 = int(value_77) & ((1 << 64) - 1)
                value_79 = float(value_78)
                value_80 = local_t2p_l7089_c4bf11a821_0.get()
                _roots.operands[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _roots.operands[-1].append(value_81)
                value_82 = (value_81._fields[12].get() if value_81._addressed & (1 << 12) else value_81._fields[12])
                _roots.operands[-1].append(value_82)
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _roots.operands[-1].append(value_83)
                value_84 = _roots.keep(len(value_83.cells))
                value_85 = int(value_84) & ((1 << 64) - 1)
                value_86 = float(value_85)
                value_87 = value_79 != value_86
                value_88 = value_87
                if not value_87:
                    value_89 = local_t2p_l7097_a15ae886d2_8.get()
                    _roots.operands[-1].append(value_89)
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    value_91 = state.global_t2p_rt_browser_presentation_ts_width_868_463a3dd5a7.get()
                    value_92 = value_90 != value_91
                    value_88 = value_92
                value_93 = value_88
                if not value_88:
                    value_94 = local_t2p_l7098_55c3d76733_9.get()
                    _roots.operands[-1].append(value_94)
                    if value_94 is None:
                        raise PortableFault(1, None)
                    value_95 = value_94.get()
                    value_96 = state.global_t2p_rt_browser_presentation_ts_height_87_b20c98cd43.get()
                    value_97 = value_95 != value_96
                    value_93 = value_97
                local_t2p_l7103_b4ea0d9b42_97 = value_93
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7104_7df9cbe997_98 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_100 = local_t2p_l7104_7df9cbe997_98
                            value_101 = local_t2p_l7089_c4bf11a821_0.get()
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            value_103 = (value_102._fields[12].get() if value_102._addressed & (1 << 12) else value_102._fields[12])
                            if value_103 is None:
                                raise PortableFault(1, None)
                            value_104 = value_103.get()
                            value_105 = len(value_104.cells)
                            value_106 = int(value_105) & ((1 << 64) - 1)
                            value_107 = float(value_106)
                            value_108 = value_100 < value_107
                            value_109 = value_108
                        finally:
                            _roots.heap.poll()
                        if not value_109:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_110 = local_t2p_l7089_c4bf11a821_0.get()
                                    if value_110 is None:
                                        raise PortableFault(1, None)
                                    value_111 = value_110.get()
                                    value_112 = (value_111._fields[12].get() if value_111._addressed & (1 << 12) else value_111._fields[12])
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    value_114 = local_t2p_l7104_7df9cbe997_98
                                    value_115 = value_114
                                    if math.isnan(value_115):
                                        value_115 = 0
                                    elif math.isinf(value_115):
                                        value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                    else:
                                        value_115 = int(value_115)
                                    value_116 = int(value_115) & ((1 << 64) - 1)
                                    if value_116 < 0 or value_116 >= len(value_113.cells):
                                        raise PortableFault(1, None)
                                    value_117 = value_113.cells[value_116].get()
                                    local_t2p_l7105_fb6c07b17f_117 = _roots.bind(_Cell(value_117))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_119 = local_t2p_l7105_fb6c07b17f_117.get()
                                    _roots.operands[-1].append(value_119)
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    _roots.operands[-1].append(value_120)
                                    value_121 = (value_120._fields[4].get() if value_120._addressed & (1 << 4) else value_120._fields[4])
                                    _roots.operands[-1].append(value_121)
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.invoke()
                                with _roots.heap.statement_context:
                                    value_123 = local_t2p_l7104_7df9cbe997_98
                                    value_124 = local_t2p_l7094_4017ea7fe7_5.get()
                                    _roots.operands[-1].append(value_124)
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    _roots.operands[-1].append(value_125)
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    _roots.operands[-1].append(value_126)
                                    value_127 = _roots.keep(len(value_126.cells))
                                    value_128 = int(value_127) & ((1 << 64) - 1)
                                    value_129 = float(value_128)
                                    value_130 = value_123 >= value_129
                                    value_131 = value_130
                                    if not value_130:
                                        value_132 = local_t2p_l7094_4017ea7fe7_5.get()
                                        _roots.operands[-1].append(value_132)
                                        if value_132 is None:
                                            raise PortableFault(1, None)
                                        value_133 = value_132.get()
                                        _roots.operands[-1].append(value_133)
                                        if value_133 is None:
                                            raise PortableFault(1, None)
                                        value_134 = value_133.get()
                                        _roots.operands[-1].append(value_134)
                                        value_135 = local_t2p_l7104_7df9cbe997_98
                                        value_136 = _roots.keep(value_135)
                                        if math.isnan(value_136):
                                            value_136 = 0
                                        elif math.isinf(value_136):
                                            value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                                        else:
                                            value_136 = int(value_136)
                                        value_137 = int(value_136) & ((1 << 64) - 1)
                                        if value_137 < 0 or value_137 >= len(value_134.cells):
                                            raise PortableFault(1, None)
                                        value_138 = value_134.cells[value_137].get()
                                        _roots.operands[-1].append(value_138)
                                        if value_138 is None:
                                            raise PortableFault(1, None)
                                        value_139 = value_138.get()
                                        _roots.operands[-1].append(value_139)
                                        value_140 = (value_139._fields[0].get() if value_139._addressed & (1 << 0) else value_139._fields[0])
                                        _roots.operands[-1].append(value_140)
                                        value_141 = local_t2p_l7105_fb6c07b17f_117.get()
                                        _roots.operands[-1].append(value_141)
                                        if value_141 is None:
                                            raise PortableFault(1, None)
                                        value_142 = value_141.get()
                                        _roots.operands[-1].append(value_142)
                                        value_143 = (value_142._fields[1].get() if value_142._addressed & (1 << 1) else value_142._fields[1])
                                        _roots.operands[-1].append(value_143)
                                        value_144 = _reference_identity(value_140) != _reference_identity(value_143)
                                        value_131 = value_144
                                    if value_131:
                                        def value_145():
                                            nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7104_7df9cbe997_98
                                            try:
                                                local_t2p_l7103_b4ea0d9b42_97 = True
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_145()
                                    else:
                                        pass
                                try:
                                    value_146 = local_t2p_l7094_4017ea7fe7_5.get()
                                    if value_146 is None:
                                        raise PortableFault(1, None)
                                    value_147 = value_146.get()
                                    if value_147 is None:
                                        raise PortableFault(1, None)
                                    value_148 = value_147.get()
                                    value_149 = local_t2p_l7104_7df9cbe997_98
                                    value_150 = value_149
                                    if math.isnan(value_150):
                                        value_150 = 0
                                    elif math.isinf(value_150):
                                        value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                    else:
                                        value_150 = int(value_150)
                                    value_151 = int(value_150) & ((1 << 64) - 1)
                                    if value_151 < 0 or value_151 >= len(value_148.cells):
                                        raise PortableFault(1, None)
                                    value_152 = value_148.cells[value_151].get()
                                    local_t2p_l7106_fef015c9d7_152 = _roots.bind(_Cell(value_152))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_154 = local_t2p_l7106_fef015c9d7_152.get()
                                    _roots.operands[-1].append(value_154)
                                    if value_154 is None:
                                        raise PortableFault(1, None)
                                    value_155 = value_154.get()
                                    _roots.operands[-1].append(value_155)
                                    value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                                    value_157 = local_t2p_l7105_fb6c07b17f_117.get()
                                    _roots.operands[-1].append(value_157)
                                    if value_157 is None:
                                        raise PortableFault(1, None)
                                    value_158 = value_157.get()
                                    _roots.operands[-1].append(value_158)
                                    value_159 = (value_158._fields[2].get() if value_158._addressed & (1 << 2) else value_158._fields[2])
                                    _roots.operands[-1].append(value_159)
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    _roots.operands[-1].append(value_160)
                                    value_161 = (value_160._fields[0].get() if value_160._addressed & (1 << 0) else value_160._fields[0])
                                    value_162 = value_156 != value_161
                                    value_163 = value_162
                                    if not value_162:
                                        value_164 = local_t2p_l7106_fef015c9d7_152.get()
                                        _roots.operands[-1].append(value_164)
                                        if value_164 is None:
                                            raise PortableFault(1, None)
                                        value_165 = value_164.get()
                                        _roots.operands[-1].append(value_165)
                                        value_166 = (value_165._fields[2].get() if value_165._addressed & (1 << 2) else value_165._fields[2])
                                        value_167 = local_t2p_l7105_fb6c07b17f_117.get()
                                        _roots.operands[-1].append(value_167)
                                        if value_167 is None:
                                            raise PortableFault(1, None)
                                        value_168 = value_167.get()
                                        _roots.operands[-1].append(value_168)
                                        value_169 = (value_168._fields[2].get() if value_168._addressed & (1 << 2) else value_168._fields[2])
                                        _roots.operands[-1].append(value_169)
                                        if value_169 is None:
                                            raise PortableFault(1, None)
                                        value_170 = value_169.get()
                                        _roots.operands[-1].append(value_170)
                                        value_171 = (value_170._fields[1].get() if value_170._addressed & (1 << 1) else value_170._fields[1])
                                        value_172 = value_166 != value_171
                                        value_163 = value_172
                                    if value_163:
                                        def value_173():
                                            nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7104_7df9cbe997_98
                                            try:
                                                local_t2p_l7103_b4ea0d9b42_97 = True
                                            finally:
                                                _roots.heap.poll()
                                        value_173()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_174 = local_t2p_l7104_7df9cbe997_98
                                value_175 = value_174 + 1.0
                                local_t2p_l7104_7df9cbe997_98 = value_175
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_176 = local_t2p_l7103_b4ea0d9b42_97
                if value_176:
                    with _roots.heap.statement_context:
                        value_177 = local_t2p_l7094_4017ea7fe7_5.get()
                        _roots.operands[-1].append(value_177)
                        with _roots.heap.scope_context:
                            try:
                                value_178 = _Vector([], 0)
                                local_t2p_l7107_13f55b085a_178 = _roots.bind(_Cell(value_178))
                            finally:
                                _roots.heap.poll()
                            value_180 = _roots.keep(local_t2p_l7107_13f55b085a_178)
                            value_181 = _roots.keep(value_180)
                        if value_177 is None:
                            raise PortableFault(1, None)
                        value_177.value = value_181
                    try:
                        local_t2p_l7102_27c628d871_72 = True
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l7108_a5f0511182_181 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_183 = local_t2p_l7108_a5f0511182_181
                                    value_184 = local_t2p_l7089_c4bf11a821_0.get()
                                    if value_184 is None:
                                        raise PortableFault(1, None)
                                    value_185 = value_184.get()
                                    value_186 = (value_185._fields[12].get() if value_185._addressed & (1 << 12) else value_185._fields[12])
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    value_188 = len(value_187.cells)
                                    value_189 = int(value_188) & ((1 << 64) - 1)
                                    value_190 = float(value_189)
                                    value_191 = value_183 < value_190
                                    value_192 = value_191
                                finally:
                                    _roots.heap.poll()
                                if not value_192:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_193 = local_t2p_l7089_c4bf11a821_0.get()
                                            if value_193 is None:
                                                raise PortableFault(1, None)
                                            value_194 = value_193.get()
                                            value_195 = (value_194._fields[12].get() if value_194._addressed & (1 << 12) else value_194._fields[12])
                                            if value_195 is None:
                                                raise PortableFault(1, None)
                                            value_196 = value_195.get()
                                            value_197 = local_t2p_l7108_a5f0511182_181
                                            value_198 = value_197
                                            if math.isnan(value_198):
                                                value_198 = 0
                                            elif math.isinf(value_198):
                                                value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                                            else:
                                                value_198 = int(value_198)
                                            value_199 = int(value_198) & ((1 << 64) - 1)
                                            if value_199 < 0 or value_199 >= len(value_196.cells):
                                                raise PortableFault(1, None)
                                            value_200 = value_196.cells[value_199].get()
                                            local_t2p_l7109_378186fc0b_200 = _roots.bind(_Cell(value_200))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            def value_202():
                                                nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7108_a5f0511182_181
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_203 = _Vector([], 0)
                                                        local_t2p_l7110_9346cdbb20_203 = _roots.bind(_Cell(value_203))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_205 = _roots.keep(local_t2p_l7110_9346cdbb20_203)
                                                    value_206 = _roots.keep(value_205)
                                                return value_206
                                            value_207 = _roots.keep(value_202())
                                            local_t2p_l7111_848ff13d99_207 = _roots.bind(_Cell(value_207))
                                        with _roots.heap.statement_context:
                                            def value_209():
                                                nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7108_a5f0511182_181
                                                try:
                                                    local_t2p_l7112_a4d5508b91_209 = 0.0
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_211 = local_t2p_l7112_a4d5508b91_209
                                                            value_212 = local_t2p_l7109_378186fc0b_200.get()
                                                            if value_212 is None:
                                                                raise PortableFault(1, None)
                                                            value_213 = value_212.get()
                                                            value_214 = (value_213._fields[1].get() if value_213._addressed & (1 << 1) else value_213._fields[1])
                                                            if value_214 is None:
                                                                raise PortableFault(1, None)
                                                            value_215 = value_214.get()
                                                            value_216 = (value_215._fields[1].get() if value_215._addressed & (1 << 1) else value_215._fields[1])
                                                            if value_216 is None:
                                                                raise PortableFault(1, None)
                                                            value_217 = value_216.get()
                                                            value_218 = len(value_217.cells)
                                                            value_219 = int(value_218) & ((1 << 64) - 1)
                                                            value_220 = float(value_219)
                                                            value_221 = value_211 < value_220
                                                            value_222 = value_221
                                                        finally:
                                                            _roots.heap.poll()
                                                        if not value_222:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_223 = local_t2p_l7111_848ff13d99_207.get()
                                                                _roots.operands[-1].append(value_223)
                                                                if value_223 is None:
                                                                    raise PortableFault(1, None)
                                                                value_224 = value_223.get()
                                                                _roots.operands[-1].append(value_224)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_225 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(0.0, 0.0, 0.0)
                                                                                local_t2p_l7113_444fee84aa_225 = _roots.bind(_Cell(value_225))
                                                                            finally:
                                                                                _roots.heap.poll()
                                                                            value_227 = _roots.keep(local_t2p_l7113_444fee84aa_225)
                                                                            value_228 = _roots.keep(value_227)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_229 = _Vector([], 0)
                                                                                local_t2p_l7114_18273877da_229 = _roots.bind(_Cell(value_229))
                                                                            finally:
                                                                                _roots.heap.poll()
                                                                            value_231 = _roots.keep(local_t2p_l7114_18273877da_229)
                                                                            value_232 = _roots.keep(value_231)
                                                                        value_233 = _roots.keep(Type_t2p_rt_browser_presentation_ts_RuleText__79e3cc7d7d(value_228, "", False, False, False, value_232))
                                                                        local_t2p_l7115_890062c2b7_233 = _roots.bind(_Cell(value_233))
                                                                    value_235 = _roots.keep(local_t2p_l7115_890062c2b7_233)
                                                                    value_236 = _roots.keep(value_235)
                                                                value_237 = _roots.keep(value_224.capacity)
                                                                try:
                                                                    value_224.cells.append(_Cell(value_236))
                                                                    value_238 = _roots.keep(len(value_224.cells))
                                                                    value_224.capacity = value_237 if value_238 <= value_237 else max(value_238, max(1, value_237 * 2))
                                                                    if value_224.capacity != value_237:
                                                                        value_224.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_239 = local_t2p_l7112_a4d5508b91_209
                                                                value_240 = value_239 + 1.0
                                                                local_t2p_l7112_a4d5508b91_209 = value_240
                                                            finally:
                                                                _roots.heap.poll()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_209()
                                        with _roots.heap.statement_context:
                                            value_241 = local_t2p_l7094_4017ea7fe7_5.get()
                                            _roots.operands[-1].append(value_241)
                                            if value_241 is None:
                                                raise PortableFault(1, None)
                                            value_242 = value_241.get()
                                            _roots.operands[-1].append(value_242)
                                            if value_242 is None:
                                                raise PortableFault(1, None)
                                            value_243 = value_242.get()
                                            _roots.operands[-1].append(value_243)
                                            def value_244():
                                                nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7108_a5f0511182_181
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_245 = local_t2p_l7109_378186fc0b_200.get()
                                                        if value_245 is None:
                                                            raise PortableFault(1, None)
                                                        value_246 = value_245.get()
                                                        value_247 = (value_246._fields[1].get() if value_246._addressed & (1 << 1) else value_246._fields[1])
                                                        value_248 = local_t2p_l7109_378186fc0b_200.get()
                                                        if value_248 is None:
                                                            raise PortableFault(1, None)
                                                        value_249 = value_248.get()
                                                        value_250 = (value_249._fields[2].get() if value_249._addressed & (1 << 2) else value_249._fields[2])
                                                        if value_250 is None:
                                                            raise PortableFault(1, None)
                                                        value_251 = value_250.get()
                                                        value_252 = (value_251._fields[0].get() if value_251._addressed & (1 << 0) else value_251._fields[0])
                                                        value_253 = local_t2p_l7109_378186fc0b_200.get()
                                                        if value_253 is None:
                                                            raise PortableFault(1, None)
                                                        value_254 = value_253.get()
                                                        value_255 = (value_254._fields[2].get() if value_254._addressed & (1 << 2) else value_254._fields[2])
                                                        if value_255 is None:
                                                            raise PortableFault(1, None)
                                                        value_256 = value_255.get()
                                                        value_257 = (value_256._fields[1].get() if value_256._addressed & (1 << 1) else value_256._fields[1])
                                                        value_258 = local_t2p_l7111_848ff13d99_207.get()
                                                        value_259 = Type_t2p_rt_browser_presentation_ts_SheetFram_a251f510eb(value_247, value_252, value_257, value_258)
                                                        local_t2p_l7116_1dfa39886f_259 = _roots.bind(_Cell(value_259))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_261 = _roots.keep(local_t2p_l7116_1dfa39886f_259)
                                                    value_262 = _roots.keep(value_261)
                                                return value_262
                                            value_263 = _roots.keep(value_244())
                                            value_264 = _roots.keep(value_243.capacity)
                                            try:
                                                value_243.cells.append(_Cell(value_263))
                                                value_265 = _roots.keep(len(value_243.cells))
                                                value_243.capacity = value_264 if value_265 <= value_264 else max(value_265, max(1, value_264 * 2))
                                                if value_243.capacity != value_264:
                                                    value_243.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_266 = local_t2p_l7108_a5f0511182_181
                                        value_267 = value_266 + 1.0
                                        local_t2p_l7108_a5f0511182_181 = value_267
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7117_a0e4c9cb9a_267 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_269 = local_t2p_l7117_a0e4c9cb9a_267
                            value_270 = local_t2p_l7094_4017ea7fe7_5.get()
                            if value_270 is None:
                                raise PortableFault(1, None)
                            value_271 = value_270.get()
                            if value_271 is None:
                                raise PortableFault(1, None)
                            value_272 = value_271.get()
                            value_273 = len(value_272.cells)
                            value_274 = int(value_273) & ((1 << 64) - 1)
                            value_275 = float(value_274)
                            value_276 = value_269 < value_275
                            value_277 = value_276
                        finally:
                            _roots.heap.poll()
                        if not value_277:
                            break
                        try:
                            try:
                                value_278 = None
                                try:
                                    value_280 = local_t2p_l7094_4017ea7fe7_5.get()
                                    if value_280 is None:
                                        raise PortableFault(1, None)
                                    value_281 = value_280.get()
                                    if value_281 is None:
                                        raise PortableFault(1, None)
                                    value_282 = value_281.get()
                                    value_283 = local_t2p_l7117_a0e4c9cb9a_267
                                    value_284 = value_283
                                    if math.isnan(value_284):
                                        value_284 = 0
                                    elif math.isinf(value_284):
                                        value_284 = ((1 << 64) - 1) if value_284 > 0 else 0
                                    else:
                                        value_284 = int(value_284)
                                    value_285 = int(value_284) & ((1 << 64) - 1)
                                    if value_285 < 0 or value_285 >= len(value_282.cells):
                                        raise PortableFault(1, None)
                                    value_286 = value_282.cells[value_285].get()
                                    if value_286 is None:
                                        raise PortableFault(1, None)
                                    value_287 = value_286.get()
                                    value_279 = value_287
                                except PortableFault as value_288:
                                    value_278 = value_288
                                    value_279 = None
                                value_289 = local_t2p_l7089_c4bf11a821_0.get()
                                if value_289 is None:
                                    raise PortableFault(1, None)
                                value_290 = value_289.get()
                                value_291 = (value_290._fields[12].get() if value_290._addressed & (1 << 12) else value_290._fields[12])
                                if value_291 is None:
                                    raise PortableFault(1, None)
                                value_292 = value_291.get()
                                value_293 = local_t2p_l7117_a0e4c9cb9a_267
                                value_294 = value_293
                                if math.isnan(value_294):
                                    value_294 = 0
                                elif math.isinf(value_294):
                                    value_294 = ((1 << 64) - 1) if value_294 > 0 else 0
                                else:
                                    value_294 = int(value_294)
                                value_295 = int(value_294) & ((1 << 64) - 1)
                                if value_295 < 0 or value_295 >= len(value_292.cells):
                                    raise PortableFault(1, None)
                                value_296 = value_292.cells[value_295].get()
                                if value_296 is None:
                                    raise PortableFault(1, None)
                                value_297 = value_296.get()
                                value_298 = (value_297._fields[2].get() if value_297._addressed & (1 << 2) else value_297._fields[2])
                                if value_298 is None:
                                    raise PortableFault(1, None)
                                value_299 = value_298.get()
                                value_300 = (value_299._fields[0].get() if value_299._addressed & (1 << 0) else value_299._fields[0])
                                if value_278 is not None:
                                    raise value_278
                                value_279._cell(1).value = value_300
                            finally:
                                _roots.heap.poll()
                            try:
                                value_301 = None
                                try:
                                    value_303 = local_t2p_l7094_4017ea7fe7_5.get()
                                    if value_303 is None:
                                        raise PortableFault(1, None)
                                    value_304 = value_303.get()
                                    if value_304 is None:
                                        raise PortableFault(1, None)
                                    value_305 = value_304.get()
                                    value_306 = local_t2p_l7117_a0e4c9cb9a_267
                                    value_307 = value_306
                                    if math.isnan(value_307):
                                        value_307 = 0
                                    elif math.isinf(value_307):
                                        value_307 = ((1 << 64) - 1) if value_307 > 0 else 0
                                    else:
                                        value_307 = int(value_307)
                                    value_308 = int(value_307) & ((1 << 64) - 1)
                                    if value_308 < 0 or value_308 >= len(value_305.cells):
                                        raise PortableFault(1, None)
                                    value_309 = value_305.cells[value_308].get()
                                    if value_309 is None:
                                        raise PortableFault(1, None)
                                    value_310 = value_309.get()
                                    value_302 = value_310
                                except PortableFault as value_311:
                                    value_301 = value_311
                                    value_302 = None
                                value_312 = local_t2p_l7089_c4bf11a821_0.get()
                                if value_312 is None:
                                    raise PortableFault(1, None)
                                value_313 = value_312.get()
                                value_314 = (value_313._fields[12].get() if value_313._addressed & (1 << 12) else value_313._fields[12])
                                if value_314 is None:
                                    raise PortableFault(1, None)
                                value_315 = value_314.get()
                                value_316 = local_t2p_l7117_a0e4c9cb9a_267
                                value_317 = value_316
                                if math.isnan(value_317):
                                    value_317 = 0
                                elif math.isinf(value_317):
                                    value_317 = ((1 << 64) - 1) if value_317 > 0 else 0
                                else:
                                    value_317 = int(value_317)
                                value_318 = int(value_317) & ((1 << 64) - 1)
                                if value_318 < 0 or value_318 >= len(value_315.cells):
                                    raise PortableFault(1, None)
                                value_319 = value_315.cells[value_318].get()
                                if value_319 is None:
                                    raise PortableFault(1, None)
                                value_320 = value_319.get()
                                value_321 = (value_320._fields[2].get() if value_320._addressed & (1 << 2) else value_320._fields[2])
                                if value_321 is None:
                                    raise PortableFault(1, None)
                                value_322 = value_321.get()
                                value_323 = (value_322._fields[1].get() if value_322._addressed & (1 << 1) else value_322._fields[1])
                                if value_301 is not None:
                                    raise value_301
                                value_302._cell(2).value = value_323
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_324 = local_t2p_l7117_a0e4c9cb9a_267
                                value_325 = value_324 + 1.0
                                local_t2p_l7117_a0e4c9cb9a_267 = value_325
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_326 = local_t2p_l7102_27c628d871_72
                if value_326:
                    with _roots.heap.statement_context:
                        value_327 = local_t2p_l7093_062dc24d80_4.get()
                        _roots.operands[-1].append(value_327)
                        with _roots.heap.scope_context:
                            try:
                                value_328 = _Vector([], 0)
                                local_t2p_l7118_636b69c97b_328 = _roots.bind(_Cell(value_328))
                            finally:
                                _roots.heap.poll()
                            value_330 = _roots.keep(local_t2p_l7118_636b69c97b_328)
                            value_331 = _roots.keep(value_330)
                        if value_327 is None:
                            raise PortableFault(1, None)
                        value_327.value = value_331
                else:
                    pass
            try:
                local_t2p_l7119_79fa7df389_331 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_333 = state.global_t2p_rt_browser_presentation_ts_title_889_8d1c54ca53.get()
                value_334 = _Cell(value_333)
                _roots.operands[-1].append(value_334)
                value_335 = fn_t2p_rt_browser_presentation_ts_quoted_26_0600aeee16(state, value_334)
                value_336 = "{\"schema\":\"t2-browser-presentation-v1\",\"title\":" + value_335
                value_337 = value_336 + ",\"width\":"
                with _roots.heap.scope_context:
                    try:
                        value_338 = state.global_t2p_rt_browser_presentation_ts_width_868_463a3dd5a7.get()
                        local_t2p_l7120_64bbfde737_338 = value_338
                    finally:
                        _roots.heap.poll()
                    value_340 = local_t2p_l7120_64bbfde737_338
                    value_341 = value_340 == 0.0
                    if value_341:
                        value_342 = "0"
                    else:
                        value_343 = local_t2p_l7120_64bbfde737_338
                        value_344 = _roots.keep(_t2p_float_text(value_343, 64, "Decimal"))
                        value_342 = value_344
                    value_345 = _roots.keep(value_342)
                value_346 = value_337 + value_345
                value_347 = value_346 + ",\"height\":"
                with _roots.heap.scope_context:
                    try:
                        value_348 = state.global_t2p_rt_browser_presentation_ts_height_87_b20c98cd43.get()
                        local_t2p_l7121_38af7748f8_348 = value_348
                    finally:
                        _roots.heap.poll()
                    value_350 = local_t2p_l7121_38af7748f8_348
                    value_351 = value_350 == 0.0
                    if value_351:
                        value_352 = "0"
                    else:
                        value_353 = local_t2p_l7121_38af7748f8_348
                        value_354 = _roots.keep(_t2p_float_text(value_353, 64, "Decimal"))
                        value_352 = value_354
                    value_355 = _roots.keep(value_352)
                value_356 = value_347 + value_355
                value_357 = value_356 + ",\"nodes\":["
                local_t2p_l7122_31516f33cc_357 = value_357
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7123_4a16e8de32_358 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_360 = local_t2p_l7123_4a16e8de32_358
                            value_361 = local_t2p_l7090_dc1d86bc79_1.get()
                            if value_361 is None:
                                raise PortableFault(1, None)
                            value_362 = value_361.get()
                            value_363 = (value_362._fields[0].get() if value_362._addressed & (1 << 0) else value_362._fields[0])
                            if value_363 is None:
                                raise PortableFault(1, None)
                            value_364 = value_363.get()
                            value_365 = len(value_364.cells)
                            value_366 = int(value_365) & ((1 << 64) - 1)
                            value_367 = float(value_366)
                            value_368 = value_360 < value_367
                            value_369 = value_368
                        finally:
                            _roots.heap.poll()
                        if not value_369:
                            break
                        try:
                            try:
                                value_370 = local_t2p_l7123_4a16e8de32_358
                                value_371 = local_t2p_l7093_062dc24d80_4.get()
                                if value_371 is None:
                                    raise PortableFault(1, None)
                                value_372 = value_371.get()
                                if value_372 is None:
                                    raise PortableFault(1, None)
                                value_373 = value_372.get()
                                value_374 = len(value_373.cells)
                                value_375 = int(value_374) & ((1 << 64) - 1)
                                value_376 = float(value_375)
                                value_377 = value_370 >= value_376
                                local_t2p_l7124_9f20be127c_377 = value_377
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_379 = local_t2p_l7124_9f20be127c_377
                                value_380 = _roots.keep(not (value_379))
                                if value_380:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_381 = local_t2p_l7093_062dc24d80_4.get()
                                            if value_381 is None:
                                                raise PortableFault(1, None)
                                            value_382 = value_381.get()
                                            if value_382 is None:
                                                raise PortableFault(1, None)
                                            value_383 = value_382.get()
                                            value_384 = local_t2p_l7123_4a16e8de32_358
                                            value_385 = value_384
                                            if math.isnan(value_385):
                                                value_385 = 0
                                            elif math.isinf(value_385):
                                                value_385 = ((1 << 64) - 1) if value_385 > 0 else 0
                                            else:
                                                value_385 = int(value_385)
                                            value_386 = int(value_385) & ((1 << 64) - 1)
                                            if value_386 < 0 or value_386 >= len(value_383.cells):
                                                raise PortableFault(1, None)
                                            value_387 = value_383.cells[value_386].get()
                                            local_t2p_l7125_759f156c21_387 = _roots.bind(_Cell(value_387))
                                        finally:
                                            _roots.heap.poll()
                                        try:
                                            value_389 = local_t2p_l7090_dc1d86bc79_1.get()
                                            if value_389 is None:
                                                raise PortableFault(1, None)
                                            value_390 = value_389.get()
                                            value_391 = (value_390._fields[0].get() if value_390._addressed & (1 << 0) else value_390._fields[0])
                                            if value_391 is None:
                                                raise PortableFault(1, None)
                                            value_392 = value_391.get()
                                            value_393 = local_t2p_l7123_4a16e8de32_358
                                            value_394 = value_393
                                            if math.isnan(value_394):
                                                value_394 = 0
                                            elif math.isinf(value_394):
                                                value_394 = ((1 << 64) - 1) if value_394 > 0 else 0
                                            else:
                                                value_394 = int(value_394)
                                            value_395 = int(value_394) & ((1 << 64) - 1)
                                            if value_395 < 0 or value_395 >= len(value_392.cells):
                                                raise PortableFault(1, None)
                                            value_396 = value_392.cells[value_395].get()
                                            if value_396 is None:
                                                raise PortableFault(1, None)
                                            value_397 = value_396.get()
                                            value_398 = (value_397._fields[7].get() if value_397._addressed & (1 << 7) else value_397._fields[7])
                                            value_399 = local_t2p_l7125_759f156c21_387.get()
                                            if value_399 is None:
                                                raise PortableFault(1, None)
                                            value_400 = value_399.get()
                                            value_401 = (value_400._fields[0].get() if value_400._addressed & (1 << 0) else value_400._fields[0])
                                            value_402 = value_398 > value_401
                                            local_t2p_l7124_9f20be127c_377 = value_402
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            def value_403():
                                                nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7119_79fa7df389_331, local_t2p_l7122_31516f33cc_357, local_t2p_l7123_4a16e8de32_358, local_t2p_l7124_9f20be127c_377
                                                try:
                                                    local_t2p_l7126_2416c2cc89_403 = 0.0
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_405 = local_t2p_l7124_9f20be127c_377
                                                            value_406 = not (value_405)
                                                            value_407 = value_406
                                                            if value_406:
                                                                value_408 = local_t2p_l7126_2416c2cc89_403
                                                                value_409 = local_t2p_l7125_759f156c21_387.get()
                                                                if value_409 is None:
                                                                    raise PortableFault(1, None)
                                                                value_410 = value_409.get()
                                                                value_411 = (value_410._fields[1].get() if value_410._addressed & (1 << 1) else value_410._fields[1])
                                                                if value_411 is None:
                                                                    raise PortableFault(1, None)
                                                                value_412 = value_411.get()
                                                                value_413 = (value_412._fields[1].get() if value_412._addressed & (1 << 1) else value_412._fields[1])
                                                                if value_413 is None:
                                                                    raise PortableFault(1, None)
                                                                value_414 = value_413.get()
                                                                value_415 = len(value_414.cells)
                                                                value_416 = int(value_415) & ((1 << 64) - 1)
                                                                value_417 = float(value_416)
                                                                value_418 = value_408 < value_417
                                                                value_407 = value_418
                                                            value_419 = value_407
                                                        finally:
                                                            _roots.heap.poll()
                                                        if not value_419:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_420 = local_t2p_l7125_759f156c21_387.get()
                                                                    if value_420 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_421 = value_420.get()
                                                                    value_422 = (value_421._fields[1].get() if value_421._addressed & (1 << 1) else value_421._fields[1])
                                                                    if value_422 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_423 = value_422.get()
                                                                    value_424 = (value_423._fields[1].get() if value_423._addressed & (1 << 1) else value_423._fields[1])
                                                                    if value_424 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_425 = value_424.get()
                                                                    value_426 = local_t2p_l7126_2416c2cc89_403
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
                                                                    local_t2p_l7127_cfdbdd42f9_429 = _roots.bind(_Cell(value_429))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    value_431 = local_t2p_l7090_dc1d86bc79_1.get()
                                                                    _roots.operands[-1].append(value_431)
                                                                    if value_431 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_432 = value_431.get()
                                                                    _roots.operands[-1].append(value_432)
                                                                    value_433 = (value_432._fields[0].get() if value_432._addressed & (1 << 0) else value_432._fields[0])
                                                                    _roots.operands[-1].append(value_433)
                                                                    if value_433 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_434 = value_433.get()
                                                                    _roots.operands[-1].append(value_434)
                                                                    value_435 = local_t2p_l7127_cfdbdd42f9_429.get()
                                                                    _roots.operands[-1].append(value_435)
                                                                    if value_435 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_436 = value_435.get()
                                                                    _roots.operands[-1].append(value_436)
                                                                    value_437 = (value_436._fields[0].get() if value_436._addressed & (1 << 0) else value_436._fields[0])
                                                                    value_438 = _roots.keep(value_437)
                                                                    if math.isnan(value_438):
                                                                        value_438 = 0
                                                                    elif math.isinf(value_438):
                                                                        value_438 = ((1 << 64) - 1) if value_438 > 0 else 0
                                                                    else:
                                                                        value_438 = int(value_438)
                                                                    value_439 = int(value_438) & ((1 << 64) - 1)
                                                                    if value_439 < 0 or value_439 >= len(value_434.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_440 = value_434.cells[value_439].get()
                                                                    _roots.operands[-1].append(value_440)
                                                                    if value_440 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_441 = value_440.get()
                                                                    _roots.operands[-1].append(value_441)
                                                                    value_442 = (value_441._fields[7].get() if value_441._addressed & (1 << 7) else value_441._fields[7])
                                                                    value_443 = local_t2p_l7125_759f156c21_387.get()
                                                                    _roots.operands[-1].append(value_443)
                                                                    if value_443 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_444 = value_443.get()
                                                                    _roots.operands[-1].append(value_444)
                                                                    value_445 = (value_444._fields[0].get() if value_444._addressed & (1 << 0) else value_444._fields[0])
                                                                    value_446 = value_442 > value_445
                                                                    value_447 = value_446
                                                                    if value_446:
                                                                        value_448 = local_t2p_l7090_dc1d86bc79_1.get()
                                                                        _roots.operands[-1].append(value_448)
                                                                        value_449 = _Cell(value_448)
                                                                        _roots.operands[-1].append(value_449)
                                                                        value_450 = local_t2p_l7127_cfdbdd42f9_429.get()
                                                                        _roots.operands[-1].append(value_450)
                                                                        if value_450 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_451 = value_450.get()
                                                                        _roots.operands[-1].append(value_451)
                                                                        value_452 = (value_451._fields[0].get() if value_451._addressed & (1 << 0) else value_451._fields[0])
                                                                        value_453 = _Cell(value_452)
                                                                        _roots.operands[-1].append(value_453)
                                                                        value_454 = local_t2p_l7127_cfdbdd42f9_429.get()
                                                                        _roots.operands[-1].append(value_454)
                                                                        if value_454 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_455 = value_454.get()
                                                                        _roots.operands[-1].append(value_455)
                                                                        value_456 = (value_455._fields[1].get() if value_455._addressed & (1 << 1) else value_455._fields[1])
                                                                        value_457 = _Cell(value_456)
                                                                        _roots.operands[-1].append(value_457)
                                                                        value_458 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_5247018a4a(state, value_449, value_453, value_457)
                                                                        value_459 = local_t2p_l7127_cfdbdd42f9_429.get()
                                                                        _roots.operands[-1].append(value_459)
                                                                        if value_459 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_460 = value_459.get()
                                                                        _roots.operands[-1].append(value_460)
                                                                        value_461 = (value_460._fields[2].get() if value_460._addressed & (1 << 2) else value_460._fields[2])
                                                                        value_462 = value_458 != value_461
                                                                        value_447 = value_462
                                                                    if value_447:
                                                                        try:
                                                                            local_t2p_l7124_9f20be127c_377 = True
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                    else:
                                                                        pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_463 = local_t2p_l7126_2416c2cc89_403
                                                                value_464 = value_463 + 1.0
                                                                local_t2p_l7126_2416c2cc89_403 = value_464
                                                            finally:
                                                                _roots.heap.poll()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_403()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_465 = local_t2p_l7124_9f20be127c_377
                                if value_465:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_466 = local_t2p_l7123_4a16e8de32_358
                                            local_t2p_l7128_18e3346238_466 = value_466
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            def value_468():
                                                nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7119_79fa7df389_331, local_t2p_l7122_31516f33cc_357, local_t2p_l7123_4a16e8de32_358, local_t2p_l7124_9f20be127c_377, local_t2p_l7128_18e3346238_466
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_469 = local_t2p_l7128_18e3346238_466
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_470 = _Vector([], 0)
                                                                local_t2p_l7129_7b562e78c6_470 = _roots.bind(_Cell(value_470))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_472 = _roots.keep(local_t2p_l7129_7b562e78c6_470)
                                                            value_473 = _roots.keep(value_472)
                                                        value_474 = _roots.keep(unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorReads_a92d504744(value_469, value_473))
                                                        local_t2p_l7130_49ca8705f0_474 = _roots.bind(_Cell(value_474))
                                                    value_476 = _roots.keep(local_t2p_l7130_49ca8705f0_474)
                                                    value_477 = _roots.keep(value_476)
                                                return value_477
                                            value_478 = _roots.keep(value_468())
                                            local_t2p_l7131_5041ce7323_478 = _roots.bind(_Cell(value_478))
                                        with _roots.heap.statement_context:
                                            value_480 = local_t2p_l7131_5041ce7323_478.get()
                                            _roots.operands[-1].append(value_480)
                                            value_481 = _Cell(value_480)
                                            _roots.operands[-1].append(value_481)
                                            value_482 = local_t2p_l7089_c4bf11a821_0.get()
                                            _roots.operands[-1].append(value_482)
                                            value_483 = _Cell(value_482)
                                            _roots.operands[-1].append(value_483)
                                            value_484 = local_t2p_l7094_4017ea7fe7_5.get()
                                            _roots.operands[-1].append(value_484)
                                            value_485 = _Cell(value_484)
                                            _roots.operands[-1].append(value_485)
                                            value_486 = local_t2p_l7101_388cd65f61_30.get()
                                            _roots.operands[-1].append(value_486)
                                            value_487 = _Cell(value_486)
                                            _roots.operands[-1].append(value_487)
                                            value_488 = local_t2p_l7128_18e3346238_466
                                            value_489 = _Cell(value_488)
                                            _roots.operands[-1].append(value_489)
                                            def value_490(capture0, capture1, capture2, capture3):
                                                def invoke():
                                                    return fn_t2p_rt_browser_presentation_ts_t2p_stati_233fa7e0de(state, capture0, capture1, capture2, capture3)
                                                def clone():
                                                    value_491 = capture0.get()
                                                    value_492 = _Cell(value_491)
                                                    value_493 = capture1.get()
                                                    value_494 = _Cell(value_493)
                                                    value_495 = capture2.get()
                                                    value_496 = _Cell(value_495)
                                                    value_497 = capture3.get()
                                                    value_498 = _Cell(value_497)
                                                    return value_490(value_492, value_494, value_496, value_498)
                                                return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_233fa7e0de, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_233fa7e0de), (state, capture0, capture1, capture2, capture3,))
                                            value_499 = _roots.keep(value_490(value_483, value_485, value_487, value_489))
                                            value_500 = _Cell(value_499)
                                            _roots.operands[-1].append(value_500)
                                            value_501 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWithSelectorR_e9258ff9f3(state, value_481, value_500)
                                            local_t2p_l7132_a775118c67_501 = value_501
                                        with _roots.heap.statement_context:
                                            def value_503():
                                                nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7119_79fa7df389_331, local_t2p_l7122_31516f33cc_357, local_t2p_l7123_4a16e8de32_358, local_t2p_l7124_9f20be127c_377, local_t2p_l7128_18e3346238_466, local_t2p_l7132_a775118c67_501
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_504 = local_t2p_l7090_dc1d86bc79_1.get()
                                                        if value_504 is None:
                                                            raise PortableFault(1, None)
                                                        value_505 = value_504.get()
                                                        value_506 = (value_505._fields[3].get() if value_505._addressed & (1 << 3) else value_505._fields[3])
                                                        value_507 = local_t2p_l7131_5041ce7323_478.get()
                                                        value_508 = local_t2p_l7132_a775118c67_501
                                                        value_509 = Type_t2p_rt_browser_presentation_ts_NodeFrame_4bfdcd3de1(value_506, value_507, value_508)
                                                        local_t2p_l7133_8dfd97db4b_509 = _roots.bind(_Cell(value_509))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_511 = _roots.keep(local_t2p_l7133_8dfd97db4b_509)
                                                    value_512 = _roots.keep(value_511)
                                                return value_512
                                            value_513 = _roots.keep(value_503())
                                            local_t2p_l7134_217926ea04_513 = _roots.bind(_Cell(value_513))
                                        with _roots.heap.statement_context:
                                            value_515 = local_t2p_l7123_4a16e8de32_358
                                            value_516 = local_t2p_l7093_062dc24d80_4.get()
                                            _roots.operands[-1].append(value_516)
                                            if value_516 is None:
                                                raise PortableFault(1, None)
                                            value_517 = value_516.get()
                                            _roots.operands[-1].append(value_517)
                                            if value_517 is None:
                                                raise PortableFault(1, None)
                                            value_518 = value_517.get()
                                            _roots.operands[-1].append(value_518)
                                            value_519 = _roots.keep(len(value_518.cells))
                                            value_520 = int(value_519) & ((1 << 64) - 1)
                                            value_521 = float(value_520)
                                            value_522 = value_515 == value_521
                                            if value_522:
                                                def value_523():
                                                    nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7119_79fa7df389_331, local_t2p_l7122_31516f33cc_357, local_t2p_l7123_4a16e8de32_358, local_t2p_l7124_9f20be127c_377, local_t2p_l7128_18e3346238_466, local_t2p_l7132_a775118c67_501
                                                    with _roots.heap.statement_context:
                                                        value_524 = local_t2p_l7093_062dc24d80_4.get()
                                                        _roots.operands[-1].append(value_524)
                                                        if value_524 is None:
                                                            raise PortableFault(1, None)
                                                        value_525 = value_524.get()
                                                        _roots.operands[-1].append(value_525)
                                                        if value_525 is None:
                                                            raise PortableFault(1, None)
                                                        value_526 = value_525.get()
                                                        _roots.operands[-1].append(value_526)
                                                        value_527 = local_t2p_l7134_217926ea04_513.get()
                                                        _roots.operands[-1].append(value_527)
                                                        value_528 = _roots.keep(value_526.capacity)
                                                        try:
                                                            value_526.cells.append(_Cell(value_527))
                                                            value_529 = _roots.keep(len(value_526.cells))
                                                            value_526.capacity = value_528 if value_529 <= value_528 else max(value_529, max(1, value_528 * 2))
                                                            if value_526.capacity != value_528:
                                                                value_526.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_523()
                                            else:
                                                def value_530():
                                                    nonlocal local_t2p_l7099_80cd15b541_22, local_t2p_l7102_27c628d871_72, local_t2p_l7103_b4ea0d9b42_97, local_t2p_l7119_79fa7df389_331, local_t2p_l7122_31516f33cc_357, local_t2p_l7123_4a16e8de32_358, local_t2p_l7124_9f20be127c_377, local_t2p_l7128_18e3346238_466, local_t2p_l7132_a775118c67_501
                                                    try:
                                                        value_531 = None
                                                        try:
                                                            value_533 = local_t2p_l7093_062dc24d80_4.get()
                                                            if value_533 is None:
                                                                raise PortableFault(1, None)
                                                            value_534 = value_533.get()
                                                            if value_534 is None:
                                                                raise PortableFault(1, None)
                                                            value_535 = value_534.get()
                                                            value_532 = value_535
                                                        except PortableFault as value_536:
                                                            value_531 = value_536
                                                            value_532 = None
                                                        value_537 = local_t2p_l7123_4a16e8de32_358
                                                        value_538 = value_537
                                                        if math.isnan(value_538):
                                                            value_538 = 0
                                                        elif math.isinf(value_538):
                                                            value_538 = ((1 << 64) - 1) if value_538 > 0 else 0
                                                        else:
                                                            value_538 = int(value_538)
                                                        value_539 = int(value_538) & ((1 << 64) - 1)
                                                        value_540 = local_t2p_l7134_217926ea04_513.get()
                                                        if value_531 is not None:
                                                            raise value_531
                                                        if value_539 < 0 or value_539 >= len(value_532.cells):
                                                            raise PortableFault(1, None)
                                                        value_532.cells[value_539].value = value_540
                                                    finally:
                                                        _roots.heap.poll()
                                                value_530()
                                        try:
                                            value_541 = local_t2p_l7119_79fa7df389_331
                                            value_542 = value_541 + 1.0
                                            local_t2p_l7119_79fa7df389_331 = value_542
                                        finally:
                                            _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_543 = local_t2p_l7123_4a16e8de32_358
                                value_544 = value_543 != 0.0
                                if value_544:
                                    try:
                                        value_545 = local_t2p_l7122_31516f33cc_357
                                        value_546 = value_545 + ","
                                        local_t2p_l7122_31516f33cc_357 = value_546
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            try:
                                value_547 = local_t2p_l7122_31516f33cc_357
                                value_548 = local_t2p_l7093_062dc24d80_4.get()
                                if value_548 is None:
                                    raise PortableFault(1, None)
                                value_549 = value_548.get()
                                if value_549 is None:
                                    raise PortableFault(1, None)
                                value_550 = value_549.get()
                                value_551 = local_t2p_l7123_4a16e8de32_358
                                value_552 = value_551
                                if math.isnan(value_552):
                                    value_552 = 0
                                elif math.isinf(value_552):
                                    value_552 = ((1 << 64) - 1) if value_552 > 0 else 0
                                else:
                                    value_552 = int(value_552)
                                value_553 = int(value_552) & ((1 << 64) - 1)
                                if value_553 < 0 or value_553 >= len(value_550.cells):
                                    raise PortableFault(1, None)
                                value_554 = value_550.cells[value_553].get()
                                if value_554 is None:
                                    raise PortableFault(1, None)
                                value_555 = value_554.get()
                                value_556 = (value_555._fields[2].get() if value_555._addressed & (1 << 2) else value_555._fields[2])
                                value_557 = value_547 + value_556
                                local_t2p_l7122_31516f33cc_357 = value_557
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_558 = local_t2p_l7123_4a16e8de32_358
                                value_559 = value_558 + 1.0
                                local_t2p_l7123_4a16e8de32_358 = value_559
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_560 = local_t2p_l7095_908c5921b0_6.get()
                _roots.operands[-1].append(value_560)
                value_561 = local_t2p_l7090_dc1d86bc79_1.get()
                _roots.operands[-1].append(value_561)
                if value_561 is None:
                    raise PortableFault(1, None)
                value_562 = value_561.get()
                _roots.operands[-1].append(value_562)
                value_563 = (value_562._fields[4].get() if value_562._addressed & (1 << 4) else value_562._fields[4])
                if value_560 is None:
                    raise PortableFault(1, None)
                value_560.value = value_563
            with _roots.heap.statement_context:
                value_564 = local_t2p_l7096_753c1dbaf3_7.get()
                _roots.operands[-1].append(value_564)
                value_565 = local_t2p_l7099_80cd15b541_22
                if value_564 is None:
                    raise PortableFault(1, None)
                value_564.value = value_565
            with _roots.heap.statement_context:
                value_566 = local_t2p_l7097_a15ae886d2_8.get()
                _roots.operands[-1].append(value_566)
                value_567 = state.global_t2p_rt_browser_presentation_ts_width_868_463a3dd5a7.get()
                if value_566 is None:
                    raise PortableFault(1, None)
                value_566.value = value_567
            with _roots.heap.statement_context:
                value_568 = local_t2p_l7098_55c3d76733_9.get()
                _roots.operands[-1].append(value_568)
                value_569 = state.global_t2p_rt_browser_presentation_ts_height_87_b20c98cd43.get()
                if value_568 is None:
                    raise PortableFault(1, None)
                value_568.value = value_569
            with _roots.heap.statement_context:
                value_570 = local_t2p_l7092_bf8075068c_3.get()
                _roots.operands[-1].append(value_570)
                if value_570 is None:
                    raise PortableFault(1, None)
                value_571 = value_570.get()
                _roots.operands[-1].append(value_571)
                value_572 = (value_571._fields[1].get() if value_571._addressed & (1 << 1) else value_571._fields[1])
                value_573 = value_572 == "1"
                if value_573:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_574 = local_t2p_l7119_79fa7df389_331
                                local_t2p_l7135_58a40f94b0_574 = value_574
                            finally:
                                _roots.heap.poll()
                            value_576 = local_t2p_l7135_58a40f94b0_574
                            value_577 = value_576 == 0.0
                            if value_577:
                                value_578 = "0"
                            else:
                                value_579 = local_t2p_l7135_58a40f94b0_574
                                value_580 = _roots.keep(_t2p_float_text(value_579, 64, "Decimal"))
                                value_578 = value_580
                            value_581 = _roots.keep(value_578)
                        value_582 = "T2_BROWSER_RECOMPUTED " + value_581
                        value_583 = value_582 + "/"
                        with _roots.heap.scope_context:
                            try:
                                value_584 = local_t2p_l7090_dc1d86bc79_1.get()
                                if value_584 is None:
                                    raise PortableFault(1, None)
                                value_585 = value_584.get()
                                value_586 = (value_585._fields[0].get() if value_585._addressed & (1 << 0) else value_585._fields[0])
                                if value_586 is None:
                                    raise PortableFault(1, None)
                                value_587 = value_586.get()
                                value_588 = len(value_587.cells)
                                value_589 = int(value_588) & ((1 << 64) - 1)
                                value_590 = float(value_589)
                                local_t2p_l7136_d2aa2beaf6_590 = value_590
                            finally:
                                _roots.heap.poll()
                            value_592 = local_t2p_l7136_d2aa2beaf6_590
                            value_593 = value_592 == 0.0
                            if value_593:
                                value_594 = "0"
                            else:
                                value_595 = local_t2p_l7136_d2aa2beaf6_590
                                value_596 = _roots.keep(_t2p_float_text(value_595, 64, "Decimal"))
                                value_594 = value_596
                            value_597 = _roots.keep(value_594)
                        value_598 = value_583 + value_597
                        value_599 = _roots.keep(value_598)
                        sys.stdout.write(" ".join([value_599]) + "\n")
                else:
                    pass
            with _roots.heap.statement_context:
                value_600 = local_t2p_l7090_dc1d86bc79_1.get()
                _roots.operands[-1].append(value_600)
                if value_600 is None:
                    raise PortableFault(1, None)
                value_601 = value_600.get()
                _roots.operands[-1].append(value_601)
                value_602 = (value_601._fields[2].get() if value_601._addressed & (1 << 2) else value_601._fields[2])
                _roots.operands[-1].append(value_602)
                value_603 = _storage._copy_37f69ecb266d05(value_602, False)
                _roots.operands[-1].append(value_603)
                value_604 = _Cell(value_603)
                _roots.operands[-1].append(value_604)
                value_605 = _Cell("images")
                _roots.operands[-1].append(value_605)
                value_606 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_604, value_605)
                _roots.operands[-1].append(value_606)
                local_t2p_l7137_e72ec5f4c4_606 = _roots.bind(_Cell(value_606))
            with _roots.heap.statement_context:
                value_608 = _Cell("TAGC_FRAME_IMAGE_REFS")
                _roots.operands[-1].append(value_608)
                value_609 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_608)
                _roots.operands[-1].append(value_609)
                local_t2p_l7138_8732e0b34f_609 = _roots.bind(_Cell(value_609))
            with _roots.heap.statement_context:
                value_611 = local_t2p_l7138_8732e0b34f_609.get()
                _roots.operands[-1].append(value_611)
                if value_611 is None:
                    raise PortableFault(1, None)
                value_612 = value_611.get()
                _roots.operands[-1].append(value_612)
                value_613 = (value_612._fields[0].get() if value_612._addressed & (1 << 0) else value_612._fields[0])
                value_614 = value_613
                if value_613:
                    value_615 = local_t2p_l7138_8732e0b34f_609.get()
                    _roots.operands[-1].append(value_615)
                    if value_615 is None:
                        raise PortableFault(1, None)
                    value_616 = value_615.get()
                    _roots.operands[-1].append(value_616)
                    value_617 = (value_616._fields[1].get() if value_616._addressed & (1 << 1) else value_616._fields[1])
                    value_618 = value_617 == "1"
                    value_614 = value_618
                if value_614:
                    with _roots.heap.statement_context:
                        value_619 = local_t2p_l7122_31516f33cc_357
                        value_620 = local_t2p_l7137_e72ec5f4c4_606.get()
                        _roots.operands[-1].append(value_620)
                        value_621 = _storage._copy_37f69ecb266d05(value_620, False)
                        _roots.operands[-1].append(value_621)
                        value_622 = _Cell(value_621)
                        _roots.operands[-1].append(value_622)
                        value_623 = fn_t2p_rt_browser_presentation_ts_imageRefe_b74f8bbe50(state, value_622)
                        value_624 = "],\"image_refs\":" + value_623
                        value_625 = value_619 + value_624
                        local_t2p_l7122_31516f33cc_357 = value_625
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_626 = local_t2p_l7137_e72ec5f4c4_606.get()
                            _roots.operands[-1].append(value_626)
                            value_627 = _storage._copy_37f69ecb266d05(value_626, False)
                            _roots.operands[-1].append(value_627)
                            value_628 = _Cell(value_627)
                            _roots.operands[-1].append(value_628)
                            value_629 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_629)
                            value_630 = _Cell(value_629)
                            _roots.operands[-1].append(value_630)
                            value_631 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_631)
                            value_632 = _Cell(value_631)
                            _roots.operands[-1].append(value_632)
                            value_633 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8(state, value_628, value_630, value_632)
                            _roots.operands[-1].append(value_633)
                            local_t2p_l7139_9dede0aacb_633 = _roots.bind(_Cell(value_633))
                        with _roots.heap.statement_context:
                            value_635 = local_t2p_l7139_9dede0aacb_633.get()
                            _roots.operands[-1].append(value_635)
                            value_636 = _storage._read_tag_37f69ecb266d05(value_635, _roots.operands[-1])
                            value_637 = value_636 != 4
                            if value_637:
                                with _roots.heap.statement_context:
                                    value_638 = _Cell("t2p: document image catalog did not serialize")
                                    _roots.operands[-1].append(value_638)
                                    value_639 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_638)
                                    _roots.operands[-1].append(value_639)
                                try:
                                    return None
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                        try:
                            value_640 = local_t2p_l7122_31516f33cc_357
                            value_641 = local_t2p_l7139_9dede0aacb_633.get()
                            if value_641.tag != 4:
                                raise PortableFault(1, None)
                            value_642 = value_641._read(0)
                            value_643 = "],\"images\":" + value_642
                            value_644 = value_640 + value_643
                            local_t2p_l7122_31516f33cc_357 = value_644
                        finally:
                            _roots.heap.poll()
            with _roots.heap.statement_context:
                value_645 = local_t2p_l7122_31516f33cc_357
                value_646 = "T2_BROWSER_FRAME " + value_645
                value_647 = value_646 + ",\"interactive\":false,\"application_ready\":false}"
                value_648 = _roots.keep(value_647)
                sys.stdout.write(" ".join([value_648]) + "\n")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_checked_8_593307ca50(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_checked_8_593307ca50"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_enabled_8_920b947efa(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_enabled_8_920b947efa"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_width_868_9641b2041e(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_width_868_9641b2041e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 600.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_height_87_f95d05fef1(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_height_87_f95d05fef1"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 700.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_title_889_cb9d7d017c(state) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_title_889_cb9d7d017c"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = ""
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_3337aaf3a8(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_3337aaf3a8"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_presentation_ts_checked_8_593307ca50(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_bec7407f76(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_bec7407f76"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_presentation_ts_enabled_8_920b947efa(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_90c1dea0a1(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_90c1dea0a1"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_presentation_ts_width_868_9641b2041e(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_2a47aabc0b(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_2a47aabc0b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_presentation_ts_height_87_f95d05fef1(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_u7432_08cc1e1ed8(state) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_u7432_08cc1e1ed8"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_presentation_ts_title_889_cb9d7d017c(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
