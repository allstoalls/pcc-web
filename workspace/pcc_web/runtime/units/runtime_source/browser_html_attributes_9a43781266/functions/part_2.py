# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125 = False
def fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125, unit_232313f05355, unit_466760dbac82, unit_63336971e538, unit_ac2a4879f67a, unit_b4af222421c8, unit_c234f01b7e3f, unit_c4871a41a0ae, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125 = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l61_2f58a2b6a6_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l60_9f8a8b22eb_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l62_b3013a9588_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture2.get()
                        value_19 = _Cell(value_18)
                        return value_13(value_15, value_17, value_19)
                    return _Function(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8, invoke, clone, state._function_code(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8), (state, capture0, capture1, capture2,))
                value_20 = _roots.keep(value_13(value_8, value_10, value_12))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22():
                    def invoke(argument0, argument1):
                        return unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_22()
                    return _Function(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1, invoke, clone, state._function_code(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l60_9f8a8b22eb_1.get()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l62_b3013a9588_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        return value_31(value_33, value_35, value_37)
                    return _Function(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33, invoke, clone, state._function_code(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33), (state, capture0, capture1, capture2,))
                value_38 = _roots.keep(value_31(value_26, value_28, value_30))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l60_9f8a8b22eb_1.get()
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l62_b3013a9588_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture1.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture2.get()
                        value_52 = _Cell(value_51)
                        return value_46(value_48, value_50, value_52)
                    return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf), (state, capture0, capture1, capture2,))
                value_53 = _roots.keep(value_46(value_41, value_43, value_45))
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_55()
                    return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0), (state, ))
                value_56 = _roots.keep(value_55())
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(16, [value_21, value_24, value_39, value_54, value_57])
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_6, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_61)
                _stmt_stack[-1].append(value_62)
                local_t2p_l63_db453540ac_62 = value_62
                _roots.scopes[-1].append(local_t2p_l63_db453540ac_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l63_db453540ac_62
                value_65 = value_64.tag
                value_66 = value_65 == 7
                if value_66:
                    try:
                        value_67 = None
                        try:
                            value_69 = local_t2p_l63_db453540ac_62
                            if value_69.tag != 7:
                                raise PortableFault(1, None)
                            value_70 = value_69._read(0)
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70.get()
                            value_68 = value_71
                        except PortableFault as value_72:
                            value_67 = value_72
                            value_68 = None
                        if value_67 is not None:
                            raise value_67
                        value_68._cell(9).value = True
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
                value_73 = local_t2p_l63_db453540ac_62
                _roots.operands[0].append(value_73)
                return value_73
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
def fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42, unit_ddc2b1196e06
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42 = True
    with state._heap.frame(state, (local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l71_410ee583b3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = -(1.0)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l72_8a8b358134_1.get()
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
def fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2(state, local_t2p_l78_74f2c69a00_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2, unit_0aef2788fb05, unit_1b146fe98089, unit_3fe2d36104ed, unit_51fda80c043a, unit_557cc4ea44b0, unit_97cda5313dde, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c234f01b7e3f, unit_c2ac3f5fb2c9, unit_ddc2b1196e06, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2 = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l79_e582939d8a_2 = value_2
                _roots.scopes[-1].append(local_t2p_l79_e582939d8a_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l78_74f2c69a00_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("NodeList")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l80_57d75c6e32_8 = value_8
                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l78_74f2c69a00_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Node")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_11, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("Node.prototype")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("childNodes")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("get")
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l78_74f2c69a00_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l79_e582939d8a_2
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
                value_31 = local_t2p_l80_57d75c6e32_8
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("NodeList.prototype")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("length")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("get")
                _stmt_stack[-1].append(value_35)
                def value_36():
                    def invoke(argument0, argument1):
                        return unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_36()
                    return _Function(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb, invoke, clone, state._function_code(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb), (state, ))
                value_37 = _roots.keep(value_36())
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_32, value_33, value_34, value_35, value_38)
                _stmt_stack[-1].append(value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l80_57d75c6e32_8
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("NodeList.prototype")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("item")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("value")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke(argument0, argument1):
                        return unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_45()
                    return _Function(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a, invoke, clone, state._function_code(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_41, value_42, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l80_57d75c6e32_8
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("NodeList.prototype")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("forEach")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("value")
                _stmt_stack[-1].append(value_53)
                def value_54():
                    def invoke(argument0, argument1):
                        return unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_54()
                    return _Function(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5, invoke, clone, state._function_code(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5), (state, ))
                value_55 = _roots.keep(value_54())
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_50, value_51, value_52, value_53, value_56)
                _stmt_stack[-1].append(value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = _Cell("Element")
                        value_59 = _Cell("Document")
                        value_60 = _Cell("DocumentFragment")
                        value_61 = _Vector([value_58, value_59, value_60], 3)
                        local_t2p_l81_ac80d6242e_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l81_ac80d6242e_61)
                    value_64 = value_63
                local_t2p_l82_620cd159b2_64 = value_64
                _roots.scopes[-1].append(local_t2p_l82_620cd159b2_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l83_8862fa430a_65 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_67 = local_t2p_l83_8862fa430a_65
                            value_68 = local_t2p_l82_620cd159b2_64
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68.get()
                            value_70 = len(value_69.cells)
                            value_71 = int(value_70) & ((1 << 64) - 1)
                            value_72 = float(value_71)
                            value_73 = value_67 < value_72
                            value_74 = value_73
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_74:
                            break
                        try:
                            try:
                                value_75 = local_t2p_l82_620cd159b2_64
                                if value_75 is None:
                                    raise PortableFault(1, None)
                                value_76 = value_75.get()
                                value_77 = local_t2p_l83_8862fa430a_65
                                value_78 = value_77
                                if math.isnan(value_78):
                                    value_78 = 0
                                elif math.isinf(value_78):
                                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                else:
                                    value_78 = int(value_78)
                                value_79 = int(value_78) & ((1 << 64) - 1)
                                if value_79 < 0 or value_79 >= len(value_76.cells):
                                    raise PortableFault(1, None)
                                value_80 = value_76.cells[value_79].get()
                                local_t2p_l84_b80febd6a6_80 = value_80
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_82 = local_t2p_l78_74f2c69a00_0.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = local_t2p_l84_b80febd6a6_80
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(True)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_83, value_85, value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = local_t2p_l84_b80febd6a6_80
                                value_90 = value_89 + ".prototype"
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell("querySelectorAll")
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell("value")
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l78_74f2c69a00_0.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l84_b80febd6a6_80
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                def value_98(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_99 = capture0.get()
                                        value_100 = _Cell(value_99)
                                        value_101 = capture1.get()
                                        value_102 = _Cell(value_101)
                                        return value_98(value_100, value_102)
                                    return _Function(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602, invoke, clone, state._function_code(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602), (state, capture0, capture1,))
                                value_103 = _roots.keep(value_98(value_95, value_97))
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_88, value_91, value_92, value_93, value_104)
                                _stmt_stack[-1].append(value_105)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_106 = local_t2p_l83_8862fa430a_65
                                value_107 = value_106 + 1.0
                                local_t2p_l83_8862fa430a_65 = value_107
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
                value_108 = _Cell("iterator")
                _stmt_stack[-1].append(value_108)
                value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_108)
                _stmt_stack[-1].append(value_109)
                local_t2p_l85_d19e62c43f_109 = value_109
                _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_109)
            except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l80_57d75c6e32_8
                value_112 = value_111.tag
                value_113 = value_112 == 7
                if value_113:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l86_e42fdd540d_113 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_115 = local_t2p_l86_e42fdd540d_113
                                    value_116 = local_t2p_l80_57d75c6e32_8
                                    if value_116.tag != 7:
                                        raise PortableFault(1, None)
                                    value_117 = value_116._read(0)
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    value_119 = (value_118._fields[3].get() if value_118._addressed & (1 << 3) else value_118._fields[3])
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    value_121 = len(value_120.cells)
                                    value_122 = int(value_121) & ((1 << 64) - 1)
                                    value_123 = float(value_122)
                                    value_124 = value_115 < value_123
                                    value_125 = value_124
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_125:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_126 = local_t2p_l80_57d75c6e32_8
                                            if value_126.tag != 7:
                                                raise PortableFault(1, None)
                                            value_127 = value_126._read(0)
                                            if value_127 is None:
                                                raise PortableFault(1, None)
                                            value_128 = value_127.get()
                                            value_129 = (value_128._fields[3].get() if value_128._addressed & (1 << 3) else value_128._fields[3])
                                            if value_129 is None:
                                                raise PortableFault(1, None)
                                            value_130 = value_129.get()
                                            value_131 = local_t2p_l86_e42fdd540d_113
                                            value_132 = value_131
                                            if math.isnan(value_132):
                                                value_132 = 0
                                            elif math.isinf(value_132):
                                                value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                                            else:
                                                value_132 = int(value_132)
                                            value_133 = int(value_132) & ((1 << 64) - 1)
                                            if value_133 < 0 or value_133 >= len(value_130.cells):
                                                raise PortableFault(1, None)
                                            value_134 = value_130.cells[value_133].get()
                                            local_t2p_l87_b8501ed3b0_134 = _roots.bind(_Cell(value_134))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_136 = local_t2p_l87_b8501ed3b0_134.get()
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            value_138 = (value_137._fields[0].get() if value_137._addressed & (1 << 0) else value_137._fields[0])
                                            local_t2p_l88_53a4f681e3_138 = value_138
                                            _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_138)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_140 = local_t2p_l88_53a4f681e3_138
                                            value_141 = _Cell(value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = local_t2p_l85_d19e62c43f_109
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_141, value_143)
                                            if value_144:
                                                value_145 = "values"
                                            else:
                                                value_146 = local_t2p_l88_53a4f681e3_138
                                                value_147 = value_146.tag
                                                value_148 = value_147 == 4
                                                if value_148:
                                                    value_150 = local_t2p_l88_53a4f681e3_138
                                                    if value_150.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_151 = value_150._read(0)
                                                    value_149 = value_151
                                                else:
                                                    value_149 = ""
                                                value_145 = value_149
                                            local_t2p_l89_8ab40717a2_151 = value_145
                                        with _roots.heap.statement_context:
                                            value_153 = local_t2p_l89_8ab40717a2_151
                                            value_154 = value_153 == "values"
                                            value_155 = value_154
                                            if not value_154:
                                                value_156 = local_t2p_l89_8ab40717a2_151
                                                value_157 = value_156 == "keys"
                                                value_155 = value_157
                                            value_158 = value_155
                                            if not value_155:
                                                value_159 = local_t2p_l89_8ab40717a2_151
                                                value_160 = value_159 == "entries"
                                                value_158 = value_160
                                            if value_158:
                                                def value_161():
                                                    nonlocal local_t2p_l86_e42fdd540d_113, local_t2p_l89_8ab40717a2_151
                                                    with _roots.heap.statement_context:
                                                        value_162 = None
                                                        try:
                                                            value_164 = local_t2p_l87_b8501ed3b0_134.get()
                                                            _stmt_stack[-1].append(value_164)
                                                            if value_164 is None:
                                                                raise PortableFault(1, None)
                                                            value_165 = value_164.get()
                                                            _stmt_stack[-1].append(value_165)
                                                            value_163 = value_165
                                                        except PortableFault as value_166:
                                                            value_162 = value_166
                                                            value_163 = None
                                                        value_167 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = _Cell(value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = _Cell(value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = local_t2p_l89_8ab40717a2_151
                                                        value_172 = _Cell(value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_170, value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        if value_162 is not None:
                                                            raise value_162
                                                        value_163._cell(1).value = value_173
                                                    try:
                                                        value_174 = None
                                                        try:
                                                            value_176 = local_t2p_l87_b8501ed3b0_134.get()
                                                            if value_176 is None:
                                                                raise PortableFault(1, None)
                                                            value_177 = value_176.get()
                                                            value_175 = value_177
                                                        except PortableFault as value_178:
                                                            value_174 = value_178
                                                            value_175 = None
                                                        if value_174 is not None:
                                                            raise value_174
                                                        value_175._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_161()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_179 = local_t2p_l86_e42fdd540d_113
                                        value_180 = value_179 + 1.0
                                        local_t2p_l86_e42fdd540d_113 = value_180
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
