# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_e2e531e0ce = False
def fn_t2p_rt_browser_document_owner_ts_xmlPars_e2e531e0ce(state, local_t2p_l90_7eadb0def4_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_xmlPars_e2e531e0ce"
    if not _by_value:
        local_t2p_l90_7eadb0def4_0 = local_t2p_l90_7eadb0def4_0._value if not local_t2p_l90_7eadb0def4_0._state else local_t2p_l90_7eadb0def4_0.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_e2e531e0ce, unit_1b146fe98089, unit_3e8550d7330a, unit_5178b0ef0274, unit_5573b240bfc1, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_e2e531e0ce:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_2 as unit_5178b0ef0274
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_e2e531e0ce = True
    try:
        value_2 = local_t2p_l90_7eadb0def4_0
        value_3 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_2, "DOMParser", False, True)
        local_t2p_l91_73f9084c56_3 = value_3
        value_5 = local_t2p_l90_7eadb0def4_0
        value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_5, "DOMParser", True, True)
        local_t2p_l92_887e886a3b_6 = value_6
        value_8 = _WeakMap(state._heap)
        local_t2p_l93_bae8f70828_8 = value_8
        value_10 = local_t2p_l91_73f9084c56_3
        value_11 = value_10.tag
        value_12 = value_11 == 7
        if value_12:
            value_13 = None
            try:
                value_15 = local_t2p_l91_73f9084c56_3
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_14 = value_17
            except PortableFault as value_18:
                value_13 = value_18
                value_14 = None
            value_19 = "DOMParser"
            def value_20():
                def invoke(argument0, argument1):
                    return unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_bf4f309d0a(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_20()
                return _Function(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_bf4f309d0a, invoke, clone, state._function_code(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_bf4f309d0a), (state, ))
            value_21 = value_20()
            value_22 = value_21
            value_23 = local_t2p_l93_bae8f70828_8
            value_24 = _Cell(value_23)
            def value_25(capture0):
                def invoke(argument1, argument2):
                    return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ca4add776(state, capture0, _Cell(argument1), _Cell(argument2))
                def clone():
                    value_26 = capture0._value if not capture0._state else capture0.get()
                    value_27 = _Cell(value_26)
                    return value_25(value_27)
                return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ca4add776, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ca4add776), (state, capture0,))
            value_28 = value_25(value_24)
            value_29 = value_28
            value_30 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, "DOMParser", True)
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
            value_33 = value_32
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_19, value_22, value_29, value_33,))
            if value_13 is not None:
                raise value_13
            value_14._cell(6).value = _storage._store_f170232bf178d6(value_14._cell(6).value, value_34)
        else:
            pass
        value_35 = local_t2p_l92_887e886a3b_6
        value_36 = local_t2p_l90_7eadb0def4_0
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l93_bae8f70828_8
        value_39 = _Cell(value_38)
        def value_40(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_28dd8ff6c4(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                value_43 = capture1._value if not capture1._state else capture1.get()
                value_44 = _Cell(value_43)
                return value_40(value_42, value_44)
            return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_28dd8ff6c4, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_28dd8ff6c4), (state, capture0, capture1,))
        value_45 = value_40(value_37, value_39)
        value_46 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_35, "DOMParser.prototype", "parseFromString", "value", value_45, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_78449c43fa = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_78449c43fa(state, local_t2p_l561_b018810c9d_0, local_t2p_l562_5ff29ab6b7_1, local_t2p_l563_4270d02cdb_2, local_t2p_l564_efa1141083_3, local_t2p_l565_579a05e406_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_78449c43fa"
    if not _by_value:
        local_t2p_l561_b018810c9d_0 = local_t2p_l561_b018810c9d_0._value if not local_t2p_l561_b018810c9d_0._state else local_t2p_l561_b018810c9d_0.get()
        local_t2p_l562_5ff29ab6b7_1 = local_t2p_l562_5ff29ab6b7_1._value if not local_t2p_l562_5ff29ab6b7_1._state else local_t2p_l562_5ff29ab6b7_1.get()
        local_t2p_l563_4270d02cdb_2 = local_t2p_l563_4270d02cdb_2._value if not local_t2p_l563_4270d02cdb_2._state else local_t2p_l563_4270d02cdb_2.get()
        local_t2p_l564_efa1141083_3 = local_t2p_l564_efa1141083_3._value if not local_t2p_l564_efa1141083_3._state else local_t2p_l564_efa1141083_3.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_78449c43fa, unit_557cc4ea44b0, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_78449c43fa:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_78449c43fa = True
    try:
        value_6 = local_t2p_l561_b018810c9d_0
        value_7 = local_t2p_l564_efa1141083_3
        value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_7, "Element", True)
        local_t2p_l566_9f1d9cc683_8 = value_8
        value_10 = local_t2p_l566_9f1d9cc683_8
        local_t2p_l567_87123bd059_10 = value_10
        while True:
            value_12 = local_t2p_l567_87123bd059_10
            value_13 = value_12 > 0.0
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l561_b018810c9d_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                value_18 = local_t2p_l567_87123bd059_10
                value_19 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_17, value_18, True)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                local_t2p_l567_87123bd059_10 = value_21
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
        value_22 = local_t2p_l567_87123bd059_10
        value_23 = value_22 < 0.0
        if value_23:
            value_24 = local_t2p_l562_5ff29ab6b7_1
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24.invoke(False, 0.0, 0.0, 0.0, 0.0)
            return value_25
        else:
            pass
        value_26 = local_t2p_l563_4270d02cdb_2
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28.invoke()
        value_30 = local_t2p_l563_4270d02cdb_2
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
        value_33 = local_t2p_l566_9f1d9cc683_8
        if value_32 is None:
            raise PortableFault(1, None)
        value_34 = value_32.invoke(value_33)
        local_t2p_l568_4d938ee070_34 = value_34
        value_36 = local_t2p_l568_4d938ee070_34
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = len(value_37.cells)
        value_39 = int(value_38) & ((1 << 64) - 1)
        value_40 = float(value_39)
        value_41 = value_40 != 1.0
        if value_41:
            value_42 = local_t2p_l561_b018810c9d_0
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
            value_45 = local_t2p_l566_9f1d9cc683_8
            value_46 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_44, value_45, True)
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
            value_49 = "t2p: connected element requires a measured CSS border box: " + value_48
            value_50 = value_49 + " at "
            value_51 = local_t2p_l566_9f1d9cc683_8
            local_t2p_l569_e4066fede4_51 = value_51
            value_53 = local_t2p_l569_e4066fede4_51
            value_54 = value_53 == 0.0
            if value_54:
                value_55 = "0"
            else:
                value_56 = local_t2p_l569_e4066fede4_51
                value_57 = _t2p_float_text(value_56, 64, "Decimal")
                value_55 = value_57
            value_58 = value_55
            value_59 = value_50 + value_58
            value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_59, True)
            return value_60
        else:
            pass
        value_61 = local_t2p_l568_4d938ee070_34
        if value_61 is None:
            raise PortableFault(1, None)
        value_62 = value_61._value if not value_61._state else value_61.get()
        value_63 = 0.0
        if math.isnan(value_63):
            value_63 = 0
        elif math.isinf(value_63):
            value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
        else:
            value_63 = int(value_63)
        value_64 = int(value_63) & ((1 << 64) - 1)
        if value_64 < 0 or value_64 >= len(value_62.cells):
            raise PortableFault(1, None)
        value_65 = value_62.cells[value_64]
        value_65 = value_65._value if not value_65._state else value_65.get()
        local_t2p_l570_031a6232cd_65 = value_65
        value_67 = local_t2p_l562_5ff29ab6b7_1
        value_68 = local_t2p_l570_031a6232cd_65
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
        value_71 = local_t2p_l570_031a6232cd_65
        if value_71 is None:
            raise PortableFault(1, None)
        value_72 = value_71._value if not value_71._state else value_71.get()
        value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
        value_74 = local_t2p_l570_031a6232cd_65
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
        value_77 = local_t2p_l570_031a6232cd_65
        if value_77 is None:
            raise PortableFault(1, None)
        value_78 = value_77._value if not value_77._state else value_77.get()
        value_79 = (value_78._fields[3].get() if value_78._addressed & (1 << 3) else value_78._fields[3])
        if value_67 is None:
            raise PortableFault(1, None)
        value_80 = value_67.invoke(False, value_70, value_73, value_76, value_79)
        return value_80
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
