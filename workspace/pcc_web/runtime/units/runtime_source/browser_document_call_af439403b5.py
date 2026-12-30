# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778 = False
def fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
    global _linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778, unit_09f79c5009ca, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_de618a50001c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778 = True
    try:
        value_4 = local_t2p_l1_135d58562b_1
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_4, True)
        value_6 = local_t2p_l1_135d58562b_1
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_6, True)
        value_8 = local_t2p_l1_135d58562b_1
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8, True)
        value_10 = local_t2p_l2_2f5406a576_2
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_10, True)
        local_t2p_l3_4724bf89c3_11 = value_11
        value_13 = local_t2p_l0_f2d30b3280_0
        def value_14():
            def invoke(argument0):
                return fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e(state, _Cell(argument0))
            def clone():
                return value_14()
            return _Function(fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e, invoke, clone, state._function_code(fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e), (state, ))
        value_15 = value_14()
        def value_16():
            def invoke(argument0):
                return fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812(state, _Cell(argument0))
            def clone():
                return value_16()
            return _Function(fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812, invoke, clone, state._function_code(fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812), (state, ))
        value_17 = value_16()
        value_18 = unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83(state, value_13, value_15, value_17, True)
        local_t2p_l4_683efe3e44_18 = value_18
        value_20 = None
        try:
            try:
                value_22 = local_t2p_l3_4724bf89c3_11
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_24 = local_t2p_l4_683efe3e44_18
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                value_29 = _Cell(value_28)
                value_30 = local_t2p_l4_683efe3e44_18
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                value_33 = _Cell(value_32)
                value_34 = _Vector([value_29, value_33], 2)
                local_t2p_l5_b0cb50bf84_34 = _Cell(value_34)
                value_36 = local_t2p_l5_b0cb50bf84_34
                value_37 = value_36
                value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_22, value_23, value_37, True)
                raise _Return(value_38)
            except _Thrown as value_21:
                raise
        except BaseException as value_21:
            value_20 = value_21
        if not isinstance(value_20, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_20):
                    value_39 = local_t2p_l4_683efe3e44_18
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = (value_40._fields[16].get() if value_40._addressed & (1 << 16) else value_40._fields[16])
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.invoke()
            except BaseException as value_21:
                value_20 = value_21
        if value_20 is not None:
            raise value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e(state, local_t2p_l6_67104717c4_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
    try:
        value_2 = local_t2p_l6_67104717c4_0
        raise _Thrown("_exception_e18b50ad06c684", value_2, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812 = False
def fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812(state, local_t2p_l7_cf2c831fd4_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    global _linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812 = True
    try:
        value_2 = local_t2p_l7_cf2c831fd4_0
        value_3 = value_2 == "Object"
        if value_3:
            value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
            return value_4
        else:
            pass
        value_5 = local_t2p_l7_cf2c831fd4_0
        value_6 = value_5 == "Reflect"
        if value_6:
            value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641(state)
            return value_7
        else:
            pass
        value_8 = local_t2p_l7_cf2c831fd4_0
        value_9 = "t2p: browser component global requires independent admission: " + value_8
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
