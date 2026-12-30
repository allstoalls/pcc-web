# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3(state, local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1, local_t2p_l204_5d2babe075_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3"
    if not _by_value:
        local_t2p_l202_29620d5fd4_0 = local_t2p_l202_29620d5fd4_0._value if not local_t2p_l202_29620d5fd4_0._state else local_t2p_l202_29620d5fd4_0.get()
        local_t2p_l203_4e0e49947a_1 = local_t2p_l203_4e0e49947a_1._value if not local_t2p_l203_4e0e49947a_1._state else local_t2p_l203_4e0e49947a_1.get()
        local_t2p_l204_5d2babe075_2 = local_t2p_l204_5d2babe075_2._value if not local_t2p_l204_5d2babe075_2._state else local_t2p_l204_5d2babe075_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3, unit_ada849b1a10f, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3 = True
    try:
        value_4 = local_t2p_l202_29620d5fd4_0
        value_5 = local_t2p_l203_4e0e49947a_1
        value_6 = unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc(state, value_4, value_5, True)
        local_t2p_l205_1523613f66_6 = value_6
        value_8 = local_t2p_l204_5d2babe075_2
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_12 == 0.0
        if value_13:
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Missing script source", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l202_29620d5fd4_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
        value_18 = local_t2p_l205_1523613f66_6
        value_19 = local_t2p_l204_5d2babe075_2
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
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
        value_23 = value_20.cells[value_22]
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_23, "Failed to set the 'src' property on 'HTMLScriptElement': ", True)
        value_25 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_17, value_18, "src", value_24, True)
        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa(state, local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1, local_t2p_l328_670452ffce_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa"
    if not _by_value:
        local_t2p_l326_c078a6d1d4_0 = local_t2p_l326_c078a6d1d4_0._value if not local_t2p_l326_c078a6d1d4_0._state else local_t2p_l326_c078a6d1d4_0.get()
        local_t2p_l327_e6eb69a503_1 = local_t2p_l327_e6eb69a503_1._value if not local_t2p_l327_e6eb69a503_1._state else local_t2p_l327_e6eb69a503_1.get()
        local_t2p_l328_670452ffce_2 = local_t2p_l328_670452ffce_2._value if not local_t2p_l328_670452ffce_2._state else local_t2p_l328_670452ffce_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa, unit_b242767a311b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_5 as unit_b242767a311b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa = True
    try:
        value_4 = local_t2p_l327_e6eb69a503_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[8].get() if value_7._addressed & (1 << 8) else value_7._fields[8])
        local_t2p_l329_66e44cccec_8 = value_8
        local_t2p_l330_a7a556d2e6_9 = 0.0
        while True:
            value_11 = local_t2p_l330_a7a556d2e6_9
            value_12 = local_t2p_l329_66e44cccec_8
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l329_66e44cccec_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l330_a7a556d2e6_9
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
                value_24 = value_20.cells[value_23]
                value_24 = value_24._value if not value_24._state else value_24.get()
                value_25 = unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b(state, value_24, True)
                value_26 = local_t2p_l328_670452ffce_2
                value_27 = value_25 == value_26
                if value_27:
                    value_28 = local_t2p_l326_c078a6d1d4_0
                    value_29 = local_t2p_l327_e6eb69a503_1
                    value_30 = local_t2p_l330_a7a556d2e6_9
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_31 = value_28.invoke(value_29, value_30)
                    return value_31
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_32 = local_t2p_l330_a7a556d2e6_9
                value_33 = value_32 + 1.0
                local_t2p_l330_a7a556d2e6_9 = value_33
            except _Continue:
                continue
            except _Break:
                break
        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907(state, local_t2p_l351_b2d5fd1391_0, local_t2p_l352_a99d0414e6_1, local_t2p_l353_e7ab0aad91_2, local_t2p_l354_3cc7795cc5_3, local_t2p_l355_f589554cb5_4, local_t2p_l356_bd67c8ae33_5, local_t2p_l357_942e417ea2_6, local_t2p_l358_0a0b7adb78_7, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907"
    if not _by_value:
        local_t2p_l351_b2d5fd1391_0 = local_t2p_l351_b2d5fd1391_0._value if not local_t2p_l351_b2d5fd1391_0._state else local_t2p_l351_b2d5fd1391_0.get()
        local_t2p_l352_a99d0414e6_1 = local_t2p_l352_a99d0414e6_1._value if not local_t2p_l352_a99d0414e6_1._state else local_t2p_l352_a99d0414e6_1.get()
        local_t2p_l353_e7ab0aad91_2 = local_t2p_l353_e7ab0aad91_2._value if not local_t2p_l353_e7ab0aad91_2._state else local_t2p_l353_e7ab0aad91_2.get()
        local_t2p_l354_3cc7795cc5_3 = local_t2p_l354_3cc7795cc5_3._value if not local_t2p_l354_3cc7795cc5_3._state else local_t2p_l354_3cc7795cc5_3.get()
        local_t2p_l355_f589554cb5_4 = local_t2p_l355_f589554cb5_4._value if not local_t2p_l355_f589554cb5_4._state else local_t2p_l355_f589554cb5_4.get()
        local_t2p_l356_bd67c8ae33_5 = local_t2p_l356_bd67c8ae33_5._value if not local_t2p_l356_bd67c8ae33_5._state else local_t2p_l356_bd67c8ae33_5.get()
        local_t2p_l357_942e417ea2_6 = local_t2p_l357_942e417ea2_6._value if not local_t2p_l357_942e417ea2_6._state else local_t2p_l357_942e417ea2_6.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907, unit_0aef2788fb05, unit_3fe2d36104ed, unit_557cc4ea44b0, unit_59335cdda90e, unit_63336971e538, unit_a3d24487e414, unit_ac2a4879f67a, unit_b242767a311b, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_6 as unit_59335cdda90e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_5 as unit_b242767a311b
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907 = True
    try:
        value_9 = local_t2p_l351_b2d5fd1391_0
        value_10 = local_t2p_l357_942e417ea2_6
        value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_9, value_10, True)
        local_t2p_l359_4d42653e51_11 = value_11
        value_13 = local_t2p_l359_4d42653e51_11
        value_14 = local_t2p_l357_942e417ea2_6
        value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_13, value_14, "Element", True)
        local_t2p_l360_0fb3d2e78f_15 = value_15
        value_17 = local_t2p_l357_942e417ea2_6
        value_18 = value_17.tag
        value_19 = value_18 != 7
        if value_19:
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l353_e7ab0aad91_2
        value_22 = local_t2p_l357_942e417ea2_6
        if value_22.tag != 7:
            raise PortableFault(1, None)
        value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        if not isinstance(value_21, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_21.check(state._heap, value_23, 1, "t2p: invalid weak-table handle")
        value_25 = value_21.entries.get(id(value_23))
        if value_25 is None:
            value_26 = value_24
        else:
            value_26 = value_25[1]
        value_27 = value_26
        local_t2p_l361_5f6d7b4964_27 = value_27
        value_29 = local_t2p_l361_5f6d7b4964_27
        value_30 = value_29.tag
        value_31 = value_30 != 0
        if value_31:
            value_32 = local_t2p_l361_5f6d7b4964_27
            return value_32
        else:
            pass
        value_33 = local_t2p_l359_4d42653e51_11
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
        value_36 = local_t2p_l360_0fb3d2e78f_15
        value_37 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_35, value_36, True)
        value_38 = local_t2p_l357_942e417ea2_6
        value_39 = unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_Attrib_2cb22ae501(value_37, value_38)
        local_t2p_l362_879b73cb89_39 = _Cell(value_39)
        value_41 = local_t2p_l362_879b73cb89_39
        value_42 = value_41
        local_t2p_l363_609a962c3d_42 = value_42
        value_44 = local_t2p_l352_a99d0414e6_1
        value_45 = local_t2p_l355_f589554cb5_4
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l356_bd67c8ae33_5
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l363_609a962c3d_42
        value_50 = _Cell(value_49)
        def value_51(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = value_52.clone() if value_52 is not None else None
                value_54 = _Cell(value_53)
                value_55 = capture1._value if not capture1._state else capture1.get()
                value_56 = value_55.clone() if value_55 is not None else None
                value_57 = _Cell(value_56)
                value_58 = capture2._value if not capture2._state else capture2.get()
                value_59 = _Cell(value_58)
                return value_51(value_54, value_57, value_59)
            return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15), (state, capture0, capture1, capture2,))
        value_60 = value_51(value_46, value_48, value_50)
        value_61 = value_60
        def value_62():
            def invoke(argument0, argument1):
                return unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_62()
            return _Function(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2, invoke, clone, state._function_code(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2), (state, ))
        value_63 = value_62()
        value_64 = value_63
        def value_65():
            def invoke(argument0):
                return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053(state, _Cell(argument0))
            def clone():
                return value_65()
            return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053), (state, ))
        value_66 = value_65()
        value_67 = value_66
        value_68 = local_t2p_l363_609a962c3d_42
        value_69 = _Cell(value_68)
        def value_70(capture0):
            def invoke(argument1):
                return unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa(state, capture0, _Cell(argument1))
            def clone():
                value_71 = capture0._value if not capture0._state else capture0.get()
                value_72 = _Cell(value_71)
                return value_70(value_72)
            return _Function(unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa, invoke, clone, state._function_code(unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa), (state, capture0,))
        value_73 = value_70(value_69)
        value_74 = value_73
        def value_75():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_75()
            return _Function(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a, invoke, clone, state._function_code(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a), (state, ))
        value_76 = value_75()
        value_77 = value_76
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_61, value_64, value_67, value_74, value_77,))
        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_44, value_78, True)
        value_80 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_79, True)
        local_t2p_l364_986e6144f4_80 = value_80
        value_82 = local_t2p_l364_986e6144f4_80
        value_83 = value_82.tag
        value_84 = value_83 == 7
        if value_84:
            value_85 = None
            try:
                value_87 = local_t2p_l364_986e6144f4_80
                if value_87.tag != 7:
                    raise PortableFault(1, None)
                value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_86 = value_89
            except PortableFault as value_90:
                value_85 = value_90
                value_86 = None
            if value_85 is not None:
                raise value_85
            value_86._cell(10).value = True
            value_91 = local_t2p_l363_609a962c3d_42
            value_92 = _Cell(value_91)
            value_93 = _Vector([value_92], 1)
            local_t2p_l365_dc11485d25_93 = _Cell(value_93)
            value_95 = local_t2p_l365_dc11485d25_93
            value_96 = value_95
            local_t2p_l366_a68c10f84e_96 = value_96
            value_98 = local_t2p_l354_3cc7795cc5_3
            value_99 = local_t2p_l364_986e6144f4_80
            if value_99.tag != 7:
                raise PortableFault(1, None)
            value_100 = (value_99._payload[0] if type(value_99._payload) is tuple else value_99._payload[0].get())
            value_101 = local_t2p_l366_a68c10f84e_96
            if not isinstance(value_98, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_98.check(state._heap, value_100, 1, "t2p: invalid weak-table handle")
            value_98.set_entry(value_100, value_101)
        else:
            pass
        value_102 = local_t2p_l353_e7ab0aad91_2
        value_103 = local_t2p_l357_942e417ea2_6
        if value_103.tag != 7:
            raise PortableFault(1, None)
        value_104 = (value_103._payload[0] if type(value_103._payload) is tuple else value_103._payload[0].get())
        value_105 = local_t2p_l364_986e6144f4_80
        if not isinstance(value_102, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_102.check(state._heap, value_104, 1, "t2p: invalid weak-table handle")
        value_102.set_entry(value_104, value_105)
        value_106 = local_t2p_l364_986e6144f4_80
        return value_106
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6"
    if not _by_value:
        local_t2p_l431_a3c7a6ae7b_0 = local_t2p_l431_a3c7a6ae7b_0._value if not local_t2p_l431_a3c7a6ae7b_0._state else local_t2p_l431_a3c7a6ae7b_0.get()
        local_t2p_l432_a407c87dff_1 = local_t2p_l432_a407c87dff_1._value if not local_t2p_l432_a407c87dff_1._state else local_t2p_l432_a407c87dff_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6, unit_7dbcdaa0f0fa, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6 = True
    try:
        value_3 = local_t2p_l432_a407c87dff_1
        value_4 = value_3.tag
        value_5 = value_4 == 4
        if value_5:
            value_7 = local_t2p_l432_a407c87dff_1
            if value_7.tag != 4:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_8, True)
            value_6 = value_9
        else:
            value_10 = -(1.0)
            value_6 = value_10
        local_t2p_l433_9754cc4ce1_10 = value_6
        value_12 = local_t2p_l433_9754cc4ce1_10
        value_13 = value_12 < 0.0
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l433_9754cc4ce1_10
            value_16 = local_t2p_l431_a3c7a6ae7b_0
            value_17 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_16, True)
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_15 >= value_21
            value_14 = value_22
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1(state, local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1, local_t2p_l481_b96326ab50_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1"
    if not _by_value:
        local_t2p_l479_05409d6a8c_0 = local_t2p_l479_05409d6a8c_0._value if not local_t2p_l479_05409d6a8c_0._state else local_t2p_l479_05409d6a8c_0.get()
        local_t2p_l480_3616a0eccc_1 = local_t2p_l480_3616a0eccc_1._value if not local_t2p_l480_3616a0eccc_1._state else local_t2p_l480_3616a0eccc_1.get()
        local_t2p_l481_b96326ab50_2 = local_t2p_l481_b96326ab50_2._value if not local_t2p_l481_b96326ab50_2._state else local_t2p_l481_b96326ab50_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_7dbcdaa0f0fa, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1 = True
    try:
        value_4 = local_t2p_l479_05409d6a8c_0
        value_5 = local_t2p_l480_3616a0eccc_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        local_t2p_l482_951451dd01_6 = value_6
        value_8 = local_t2p_l481_b96326ab50_2
        value_9 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_8, 1.0, "Failed to execute 'item' on 'HTMLCollection': ", True)
        value_10 = local_t2p_l481_b96326ab50_2
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = 0.0
        if math.isnan(value_12):
            value_12 = 0
        elif math.isinf(value_12):
            value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
        else:
            value_12 = int(value_12)
        value_13 = int(value_12) & ((1 << 64) - 1)
        if value_13 < 0 or value_13 >= len(value_11.cells):
            raise PortableFault(1, None)
        value_14 = value_11.cells[value_13]
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_14, True)
        local_t2p_l483_22f2ebc3d5_15 = value_15
        value_17 = local_t2p_l482_951451dd01_6
        value_18 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_17, True)
        local_t2p_l484_6f79ce13b2_18 = value_18
        value_20 = local_t2p_l482_951451dd01_6
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
        value_23 = local_t2p_l483_22f2ebc3d5_15
        value_24 = local_t2p_l484_6f79ce13b2_18
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = len(value_25.cells)
        value_27 = int(value_26) & ((1 << 64) - 1)
        value_28 = float(value_27)
        value_29 = value_23 < value_28
        if value_29:
            value_31 = local_t2p_l484_6f79ce13b2_18
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = local_t2p_l483_22f2ebc3d5_15
            value_34 = value_33
            if math.isnan(value_34):
                value_34 = 0
            elif math.isinf(value_34):
                value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
            else:
                value_34 = int(value_34)
            value_35 = int(value_34) & ((1 << 64) - 1)
            if value_35 < 0 or value_35 >= len(value_32.cells):
                raise PortableFault(1, None)
            value_36 = value_32.cells[value_35]
            value_36 = value_36._value if not value_36._state else value_36.get()
            value_30 = value_36
        else:
            value_37 = -(1.0)
            value_30 = value_37
        value_38 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_22, value_30, True)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
