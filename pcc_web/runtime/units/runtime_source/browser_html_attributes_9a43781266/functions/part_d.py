# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644 = False
def fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644(state, local_t2p_l7616_503672450b_0, local_t2p_l7617_ff64fe8ec5_1, local_t2p_l7618_8c1d7139c7_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644, unit_0aef2788fb05, unit_59335cdda90e, unit_63336971e538, unit_ac2a4879f67a, unit_c4871a41a0ae, unit_d79bc5f7d0bd, unit_ddc2b1196e06, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_6 as unit_59335cdda90e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644 = True
    with state._heap.frame(state, (local_t2p_l7616_503672450b_0, local_t2p_l7617_ff64fe8ec5_1, local_t2p_l7618_8c1d7139c7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7616_503672450b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7617_ff64fe8ec5_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_9 = capture0.get()
                        value_10 = _Cell(value_9)
                        value_11 = capture1.get()
                        value_12 = _Cell(value_11)
                        return value_8(value_10, value_12)
                    return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e), (state, capture0, capture1,))
                value_13 = _roots.keep(value_8(value_5, value_7))
                local_t2p_l7619_dcf1aa620a_13 = value_13
                _roots.scopes[-1].append(local_t2p_l7619_dcf1aa620a_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7618_8c1d7139c7_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7616_503672450b_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l7617_ff64fe8ec5_1.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1):
                    def invoke(argument2):
                        return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        return value_22(value_24, value_26)
                    return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e), (state, capture0, capture1,))
                value_27 = _roots.keep(value_22(value_19, value_21))
                value_28 = value_27
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7619_dcf1aa620a_13
                value_30 = value_29
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7616_503672450b_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7617_ff64fe8ec5_1.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1):
                    def invoke(argument2):
                        return unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        return value_35(value_37, value_39)
                    return _Function(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e, invoke, clone, state._function_code(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e), (state, capture0, capture1,))
                value_40 = _roots.keep(value_35(value_32, value_34))
                value_41 = value_40
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l7616_503672450b_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l7617_ff64fe8ec5_1.get()
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0, capture1):
                    def invoke(argument2):
                        return unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture1.get()
                        value_50 = _Cell(value_49)
                        return value_46(value_48, value_50)
                    return _Function(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87, invoke, clone, state._function_code(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87), (state, capture0, capture1,))
                value_51 = _roots.keep(value_46(value_43, value_45))
                value_52 = value_51
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7619_dcf1aa620a_13
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = value_56.clone() if value_56 is not None else None
                        value_58 = _Cell(value_57)
                        return value_55(value_58)
                    return _Function(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9, invoke, clone, state._function_code(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9), (state, capture0,))
                value_59 = _roots.keep(value_55(value_54))
                value_60 = value_59
                _stmt_stack[-1].append(value_60)
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_28, value_30, value_41, value_52, value_60,))
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_17, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_64)
                _stmt_stack[-1].append(value_65)
                local_t2p_l7620_30387fcadc_65 = value_65
                _roots.scopes[-1].append(local_t2p_l7620_30387fcadc_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l7620_30387fcadc_65
                value_68 = _storage._read_tag_722c8d56560652(value_67, _roots.operands[-1])
                value_69 = value_68 == 7
                if value_69:
                    try:
                        value_70 = None
                        try:
                            value_72 = local_t2p_l7620_30387fcadc_65
                            if value_72.tag != 7:
                                raise PortableFault(1, None)
                            value_73 = value_72._read(0)
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            value_71 = value_74
                        except PortableFault as value_75:
                            value_70 = value_75
                            value_71 = None
                        if value_70 is not None:
                            raise value_70
                        value_71._cell(10).value = True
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
                value_76 = local_t2p_l7620_30387fcadc_65
                value_77 = _storage._copy_722c8d56560652(value_76, False)
                _roots.operands[0].append(value_77)
                return value_77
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

_linked_fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e = False
def fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e(state, local_t2p_l7655_987c422b29_0):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e = True
    with state._heap.frame(state, (local_t2p_l7655_987c422b29_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7655_987c422b29_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = value_4 < 0.0
                if value_5:
                    value_7 = local_t2p_l7655_987c422b29_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    _stmt_stack[-1].append(value_9)
                    value_6 = value_9
                else:
                    value_10 = local_t2p_l7655_987c422b29_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l7655_987c422b29_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_15, value_19)
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                    _stmt_stack[-1].append(value_22)
                    value_6 = value_22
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

_linked_fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd = False
def fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd(state, local_t2p_l7679_b6c315697e_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd, unit_0b24df48531e, unit_1b146fe98089, unit_557cc4ea44b0, unit_59335cdda90e, unit_63336971e538, unit_7dbcdaa0f0fa, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c234f01b7e3f, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_f as unit_0b24df48531e
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_6 as unit_59335cdda90e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd = True
    with state._heap.frame(state, (local_t2p_l7679_b6c315697e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7679_b6c315697e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("NamedNodeMap")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_3, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l7680_88f2121bbf_6 = value_6
                _roots.scopes[-1].append(local_t2p_l7680_88f2121bbf_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7679_b6c315697e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Attr")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l7681_c4a3eccf5a_12 = value_12
                _roots.scopes[-1].append(local_t2p_l7681_c4a3eccf5a_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l7682_ba29a7c7fb_14 = value_14
                _roots.scopes[-1].append(local_t2p_l7682_ba29a7c7fb_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l7683_aab61db4fa_16 = value_16
                _roots.scopes[-1].append(local_t2p_l7683_aab61db4fa_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l7684_99c0037dae_18 = value_18
                _roots.scopes[-1].append(local_t2p_l7684_99c0037dae_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l7685_a9cf196b34_20 = value_20
                _roots.scopes[-1].append(local_t2p_l7685_a9cf196b34_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l7683_aab61db4fa_16
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                local_t2p_l7686_981de034eb_27 = value_27
                _roots.scopes[-1].append(local_t2p_l7686_981de034eb_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l7681_c4a3eccf5a_12
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l7684_99c0037dae_18
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l7685_a9cf196b34_20
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        return value_36(value_39, value_41, value_43)
                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990), (state, capture0, capture1, capture2,))
                value_44 = _roots.keep(value_36(value_31, value_33, value_35))
                local_t2p_l7687_d38a081bba_44 = value_44
                _roots.scopes[-1].append(local_t2p_l7687_d38a081bba_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l7687_d38a081bba_44
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1, argument2):
                        return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = value_49.clone() if value_49 is not None else None
                        value_51 = _Cell(value_50)
                        return value_48(value_51)
                    return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa), (state, capture0,))
                value_52 = _roots.keep(value_48(value_47))
                local_t2p_l7688_4895c1d44d_52 = value_52
                _roots.scopes[-1].append(local_t2p_l7688_4895c1d44d_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l7679_b6c315697e_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("Element")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_55, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("Element.prototype")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("attributes")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("get")
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l7679_b6c315697e_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l7680_88f2121bbf_6
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l7682_ba29a7c7fb_14
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l7683_aab61db4fa_16
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l7687_d38a081bba_44
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l7688_4895c1d44d_52
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                def value_76(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6, argument7):
                        return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_77 = capture0.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture1.get()
                        value_80 = _storage._copy_722c8d56560652(value_79, True)
                        value_81 = _Cell(value_80)
                        value_82 = capture2.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture3.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture4.get()
                        value_87 = value_86.clone() if value_86 is not None else None
                        value_88 = _Cell(value_87)
                        value_89 = capture5.get()
                        value_90 = value_89.clone() if value_89 is not None else None
                        value_91 = _Cell(value_90)
                        return value_76(value_78, value_81, value_83, value_85, value_88, value_91)
                    return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_92 = _roots.keep(value_76(value_64, value_67, value_69, value_71, value_73, value_75))
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_59, value_60, value_61, value_62, value_93)
                _stmt_stack[-1].append(value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l7680_88f2121bbf_6
                value_96 = _storage._copy_722c8d56560652(value_95, False)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("NamedNodeMap.prototype")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("length")
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("get")
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l7686_981de034eb_27
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                def value_103(capture0):
                    def invoke(argument1, argument2):
                        return unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_104 = capture0.get()
                        value_105 = value_104.clone() if value_104 is not None else None
                        value_106 = _Cell(value_105)
                        return value_103(value_106)
                    return _Function(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463, invoke, clone, state._function_code(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463), (state, capture0,))
                value_107 = _roots.keep(value_103(value_102))
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_97, value_98, value_99, value_100, value_108)
                _stmt_stack[-1].append(value_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l7680_88f2121bbf_6
                value_111 = _storage._copy_722c8d56560652(value_110, False)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("NamedNodeMap.prototype")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("item")
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("value")
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l7686_981de034eb_27
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l7687_d38a081bba_44
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                def value_120(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_121 = capture0.get()
                        value_122 = value_121.clone() if value_121 is not None else None
                        value_123 = _Cell(value_122)
                        value_124 = capture1.get()
                        value_125 = value_124.clone() if value_124 is not None else None
                        value_126 = _Cell(value_125)
                        return value_120(value_123, value_126)
                    return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff), (state, capture0, capture1,))
                value_127 = _roots.keep(value_120(value_117, value_119))
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_112, value_113, value_114, value_115, value_128)
                _stmt_stack[-1].append(value_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l7680_88f2121bbf_6
                value_131 = _storage._copy_722c8d56560652(value_130, False)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell("NamedNodeMap.prototype")
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("getNamedItem")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("value")
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l7686_981de034eb_27
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = local_t2p_l7688_4895c1d44d_52
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                def value_140(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_141 = capture0.get()
                        value_142 = value_141.clone() if value_141 is not None else None
                        value_143 = _Cell(value_142)
                        value_144 = capture1.get()
                        value_145 = value_144.clone() if value_144 is not None else None
                        value_146 = _Cell(value_145)
                        return value_140(value_143, value_146)
                    return _Function(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0, invoke, clone, state._function_code(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0), (state, capture0, capture1,))
                value_147 = _roots.keep(value_140(value_137, value_139))
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_132, value_133, value_134, value_135, value_148)
                _stmt_stack[-1].append(value_149)
            except (_Return, _Thrown) as _stmt_error:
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
                value_150 = local_t2p_l7680_88f2121bbf_6
                value_151 = _storage._read_tag_722c8d56560652(value_150, _roots.operands[-1])
                value_152 = value_151 == 7
                if value_152:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l7689_0719e40f73_152 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_154 = local_t2p_l7689_0719e40f73_152
                                    value_155 = local_t2p_l7680_88f2121bbf_6
                                    if value_155.tag != 7:
                                        raise PortableFault(1, None)
                                    value_156 = value_155._read(0)
                                    if value_156 is None:
                                        raise PortableFault(1, None)
                                    value_157 = value_156.get()
                                    value_158 = (value_157._fields[3].get() if value_157._addressed & (1 << 3) else value_157._fields[3])
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    value_160 = len(value_159.cells)
                                    value_161 = int(value_160) & ((1 << 64) - 1)
                                    value_162 = float(value_161)
                                    value_163 = value_154 < value_162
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
                                            value_165 = local_t2p_l7680_88f2121bbf_6
                                            if value_165.tag != 7:
                                                raise PortableFault(1, None)
                                            value_166 = value_165._read(0)
                                            if value_166 is None:
                                                raise PortableFault(1, None)
                                            value_167 = value_166.get()
                                            value_168 = (value_167._fields[3].get() if value_167._addressed & (1 << 3) else value_167._fields[3])
                                            if value_168 is None:
                                                raise PortableFault(1, None)
                                            value_169 = value_168.get()
                                            value_170 = local_t2p_l7689_0719e40f73_152
                                            value_171 = value_170
                                            if math.isnan(value_171):
                                                value_171 = 0
                                            elif math.isinf(value_171):
                                                value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                                            else:
                                                value_171 = int(value_171)
                                            value_172 = int(value_171) & ((1 << 64) - 1)
                                            if value_172 < 0 or value_172 >= len(value_169.cells):
                                                raise PortableFault(1, None)
                                            value_173 = value_169.cells[value_172].get()
                                            local_t2p_l7690_4b492216d7_173 = _roots.bind(_Cell(value_173))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_175 = local_t2p_l7690_4b492216d7_173.get()
                                            _stmt_stack[-1].append(value_175)
                                            if value_175 is None:
                                                raise PortableFault(1, None)
                                            value_176 = value_175.get()
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = (value_176._fields[0].get() if value_176._addressed & (1 << 0) else value_176._fields[0])
                                            _stmt_stack[-1].append(value_177)
                                            value_178 = _storage._copy_722c8d56560652(value_177, False)
                                            _stmt_stack[-1].append(value_178)
                                            value_179 = _Cell(value_178)
                                            _stmt_stack[-1].append(value_179)
                                            value_180 = _Cell("iterator")
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_180)
                                            _stmt_stack[-1].append(value_181)
                                            value_182 = _Cell(value_181)
                                            _stmt_stack[-1].append(value_182)
                                            value_183 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_179, value_182)
                                            if value_183:
                                                def value_184():
                                                    nonlocal local_t2p_l7689_0719e40f73_152
                                                    with _roots.heap.statement_context:
                                                        value_185 = None
                                                        try:
                                                            value_187 = local_t2p_l7690_4b492216d7_173.get()
                                                            _stmt_stack[-1].append(value_187)
                                                            if value_187 is None:
                                                                raise PortableFault(1, None)
                                                            value_188 = value_187.get()
                                                            _stmt_stack[-1].append(value_188)
                                                            value_186 = value_188
                                                        except PortableFault as value_189:
                                                            value_185 = value_189
                                                            value_186 = None
                                                        value_190 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = _Cell(value_190)
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_191)
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = _Cell(value_192)
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = _Cell("values")
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_193, value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        if value_185 is not None:
                                                            raise value_185
                                                        value_186._cell(1).value = _storage._store_722c8d56560652(value_186._cell(1).value, value_195)
                                                    try:
                                                        value_196 = None
                                                        try:
                                                            value_198 = local_t2p_l7690_4b492216d7_173.get()
                                                            if value_198 is None:
                                                                raise PortableFault(1, None)
                                                            value_199 = value_198.get()
                                                            value_197 = value_199
                                                        except PortableFault as value_200:
                                                            value_196 = value_200
                                                            value_197 = None
                                                        if value_196 is not None:
                                                            raise value_196
                                                        value_197._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_184()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_201 = local_t2p_l7689_0719e40f73_152
                                        value_202 = value_201 + 1.0
                                        local_t2p_l7689_0719e40f73_152 = value_202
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
                with _roots.heap.scope_context:
                    try:
                        value_203 = [_Cell(item) for item in ("namespaceURI", "prefix", "localName", "name", "value", "ownerElement", "specified",)]
                        value_204 = _Vector(value_203, 7)
                        local_t2p_l7691_838057f545_204 = _roots.bind(_Cell(value_204))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_206 = _roots.keep(local_t2p_l7691_838057f545_204)
                    value_207 = value_206
                local_t2p_l7692_29b48821aa_207 = value_207
                _roots.scopes[-1].append(local_t2p_l7692_29b48821aa_207)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7693_186dc378c9_208 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_210 = local_t2p_l7693_186dc378c9_208
                            value_211 = local_t2p_l7692_29b48821aa_207
                            if value_211 is None:
                                raise PortableFault(1, None)
                            value_212 = value_211.get()
                            value_213 = len(value_212.cells)
                            value_214 = int(value_213) & ((1 << 64) - 1)
                            value_215 = float(value_214)
                            value_216 = value_210 < value_215
                            value_217 = value_216
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_217:
                            break
                        try:
                            try:
                                value_218 = local_t2p_l7692_29b48821aa_207
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218.get()
                                value_220 = local_t2p_l7693_186dc378c9_208
                                value_221 = value_220
                                if math.isnan(value_221):
                                    value_221 = 0
                                elif math.isinf(value_221):
                                    value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                                else:
                                    value_221 = int(value_221)
                                value_222 = int(value_221) & ((1 << 64) - 1)
                                if value_222 < 0 or value_222 >= len(value_219.cells):
                                    raise PortableFault(1, None)
                                value_223 = value_219.cells[value_222].get()
                                local_t2p_l7694_23b0600ba5_223 = value_223
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_225 = local_t2p_l7681_c4a3eccf5a_12
                                value_226 = _storage._copy_722c8d56560652(value_225, False)
                                _stmt_stack[-1].append(value_226)
                                value_227 = _Cell(value_226)
                                _stmt_stack[-1].append(value_227)
                                value_228 = _Cell("Attr.prototype")
                                _stmt_stack[-1].append(value_228)
                                value_229 = local_t2p_l7694_23b0600ba5_223
                                value_230 = _Cell(value_229)
                                _stmt_stack[-1].append(value_230)
                                value_231 = _Cell("get")
                                _stmt_stack[-1].append(value_231)
                                value_232 = local_t2p_l7684_99c0037dae_18
                                value_233 = _Cell(value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = local_t2p_l7685_a9cf196b34_20
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = local_t2p_l7694_23b0600ba5_223
                                value_237 = _Cell(value_236)
                                _stmt_stack[-1].append(value_237)
                                def value_238(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_239 = capture0.get()
                                        value_240 = _Cell(value_239)
                                        value_241 = capture1.get()
                                        value_242 = _Cell(value_241)
                                        value_243 = capture2.get()
                                        value_244 = _Cell(value_243)
                                        return value_238(value_240, value_242, value_244)
                                    return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14), (state, capture0, capture1, capture2,))
                                value_245 = _roots.keep(value_238(value_233, value_235, value_237))
                                value_246 = _Cell(value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_227, value_228, value_230, value_231, value_246)
                                _stmt_stack[-1].append(value_247)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_248 = local_t2p_l7693_186dc378c9_208
                                value_249 = value_248 + 1.0
                                local_t2p_l7693_186dc378c9_208 = value_249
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5(state, local_t2p_l7841_fd8d049fd5_0, local_t2p_l7842_3541dcdfc0_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5, unit_51fda80c043a, unit_557cc4ea44b0, unit_8bbb157562b1, unit_c5fed1039dd5, unit_ddc2b1196e06, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5 = True
    with state._heap.frame(state, (local_t2p_l7841_fd8d049fd5_0, local_t2p_l7842_3541dcdfc0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7842_3541dcdfc0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l7843_5eff1743ab_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7842_3541dcdfc0_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l7844_5b4a187c54_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l7843_5eff1743ab_6.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_15)
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("The callback provided is not a function.")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_18)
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
                value_20 = local_t2p_l7841_fd8d049fd5_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e(state, value_24)
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                local_t2p_l7845_ee3c853568_29 = value_29
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7846_560e9d3739_30 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_32 = local_t2p_l7846_560e9d3739_30
                            value_33 = local_t2p_l7845_ee3c853568_29
                            value_34 = value_32 < value_33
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
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l7841_fd8d049fd5_0.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e(state, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    local_t2p_l7847_42842df5ac_41 = _roots.bind(_Cell(value_41))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_43 = local_t2p_l7846_560e9d3739_30
                                    value_44 = local_t2p_l7847_42842df5ac_41.get()
                                    _stmt_stack[-1].append(value_44)
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = len(value_45.cells)
                                    value_47 = int(value_46) & ((1 << 64) - 1)
                                    value_48 = float(value_47)
                                    value_49 = value_43 < value_48
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l7845_ee3c853568_29, local_t2p_l7846_560e9d3739_30
                                            with _roots.heap.statement_context:
                                                value_51 = local_t2p_l7843_5eff1743ab_6.get()
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _storage._copy_722c8d56560652(value_51, False)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = _Cell(value_52)
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = local_t2p_l7844_5b4a187c54_11.get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _storage._copy_722c8d56560652(value_54, False)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_57 = local_t2p_l7841_fd8d049fd5_0.get()
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_59)
                                                        _stmt_stack[-1].append(value_60)
                                                        if value_60 is None:
                                                            raise PortableFault(1, None)
                                                        value_61 = value_60.get()
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = local_t2p_l7847_42842df5ac_41.get()
                                                        _stmt_stack[-1].append(value_64)
                                                        if value_64 is None:
                                                            raise PortableFault(1, None)
                                                        value_65 = value_64.get()
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = local_t2p_l7846_560e9d3739_30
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
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_63, value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = local_t2p_l7846_560e9d3739_30
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = local_t2p_l7841_fd8d049fd5_0.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _roots.keep(_Vector([value_72, value_76, value_79], 3))
                                                        local_t2p_l7848_6b9a8f1508_80 = _roots.bind(_Cell(value_80))
                                                    value_82 = _roots.keep(local_t2p_l7848_6b9a8f1508_80)
                                                    value_83 = value_82
                                                value_84 = _Cell(value_83)
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_53, value_56, value_84)
                                                _stmt_stack[-1].append(value_85)
                                        value_50()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_86 = local_t2p_l7846_560e9d3739_30
                                value_87 = value_86 + 1.0
                                local_t2p_l7846_560e9d3739_30 = value_87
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
                value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_88)
                _roots.operands[0].append(value_88)
                return value_88
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92(state, local_t2p_l7880_a738776bb7_0, local_t2p_l7881_855732b6e9_1, local_t2p_l7882_5fa7a91723_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92, unit_0aef2788fb05, unit_557cc4ea44b0, unit_978244ecfe9e, unit_aae94d9c4648, unit_bc6bfd611a40, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92 = True
    with state._heap.frame(state, (local_t2p_l7880_a738776bb7_0, local_t2p_l7881_855732b6e9_1, local_t2p_l7882_5fa7a91723_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7880_a738776bb7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7881_855732b6e9_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Document")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l7882_5fa7a91723_2.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 == 0.0
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: direct document title setter needs its missing-argument protocol")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_17)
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
                value_19 = local_t2p_l7882_5fa7a91723_2.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = 0.0
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_23 = value_20.cells[value_22].get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("Failed to set the 'title' property on 'Document': ")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_25, value_26)
                local_t2p_l7883_e788830f47_27 = value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l7880_a738776bb7_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847(state, value_30, value_31)
                local_t2p_l7884_5a8a1ca1cc_32 = value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l7884_5a8a1ca1cc_32
                value_35 = value_34 < 0.0
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l7880_a738776bb7_0.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(0.0)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("html")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_39, value_40, value_41)
                        local_t2p_l7885_edfff6c19f_42 = value_42
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l7885_edfff6c19f_42
                        value_45 = value_44 < 0.0
                        if value_45:
                            value_47 = -(1.0)
                            value_46 = value_47
                        else:
                            value_48 = local_t2p_l7880_a738776bb7_0.get()
                            _stmt_stack[-1].append(value_48)
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l7885_edfff6c19f_42
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("head")
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_51, value_53, value_54)
                            value_46 = value_55
                        local_t2p_l7886_bb39c9787e_55 = value_46
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l7886_bb39c9787e_55
                        value_58 = value_57 < 0.0
                        if value_58:
                            _stmt_stack.append([])
                            try:
                                value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                        value_60 = local_t2p_l7880_a738776bb7_0.get()
                        _stmt_stack[-1].append(value_60)
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell("title")
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell("http://www.w3.org/1999/xhtml")
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, value_63, value_64, value_65)
                        local_t2p_l7884_5a8a1ca1cc_32 = value_66
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l7880_a738776bb7_0.get()
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l7886_bb39c9787e_55
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l7884_5a8a1ca1cc_32
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = -(1.0)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf(state, value_70, value_72, value_74, value_76)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l7880_a738776bb7_0.get()
                _stmt_stack[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _stmt_stack[-1].append(value_79)
                value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l7884_5a8a1ca1cc_32
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l7883_e788830f47_27
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2(state, value_81, value_83, value_85)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_87)
                _roots.operands[0].append(value_87)
                return value_87
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990(state, local_t2p_l7892_026e3d49ec_0, local_t2p_l7893_e0b9b6113a_1, local_t2p_l7894_f3b6bc4f1a_2, local_t2p_l7895_6e2b04ea0f_3, local_t2p_l7896_7babcdbc96_4):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990, unit_a3d24487e414, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990 = True
    with state._heap.frame(state, (local_t2p_l7892_026e3d49ec_0, local_t2p_l7893_e0b9b6113a_1, local_t2p_l7894_f3b6bc4f1a_2, local_t2p_l7895_6e2b04ea0f_3, local_t2p_l7896_7babcdbc96_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l7895_6e2b04ea0f_3.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
                local_t2p_l7897_fbfd529249_10 = value_10
                _roots.scopes[-1].append(local_t2p_l7897_fbfd529249_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l7896_7babcdbc96_4.get()
                value_13 = value_12 < 0.0
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l7896_7babcdbc96_4.get()
                    value_16 = local_t2p_l7897_fbfd529249_10
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = len(value_17.cells)
                    value_19 = int(value_18) & ((1 << 64) - 1)
                    value_20 = float(value_19)
                    value_21 = value_15 >= value_20
                    value_14 = value_21
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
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
                value_23 = local_t2p_l7897_fbfd529249_10
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = local_t2p_l7896_7babcdbc96_4.get()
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
                local_t2p_l7898_d71f8a9997_28 = value_28
                _roots.scopes[-1].append(local_t2p_l7898_d71f8a9997_28)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l7893_e0b9b6113a_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7898_d71f8a9997_28
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_32)
                if not isinstance(value_30, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_30.check(state._heap, value_31, 1, "t2p: invalid weak-table handle")
                value_33 = _roots.keep(value_30.entries.get(id(value_31)))
                if value_33 is None:
                    value_34 = value_32
                else:
                    value_35 = _storage._copy_722c8d56560652(value_33[1], False)
                    _stmt_stack[-1].append(value_35)
                    value_34 = value_35
                value_36 = _roots.keep(value_34)
                local_t2p_l7899_217670f3ae_36 = value_36
                _roots.scopes[-1].append(local_t2p_l7899_217670f3ae_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l7899_217670f3ae_36
                value_39 = _storage._read_tag_722c8d56560652(value_38, _roots.operands[-1])
                value_40 = value_39 != 0
                if value_40:
                    try:
                        value_41 = local_t2p_l7899_217670f3ae_36
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _roots.operands[0].append(value_42)
                        return value_42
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
                value_43 = local_t2p_l7892_026e3d49ec_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_45, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l7900_e65dae2fbb_50 = value_50
                _roots.scopes[-1].append(local_t2p_l7900_e65dae2fbb_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l7900_e65dae2fbb_50
                value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                value_54 = value_53 == 7
                if value_54:
                    with _roots.heap.scope_context:
                        try:
                            value_55 = None
                            try:
                                value_57 = local_t2p_l7900_e65dae2fbb_50
                                if value_57.tag != 7:
                                    raise PortableFault(1, None)
                                value_58 = value_57._read(0)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                value_56 = value_59
                            except PortableFault as value_60:
                                value_55 = value_60
                                value_56 = None
                            if value_55 is not None:
                                raise value_55
                            value_56._cell(10).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_61 = local_t2p_l7898_d71f8a9997_28
                                            value_62 = local_t2p_l7895_6e2b04ea0f_3.get()
                                            value_63 = unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_Attrib_162fc9de7c(value_61, value_62)
                                            local_t2p_l7901_d7417eb20c_63 = _roots.bind(_Cell(value_63))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_65 = _roots.keep(local_t2p_l7901_d7417eb20c_63)
                                        value_66 = value_65
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _roots.keep(_Vector([value_67], 1))
                                    local_t2p_l7902_1536b363cc_68 = _roots.bind(_Cell(value_68))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_70 = _roots.keep(local_t2p_l7902_1536b363cc_68)
                                value_71 = value_70
                            local_t2p_l7903_42d17b8e73_71 = value_71
                            _roots.scopes[-1].append(local_t2p_l7903_42d17b8e73_71)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l7894_f3b6bc4f1a_2.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l7900_e65dae2fbb_50
                            if value_74.tag != 7:
                                raise PortableFault(1, None)
                            value_75 = value_74._read(0)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l7903_42d17b8e73_71
                            if not isinstance(value_73, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_73.check(state._heap, value_75, 1, "t2p: invalid weak-table handle")
                            value_73.set_entry(value_75, value_76)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l7893_e0b9b6113a_1.get()
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l7898_d71f8a9997_28
                value_79 = local_t2p_l7900_e65dae2fbb_50
                value_80 = _storage._copy_722c8d56560652(value_79, False)
                _stmt_stack[-1].append(value_80)
                if not isinstance(value_77, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_77.check(state._heap, value_78, 1, "t2p: invalid weak-table handle")
                value_77.set_entry(value_78, value_80)
            except (_Return, _Thrown) as _stmt_error:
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
                value_81 = local_t2p_l7900_e65dae2fbb_50
                value_82 = _storage._copy_722c8d56560652(value_81, False)
                _roots.operands[0].append(value_82)
                return value_82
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_u7_07a354a567 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_u7_07a354a567(state):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_u7_07a354a567"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_u7_07a354a567, unit_466760dbac82
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_u7_07a354a567:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_u7_07a354a567 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_sequen_d74120aeb9(state)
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
