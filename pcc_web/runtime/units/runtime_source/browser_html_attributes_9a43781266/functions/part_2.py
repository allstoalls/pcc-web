# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125 = False
def fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125(state, local_t2p_l7637_f7ce9b2c3c_0, local_t2p_l7638_06b614c371_1, local_t2p_l7639_cd93b5be1f_2, local_t2p_l7640_00496e7182_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125, unit_466760dbac82, unit_63336971e538, unit_ac2a4879f67a, unit_b4af222421c8, unit_c234f01b7e3f, unit_c4871a41a0ae, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125 = True
    with state._heap.frame(state, (local_t2p_l7637_f7ce9b2c3c_0, local_t2p_l7638_06b614c371_1, local_t2p_l7639_cd93b5be1f_2, local_t2p_l7640_00496e7182_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7639_cd93b5be1f_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7637_f7ce9b2c3c_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7638_06b614c371_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7640_00496e7182_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_14(value_16, value_18, value_20)
                    return _Function(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8, invoke, clone, state._function_code(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_14(value_9, value_11, value_13))
                value_22 = value_21
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke(argument0, argument1):
                        return unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_23()
                    return _Function(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1, invoke, clone, state._function_code(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = value_24
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7637_f7ce9b2c3c_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l7638_06b614c371_1.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l7640_00496e7182_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture2.get()
                        value_38 = _Cell(value_37)
                        return value_32(value_34, value_36, value_38)
                    return _Function(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33, invoke, clone, state._function_code(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33), (state, capture0, capture1, capture2,))
                value_39 = _roots.keep(value_32(value_27, value_29, value_31))
                value_40 = value_39
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7637_f7ce9b2c3c_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7638_06b614c371_1.get()
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7640_00496e7182_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _Cell(value_52)
                        return value_47(value_49, value_51, value_53)
                    return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf), (state, capture0, capture1, capture2,))
                value_54 = _roots.keep(value_47(value_42, value_44, value_46))
                value_55 = value_54
                _stmt_stack[-1].append(value_55)
                def value_56():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_56()
                    return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0), (state, ))
                value_57 = _roots.keep(value_56())
                value_58 = value_57
                _stmt_stack[-1].append(value_58)
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_22, value_25, value_40, value_55, value_58,))
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_62)
                _stmt_stack[-1].append(value_63)
                local_t2p_l7641_8fcffd7bf7_63 = value_63
                _roots.scopes[-1].append(local_t2p_l7641_8fcffd7bf7_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l7641_8fcffd7bf7_63
                value_66 = _storage._read_tag_722c8d56560652(value_65, _roots.operands[-1])
                value_67 = value_66 == 7
                if value_67:
                    try:
                        value_68 = None
                        try:
                            value_70 = local_t2p_l7641_8fcffd7bf7_63
                            if value_70.tag != 7:
                                raise PortableFault(1, None)
                            value_71 = value_70._read(0)
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_69 = value_72
                        except PortableFault as value_73:
                            value_68 = value_73
                            value_69 = None
                        if value_68 is not None:
                            raise value_68
                        value_69._cell(10).value = True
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
                value_74 = local_t2p_l7641_8fcffd7bf7_63
                value_75 = _storage._copy_722c8d56560652(value_74, False)
                _roots.operands[0].append(value_75)
                return value_75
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

_linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42 = False
def fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, local_t2p_l7649_dd59f00b36_0, local_t2p_l7650_6965fc361c_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42, unit_ddc2b1196e06
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42 = True
    with state._heap.frame(state, (local_t2p_l7649_dd59f00b36_0, local_t2p_l7650_6965fc361c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7649_dd59f00b36_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = -(1.0)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7650_6965fc361c_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718(state, value_4, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2 = False
def fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2(state, local_t2p_l7656_9d12d654a5_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2, unit_0aef2788fb05, unit_1b146fe98089, unit_3fe2d36104ed, unit_557cc4ea44b0, unit_97cda5313dde, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c234f01b7e3f, unit_c2ac3f5fb2c9, unit_ddc2b1196e06, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2 = True
    with state._heap.frame(state, (local_t2p_l7656_9d12d654a5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l7657_59a4f121de_2 = value_2
                _roots.scopes[-1].append(local_t2p_l7657_59a4f121de_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7656_9d12d654a5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("NodeList")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7658_9f0c26111e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7658_9f0c26111e_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l7656_9d12d654a5_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Node")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_11, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("Node.prototype")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("childNodes")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("get")
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7656_9d12d654a5_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7657_59a4f121de_2
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        return value_23(value_25, value_27)
                    return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647), (state, capture0, capture1,))
                value_28 = _roots.keep(value_23(value_20, value_22))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_15, value_16, value_17, value_18, value_29)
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
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l7658_9f0c26111e_8
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("NodeList.prototype")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("length")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("get")
                _stmt_stack[-1].append(value_36)
                def value_37():
                    def invoke(argument0, argument1):
                        return unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_37()
                    return _Function(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb, invoke, clone, state._function_code(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb), (state, ))
                value_38 = _roots.keep(value_37())
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_33, value_34, value_35, value_36, value_39)
                _stmt_stack[-1].append(value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l7658_9f0c26111e_8
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("NodeList.prototype")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("item")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("value")
                _stmt_stack[-1].append(value_46)
                def value_47():
                    def invoke(argument0, argument1):
                        return unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_47()
                    return _Function(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a, invoke, clone, state._function_code(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a), (state, ))
                value_48 = _roots.keep(value_47())
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_43, value_44, value_45, value_46, value_49)
                _stmt_stack[-1].append(value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l7658_9f0c26111e_8
                value_52 = _storage._copy_722c8d56560652(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("NodeList.prototype")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("forEach")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("value")
                _stmt_stack[-1].append(value_56)
                def value_57():
                    def invoke(argument0, argument1):
                        return unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_57()
                    return _Function(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5, invoke, clone, state._function_code(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5), (state, ))
                value_58 = _roots.keep(value_57())
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_53, value_54, value_55, value_56, value_59)
                _stmt_stack[-1].append(value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_61 = _Cell("Element")
                        value_62 = _Cell("Document")
                        value_63 = _Cell("DocumentFragment")
                        value_64 = _Vector([value_61, value_62, value_63], 3)
                        local_t2p_l7659_85dd9bfbe0_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l7659_85dd9bfbe0_64)
                    value_67 = value_66
                local_t2p_l7660_049a41b259_67 = value_67
                _roots.scopes[-1].append(local_t2p_l7660_049a41b259_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7661_3e18d4a464_68 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_70 = local_t2p_l7661_3e18d4a464_68
                            value_71 = local_t2p_l7660_049a41b259_67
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
                            try:
                                value_78 = local_t2p_l7660_049a41b259_67
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                value_80 = local_t2p_l7661_3e18d4a464_68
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
                                local_t2p_l7662_ce8b0f57eb_83 = value_83
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l7656_9d12d654a5_0.get()
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l7662_ce8b0f57eb_83
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(True)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_86, value_88, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l7662_ce8b0f57eb_83
                                value_93 = value_92 + ".prototype"
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell("querySelectorAll")
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell("value")
                                _stmt_stack[-1].append(value_96)
                                value_97 = local_t2p_l7656_9d12d654a5_0.get()
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = local_t2p_l7662_ce8b0f57eb_83
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                def value_101(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_102 = capture0.get()
                                        value_103 = _Cell(value_102)
                                        value_104 = capture1.get()
                                        value_105 = _Cell(value_104)
                                        return value_101(value_103, value_105)
                                    return _Function(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602, invoke, clone, state._function_code(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602), (state, capture0, capture1,))
                                value_106 = _roots.keep(value_101(value_98, value_100))
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_91, value_94, value_95, value_96, value_107)
                                _stmt_stack[-1].append(value_108)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_109 = local_t2p_l7661_3e18d4a464_68
                                value_110 = value_109 + 1.0
                                local_t2p_l7661_3e18d4a464_68 = value_110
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
                value_111 = _Cell("iterator")
                _stmt_stack[-1].append(value_111)
                value_112 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_111)
                _stmt_stack[-1].append(value_112)
                local_t2p_l7663_a0677765db_112 = value_112
                _roots.scopes[-1].append(local_t2p_l7663_a0677765db_112)
            except (_Return, _Thrown) as _stmt_error:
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
                value_114 = local_t2p_l7658_9f0c26111e_8
                value_115 = _storage._read_tag_722c8d56560652(value_114, _roots.operands[-1])
                value_116 = value_115 == 7
                if value_116:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l7664_21a63f2502_116 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_118 = local_t2p_l7664_21a63f2502_116
                                    value_119 = local_t2p_l7658_9f0c26111e_8
                                    if value_119.tag != 7:
                                        raise PortableFault(1, None)
                                    value_120 = value_119._read(0)
                                    if value_120 is None:
                                        raise PortableFault(1, None)
                                    value_121 = value_120.get()
                                    value_122 = (value_121._fields[3].get() if value_121._addressed & (1 << 3) else value_121._fields[3])
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_123 = value_122.get()
                                    value_124 = len(value_123.cells)
                                    value_125 = int(value_124) & ((1 << 64) - 1)
                                    value_126 = float(value_125)
                                    value_127 = value_118 < value_126
                                    value_128 = value_127
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_128:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_129 = local_t2p_l7658_9f0c26111e_8
                                            if value_129.tag != 7:
                                                raise PortableFault(1, None)
                                            value_130 = value_129._read(0)
                                            if value_130 is None:
                                                raise PortableFault(1, None)
                                            value_131 = value_130.get()
                                            value_132 = (value_131._fields[3].get() if value_131._addressed & (1 << 3) else value_131._fields[3])
                                            if value_132 is None:
                                                raise PortableFault(1, None)
                                            value_133 = value_132.get()
                                            value_134 = local_t2p_l7664_21a63f2502_116
                                            value_135 = value_134
                                            if math.isnan(value_135):
                                                value_135 = 0
                                            elif math.isinf(value_135):
                                                value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                                            else:
                                                value_135 = int(value_135)
                                            value_136 = int(value_135) & ((1 << 64) - 1)
                                            if value_136 < 0 or value_136 >= len(value_133.cells):
                                                raise PortableFault(1, None)
                                            value_137 = value_133.cells[value_136].get()
                                            local_t2p_l7665_c8437ee14f_137 = _roots.bind(_Cell(value_137))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_139 = local_t2p_l7665_c8437ee14f_137.get()
                                            if value_139 is None:
                                                raise PortableFault(1, None)
                                            value_140 = value_139.get()
                                            value_141 = (value_140._fields[0].get() if value_140._addressed & (1 << 0) else value_140._fields[0])
                                            value_142 = _storage._copy_722c8d56560652(value_141, False)
                                            local_t2p_l7666_ff7b8e58fb_142 = value_142
                                            _roots.scopes[-1].append(local_t2p_l7666_ff7b8e58fb_142)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_144 = local_t2p_l7666_ff7b8e58fb_142
                                            value_145 = _storage._copy_722c8d56560652(value_144, False)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = local_t2p_l7663_a0677765db_112
                                            value_148 = _storage._copy_722c8d56560652(value_147, False)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_146, value_149)
                                            if value_150:
                                                value_151 = "values"
                                            else:
                                                value_152 = local_t2p_l7666_ff7b8e58fb_142
                                                value_153 = _storage._read_tag_722c8d56560652(value_152, _roots.operands[-1])
                                                value_154 = value_153 == 4
                                                if value_154:
                                                    value_156 = local_t2p_l7666_ff7b8e58fb_142
                                                    if value_156.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_157 = value_156._read(0)
                                                    value_155 = value_157
                                                else:
                                                    value_155 = ""
                                                value_151 = value_155
                                            local_t2p_l7667_f6d3dba2b0_157 = value_151
                                        with _roots.heap.statement_context:
                                            value_159 = local_t2p_l7667_f6d3dba2b0_157
                                            value_160 = value_159 == "values"
                                            value_161 = value_160
                                            if not value_160:
                                                value_162 = local_t2p_l7667_f6d3dba2b0_157
                                                value_163 = value_162 == "keys"
                                                value_161 = value_163
                                            value_164 = value_161
                                            if not value_161:
                                                value_165 = local_t2p_l7667_f6d3dba2b0_157
                                                value_166 = value_165 == "entries"
                                                value_164 = value_166
                                            if value_164:
                                                def value_167():
                                                    nonlocal local_t2p_l7664_21a63f2502_116, local_t2p_l7667_f6d3dba2b0_157
                                                    with _roots.heap.statement_context:
                                                        value_168 = None
                                                        try:
                                                            value_170 = local_t2p_l7665_c8437ee14f_137.get()
                                                            _stmt_stack[-1].append(value_170)
                                                            if value_170 is None:
                                                                raise PortableFault(1, None)
                                                            value_171 = value_170.get()
                                                            _stmt_stack[-1].append(value_171)
                                                            value_169 = value_171
                                                        except PortableFault as value_172:
                                                            value_168 = value_172
                                                            value_169 = None
                                                        value_173 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _Cell(value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = _Cell(value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = local_t2p_l7667_f6d3dba2b0_157
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_176, value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        if value_168 is not None:
                                                            raise value_168
                                                        value_169._cell(1).value = _storage._store_722c8d56560652(value_169._cell(1).value, value_179)
                                                    try:
                                                        value_180 = None
                                                        try:
                                                            value_182 = local_t2p_l7665_c8437ee14f_137.get()
                                                            if value_182 is None:
                                                                raise PortableFault(1, None)
                                                            value_183 = value_182.get()
                                                            value_181 = value_183
                                                        except PortableFault as value_184:
                                                            value_180 = value_184
                                                            value_181 = None
                                                        if value_180 is not None:
                                                            raise value_180
                                                        value_181._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_167()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_185 = local_t2p_l7664_21a63f2502_116
                                        value_186 = value_185 + 1.0
                                        local_t2p_l7664_21a63f2502_116 = value_186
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
            return None
        except _Return as returned:
            return returned.value
