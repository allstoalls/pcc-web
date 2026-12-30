# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644 = False
def fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
        local_t2p_l40_8779ef86a9_2 = local_t2p_l40_8779ef86a9_2._value if not local_t2p_l40_8779ef86a9_2._state else local_t2p_l40_8779ef86a9_2.get()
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
    try:
        value_4 = local_t2p_l38_1ba6fabe56_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l39_f5e4bdac94_1
        value_7 = _Cell(value_6)
        def value_8(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                value_11 = capture1._value if not capture1._state else capture1.get()
                value_12 = _Cell(value_11)
                return value_8(value_10, value_12)
            return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e), (state, capture0, capture1,))
        value_13 = value_8(value_5, value_7)
        local_t2p_l41_2e65edf862_13 = value_13
        value_15 = local_t2p_l40_8779ef86a9_2
        value_16 = local_t2p_l38_1ba6fabe56_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l39_f5e4bdac94_1
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1):
            def invoke(argument2):
                return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _Cell(value_23)
                return value_20(value_22, value_24)
            return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e), (state, capture0, capture1,))
        value_25 = value_20(value_17, value_19)
        value_26 = value_25
        value_27 = local_t2p_l41_2e65edf862_13
        value_28 = value_27
        value_29 = local_t2p_l38_1ba6fabe56_0
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l39_f5e4bdac94_1
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1):
            def invoke(argument2):
                return unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                value_36 = capture1._value if not capture1._state else capture1.get()
                value_37 = _Cell(value_36)
                return value_33(value_35, value_37)
            return _Function(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e, invoke, clone, state._function_code(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e), (state, capture0, capture1,))
        value_38 = value_33(value_30, value_32)
        value_39 = value_38
        value_40 = local_t2p_l38_1ba6fabe56_0
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l39_f5e4bdac94_1
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1):
            def invoke(argument2):
                return unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                return value_44(value_46, value_48)
            return _Function(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87, invoke, clone, state._function_code(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87), (state, capture0, capture1,))
        value_49 = value_44(value_41, value_43)
        value_50 = value_49
        value_51 = local_t2p_l41_2e65edf862_13
        value_52 = _Cell(value_51)
        def value_53(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_54 = capture0._value if not capture0._state else capture0.get()
                value_55 = value_54.clone() if value_54 is not None else None
                value_56 = _Cell(value_55)
                return value_53(value_56)
            return _Function(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9, invoke, clone, state._function_code(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9), (state, capture0,))
        value_57 = value_53(value_52)
        value_58 = value_57
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_26, value_28, value_39, value_50, value_58,))
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_15, value_59, True)
        value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_60, True)
        local_t2p_l42_cf6373f4d7_61 = value_61
        value_63 = local_t2p_l42_cf6373f4d7_61
        value_64 = value_63.tag
        value_65 = value_64 == 7
        if value_65:
            value_66 = None
            try:
                value_68 = local_t2p_l42_cf6373f4d7_61
                if value_68.tag != 7:
                    raise PortableFault(1, None)
                value_69 = (value_68._payload[0] if type(value_68._payload) is tuple else value_68._payload[0].get())
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_67 = value_70
            except PortableFault as value_71:
                value_66 = value_71
                value_67 = None
            if value_66 is not None:
                raise value_66
            value_67._cell(10).value = True
        else:
            pass
        value_72 = local_t2p_l42_cf6373f4d7_61
        return value_72
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e = False
def fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e(state, local_t2p_l77_93acd82ba8_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e = True
    try:
        value_2 = local_t2p_l77_93acd82ba8_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = value_4 < 0.0
        if value_5:
            value_7 = local_t2p_l77_93acd82ba8_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
            value_6 = value_9
        else:
            value_10 = local_t2p_l77_93acd82ba8_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
            value_15 = local_t2p_l77_93acd82ba8_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
            value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_17, True)
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
            value_6 = value_20
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd = False
def fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd(state, local_t2p_l101_11840e347f_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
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
    try:
        value_2 = local_t2p_l101_11840e347f_0
        value_3 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_2, "NamedNodeMap", True, True)
        local_t2p_l102_cfdbf1cea5_3 = value_3
        value_5 = local_t2p_l101_11840e347f_0
        value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_5, "Attr", True, True)
        local_t2p_l103_c6600a5705_6 = value_6
        value_8 = _WeakMap(state._heap)
        local_t2p_l104_7e36effbcb_8 = value_8
        value_10 = _WeakMap(state._heap)
        local_t2p_l105_94afa48e74_10 = value_10
        value_12 = _WeakMap(state._heap)
        local_t2p_l106_ce297db04e_12 = value_12
        value_14 = _WeakMap(state._heap)
        local_t2p_l107_4e12ac27c8_14 = value_14
        value_16 = local_t2p_l105_94afa48e74_10
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1):
                return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950(state, capture0, _Cell(argument1))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950), (state, capture0,))
        value_21 = value_18(value_17)
        local_t2p_l108_d9cd7b3475_21 = value_21
        value_23 = local_t2p_l103_c6600a5705_6
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l106_ce297db04e_12
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l107_4e12ac27c8_14
        value_28 = _Cell(value_27)
        def value_29(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                value_32 = _Cell(value_31)
                value_33 = capture1._value if not capture1._state else capture1.get()
                value_34 = _Cell(value_33)
                value_35 = capture2._value if not capture2._state else capture2.get()
                value_36 = _Cell(value_35)
                return value_29(value_32, value_34, value_36)
            return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990), (state, capture0, capture1, capture2,))
        value_37 = value_29(value_24, value_26, value_28)
        local_t2p_l109_9cb708f1bd_37 = value_37
        value_39 = local_t2p_l109_9cb708f1bd_37
        value_40 = _Cell(value_39)
        def value_41(capture0):
            def invoke(argument1, argument2):
                return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = value_42.clone() if value_42 is not None else None
                value_44 = _Cell(value_43)
                return value_41(value_44)
            return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa), (state, capture0,))
        value_45 = value_41(value_40)
        local_t2p_l110_ea352cdc7a_45 = value_45
        value_47 = local_t2p_l101_11840e347f_0
        value_48 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_47, "Element", True, True)
        value_49 = local_t2p_l101_11840e347f_0
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l102_cfdbf1cea5_3
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l104_7e36effbcb_8
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l105_94afa48e74_10
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l109_9cb708f1bd_37
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l110_ea352cdc7a_45
        value_60 = _Cell(value_59)
        def value_61(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7):
                return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _Cell(value_62)
                value_64 = capture1._value if not capture1._state else capture1.get()
                value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                value_66 = _Cell(value_65)
                value_67 = capture2._value if not capture2._state else capture2.get()
                value_68 = _Cell(value_67)
                value_69 = capture3._value if not capture3._state else capture3.get()
                value_70 = _Cell(value_69)
                value_71 = capture4._value if not capture4._state else capture4.get()
                value_72 = value_71.clone() if value_71 is not None else None
                value_73 = _Cell(value_72)
                value_74 = capture5._value if not capture5._state else capture5.get()
                value_75 = value_74.clone() if value_74 is not None else None
                value_76 = _Cell(value_75)
                return value_61(value_63, value_66, value_68, value_70, value_73, value_76)
            return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_77 = value_61(value_50, value_52, value_54, value_56, value_58, value_60)
        value_78 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_48, "Element.prototype", "attributes", "get", value_77, True)
        value_79 = local_t2p_l102_cfdbf1cea5_3
        value_80 = local_t2p_l108_d9cd7b3475_21
        value_81 = _Cell(value_80)
        def value_82(capture0):
            def invoke(argument1, argument2):
                return unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_83 = capture0._value if not capture0._state else capture0.get()
                value_84 = value_83.clone() if value_83 is not None else None
                value_85 = _Cell(value_84)
                return value_82(value_85)
            return _Function(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463, invoke, clone, state._function_code(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463), (state, capture0,))
        value_86 = value_82(value_81)
        value_87 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_79, "NamedNodeMap.prototype", "length", "get", value_86, True)
        value_88 = local_t2p_l102_cfdbf1cea5_3
        value_89 = local_t2p_l108_d9cd7b3475_21
        value_90 = _Cell(value_89)
        value_91 = local_t2p_l109_9cb708f1bd_37
        value_92 = _Cell(value_91)
        def value_93(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_94 = capture0._value if not capture0._state else capture0.get()
                value_95 = value_94.clone() if value_94 is not None else None
                value_96 = _Cell(value_95)
                value_97 = capture1._value if not capture1._state else capture1.get()
                value_98 = value_97.clone() if value_97 is not None else None
                value_99 = _Cell(value_98)
                return value_93(value_96, value_99)
            return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff), (state, capture0, capture1,))
        value_100 = value_93(value_90, value_92)
        value_101 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_88, "NamedNodeMap.prototype", "item", "value", value_100, True)
        value_102 = local_t2p_l102_cfdbf1cea5_3
        value_103 = local_t2p_l108_d9cd7b3475_21
        value_104 = _Cell(value_103)
        value_105 = local_t2p_l110_ea352cdc7a_45
        value_106 = _Cell(value_105)
        def value_107(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_108 = capture0._value if not capture0._state else capture0.get()
                value_109 = value_108.clone() if value_108 is not None else None
                value_110 = _Cell(value_109)
                value_111 = capture1._value if not capture1._state else capture1.get()
                value_112 = value_111.clone() if value_111 is not None else None
                value_113 = _Cell(value_112)
                return value_107(value_110, value_113)
            return _Function(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0, invoke, clone, state._function_code(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0), (state, capture0, capture1,))
        value_114 = value_107(value_104, value_106)
        value_115 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_102, "NamedNodeMap.prototype", "getNamedItem", "value", value_114, True)
        value_116 = local_t2p_l102_cfdbf1cea5_3
        value_117 = value_116.tag
        value_118 = value_117 == 7
        if value_118:
            local_t2p_l111_90fcc95819_118 = 0.0
            while True:
                value_120 = local_t2p_l111_90fcc95819_118
                value_121 = local_t2p_l102_cfdbf1cea5_3
                if value_121.tag != 7:
                    raise PortableFault(1, None)
                value_122 = (value_121._payload[0] if type(value_121._payload) is tuple else value_121._payload[0].get())
                if value_122 is None:
                    raise PortableFault(1, None)
                value_123 = value_122._value if not value_122._state else value_122.get()
                value_124 = (value_123._fields[3].get() if value_123._addressed & (1 << 3) else value_123._fields[3])
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_126 = len(value_125.cells)
                value_127 = int(value_126) & ((1 << 64) - 1)
                value_128 = float(value_127)
                value_129 = value_120 < value_128
                value_130 = value_129
                if not value_130:
                    break
                try:
                    value_131 = local_t2p_l102_cfdbf1cea5_3
                    if value_131.tag != 7:
                        raise PortableFault(1, None)
                    value_132 = (value_131._payload[0] if type(value_131._payload) is tuple else value_131._payload[0].get())
                    if value_132 is None:
                        raise PortableFault(1, None)
                    value_133 = value_132._value if not value_132._state else value_132.get()
                    value_134 = (value_133._fields[3].get() if value_133._addressed & (1 << 3) else value_133._fields[3])
                    if value_134 is None:
                        raise PortableFault(1, None)
                    value_135 = value_134._value if not value_134._state else value_134.get()
                    value_136 = local_t2p_l111_90fcc95819_118
                    value_137 = value_136
                    if math.isnan(value_137):
                        value_137 = 0
                    elif math.isinf(value_137):
                        value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                    else:
                        value_137 = int(value_137)
                    value_138 = int(value_137) & ((1 << 64) - 1)
                    if value_138 < 0 or value_138 >= len(value_135.cells):
                        raise PortableFault(1, None)
                    value_139 = value_135.cells[value_138]
                    value_139 = value_139._value if not value_139._state else value_139.get()
                    local_t2p_l112_d2555c70f0_139 = value_139
                    value_141 = local_t2p_l112_d2555c70f0_139
                    if value_141 is None:
                        raise PortableFault(1, None)
                    value_142 = value_141._value if not value_141._state else value_141.get()
                    value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
                    value_144 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
                    value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_143, value_144, True)
                    if value_145:
                        value_146 = None
                        try:
                            value_148 = local_t2p_l112_d2555c70f0_139
                            if value_148 is None:
                                raise PortableFault(1, None)
                            value_149 = value_148._value if not value_148._state else value_148.get()
                            value_147 = value_149
                        except PortableFault as value_150:
                            value_146 = value_150
                            value_147 = None
                        value_151 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
                        value_151 = value_151._value if not value_151._state else value_151.get()
                        value_152 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_151, True)
                        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_152, "values", True)
                        if value_146 is not None:
                            raise value_146
                        value_147._cell(1).value = value_153
                        value_154 = None
                        try:
                            value_156 = local_t2p_l112_d2555c70f0_139
                            if value_156 is None:
                                raise PortableFault(1, None)
                            value_157 = value_156._value if not value_156._state else value_156.get()
                            value_155 = value_157
                        except PortableFault as value_158:
                            value_154 = value_158
                            value_155 = None
                        if value_154 is not None:
                            raise value_154
                        value_155._cell(8).value = ""
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_159 = local_t2p_l111_90fcc95819_118
                    value_160 = value_159 + 1.0
                    local_t2p_l111_90fcc95819_118 = value_160
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_161 = [_Cell(item) for item in ("namespaceURI", "prefix", "localName", "name", "value", "ownerElement", "specified",)]
        value_162 = _Vector(value_161, 7)
        local_t2p_l113_2af19f2002_162 = _Cell(value_162)
        value_164 = local_t2p_l113_2af19f2002_162
        value_165 = value_164
        local_t2p_l114_c1b047f1d0_165 = value_165
        local_t2p_l115_7d3eede67d_166 = 0.0
        while True:
            value_168 = local_t2p_l115_7d3eede67d_166
            value_169 = local_t2p_l114_c1b047f1d0_165
            if value_169 is None:
                raise PortableFault(1, None)
            value_170 = value_169._value if not value_169._state else value_169.get()
            value_171 = len(value_170.cells)
            value_172 = int(value_171) & ((1 << 64) - 1)
            value_173 = float(value_172)
            value_174 = value_168 < value_173
            value_175 = value_174
            if not value_175:
                break
            try:
                value_176 = local_t2p_l114_c1b047f1d0_165
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176._value if not value_176._state else value_176.get()
                value_178 = local_t2p_l115_7d3eede67d_166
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
                value_181 = value_177.cells[value_180]
                value_181 = value_181._value if not value_181._state else value_181.get()
                local_t2p_l116_1b5eaeac14_181 = value_181
                value_183 = local_t2p_l103_c6600a5705_6
                value_184 = local_t2p_l116_1b5eaeac14_181
                value_185 = local_t2p_l106_ce297db04e_12
                value_186 = _Cell(value_185)
                value_187 = local_t2p_l107_4e12ac27c8_14
                value_188 = _Cell(value_187)
                value_189 = local_t2p_l116_1b5eaeac14_181
                value_190 = _Cell(value_189)
                def value_191(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_192 = capture0._value if not capture0._state else capture0.get()
                        value_193 = _Cell(value_192)
                        value_194 = capture1._value if not capture1._state else capture1.get()
                        value_195 = _Cell(value_194)
                        value_196 = capture2._value if not capture2._state else capture2.get()
                        value_197 = _Cell(value_196)
                        return value_191(value_193, value_195, value_197)
                    return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14), (state, capture0, capture1, capture2,))
                value_198 = value_191(value_186, value_188, value_190)
                value_199 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_183, "Attr.prototype", value_184, "get", value_198, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_200 = local_t2p_l115_7d3eede67d_166
                value_201 = value_200 + 1.0
                local_t2p_l115_7d3eede67d_166 = value_201
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5"
    if not _by_value:
        local_t2p_l263_8a9df07565_0 = local_t2p_l263_8a9df07565_0._value if not local_t2p_l263_8a9df07565_0._state else local_t2p_l263_8a9df07565_0.get()
        local_t2p_l264_f5e4a8caf5_1 = local_t2p_l264_f5e4a8caf5_1._value if not local_t2p_l264_f5e4a8caf5_1._state else local_t2p_l264_f5e4a8caf5_1.get()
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
    try:
        value_3 = local_t2p_l264_f5e4a8caf5_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l265_b22032509d_4 = value_4
        value_6 = local_t2p_l264_f5e4a8caf5_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 1.0, True)
        local_t2p_l266_fee92970db_7 = value_7
        value_9 = local_t2p_l265_b22032509d_4
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_9, True)
        value_11 = not (value_10)
        if value_11:
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "The callback provided is not a function.", True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l263_8a9df07565_0
        value_14 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_13, True)
        value_15 = fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e(state, value_14, True)
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        local_t2p_l267_652bd99482_19 = value_19
        local_t2p_l268_7121389634_20 = 0.0
        while True:
            value_22 = local_t2p_l268_7121389634_20
            value_23 = local_t2p_l267_652bd99482_19
            value_24 = value_22 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l263_8a9df07565_0
                value_27 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_26, True)
                value_28 = fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e(state, value_27, True)
                local_t2p_l269_2fffba3d24_28 = value_28
                value_30 = local_t2p_l268_7121389634_20
                value_31 = local_t2p_l269_2fffba3d24_28
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_30 < value_35
                if value_36:
                    value_37 = local_t2p_l265_b22032509d_4
                    value_38 = local_t2p_l266_fee92970db_7
                    value_39 = local_t2p_l263_8a9df07565_0
                    value_40 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_39, True)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                    value_43 = local_t2p_l269_2fffba3d24_28
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = local_t2p_l268_7121389634_20
                    value_46 = value_45
                    if math.isnan(value_46):
                        value_46 = 0
                    elif math.isinf(value_46):
                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                    else:
                        value_46 = int(value_46)
                    value_47 = int(value_46) & ((1 << 64) - 1)
                    if value_47 < 0 or value_47 >= len(value_44.cells):
                        raise PortableFault(1, None)
                    value_48 = value_44.cells[value_47]
                    value_48 = value_48._value if not value_48._state else value_48.get()
                    value_49 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_42, value_48, True)
                    value_50 = _Cell(value_49)
                    value_51 = local_t2p_l268_7121389634_20
                    value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_51, True)
                    value_53 = _Cell(value_52)
                    value_54 = local_t2p_l263_8a9df07565_0
                    value_55 = _Cell(value_54)
                    value_56 = _Vector([value_50, value_53, value_55], 3)
                    local_t2p_l270_e75ef8568a_56 = _Cell(value_56)
                    value_58 = local_t2p_l270_e75ef8568a_56
                    value_59 = value_58
                    value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_37, value_38, value_59, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_61 = local_t2p_l268_7121389634_20
                value_62 = value_61 + 1.0
                local_t2p_l268_7121389634_20 = value_62
            except _Continue:
                continue
            except _Break:
                break
        value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_63
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92(state, local_t2p_l302_10e8864d93_0, local_t2p_l303_3e82642130_1, local_t2p_l304_f7bf752b09_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92"
    if not _by_value:
        local_t2p_l302_10e8864d93_0 = local_t2p_l302_10e8864d93_0._value if not local_t2p_l302_10e8864d93_0._state else local_t2p_l302_10e8864d93_0.get()
        local_t2p_l303_3e82642130_1 = local_t2p_l303_3e82642130_1._value if not local_t2p_l303_3e82642130_1._state else local_t2p_l303_3e82642130_1.get()
        local_t2p_l304_f7bf752b09_2 = local_t2p_l304_f7bf752b09_2._value if not local_t2p_l304_f7bf752b09_2._state else local_t2p_l304_f7bf752b09_2.get()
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
    try:
        value_4 = local_t2p_l302_10e8864d93_0
        value_5 = local_t2p_l303_3e82642130_1
        value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_4, value_5, "Document", True)
        value_7 = local_t2p_l304_f7bf752b09_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_11 == 0.0
        if value_12:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: direct document title setter needs its missing-argument protocol", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l304_f7bf752b09_2
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = 0.0
        if math.isnan(value_16):
            value_16 = 0
        elif math.isinf(value_16):
            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
        else:
            value_16 = int(value_16)
        value_17 = int(value_16) & ((1 << 64) - 1)
        if value_17 < 0 or value_17 >= len(value_15.cells):
            raise PortableFault(1, None)
        value_18 = value_15.cells[value_17]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_18, "Failed to set the 'title' property on 'Document': ", True)
        local_t2p_l305_b60955803d_19 = value_19
        value_21 = local_t2p_l302_10e8864d93_0
        value_22 = unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847(state, value_21, 0.0, True)
        local_t2p_l306_e215249c92_22 = value_22
        value_24 = local_t2p_l306_e215249c92_22
        value_25 = value_24 < 0.0
        if value_25:
            value_26 = local_t2p_l302_10e8864d93_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
            value_29 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_28, 0.0, "html", True)
            local_t2p_l307_165bfd6498_29 = value_29
            value_31 = local_t2p_l307_165bfd6498_29
            value_32 = value_31 < 0.0
            if value_32:
                value_34 = -(1.0)
                value_33 = value_34
            else:
                value_35 = local_t2p_l302_10e8864d93_0
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                value_38 = local_t2p_l307_165bfd6498_29
                value_39 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_37, value_38, "head", True)
                value_33 = value_39
            local_t2p_l308_3e54626ab3_39 = value_33
            value_41 = local_t2p_l308_3e54626ab3_39
            value_42 = value_41 < 0.0
            if value_42:
                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                return value_43
            else:
                pass
            value_44 = local_t2p_l302_10e8864d93_0
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
            value_47 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, value_46, "title", "http://www.w3.org/1999/xhtml", True)
            local_t2p_l306_e215249c92_22 = value_47
            value_48 = local_t2p_l302_10e8864d93_0
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
            value_51 = local_t2p_l308_3e54626ab3_39
            value_52 = local_t2p_l306_e215249c92_22
            value_53 = -(1.0)
            value_54 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf(state, value_50, value_51, value_52, value_53, True)
        else:
            pass
        value_55 = local_t2p_l302_10e8864d93_0
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
        value_58 = local_t2p_l306_e215249c92_22
        value_59 = local_t2p_l305_b60955803d_19
        value_60 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2(state, value_57, value_58, value_59, True)
        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_61
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990(state, local_t2p_l314_1c638b37ab_0, local_t2p_l315_124c45f2b1_1, local_t2p_l316_152145f1e3_2, local_t2p_l317_421895d534_3, local_t2p_l318_9016ab678c_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990"
    if not _by_value:
        local_t2p_l314_1c638b37ab_0 = local_t2p_l314_1c638b37ab_0._value if not local_t2p_l314_1c638b37ab_0._state else local_t2p_l314_1c638b37ab_0.get()
        local_t2p_l315_124c45f2b1_1 = local_t2p_l315_124c45f2b1_1._value if not local_t2p_l315_124c45f2b1_1._state else local_t2p_l315_124c45f2b1_1.get()
        local_t2p_l316_152145f1e3_2 = local_t2p_l316_152145f1e3_2._value if not local_t2p_l316_152145f1e3_2._state else local_t2p_l316_152145f1e3_2.get()
        local_t2p_l317_421895d534_3 = local_t2p_l317_421895d534_3._value if not local_t2p_l317_421895d534_3._state else local_t2p_l317_421895d534_3.get()
        local_t2p_l318_9016ab678c_4 = local_t2p_l318_9016ab678c_4._value if not local_t2p_l318_9016ab678c_4._state else local_t2p_l318_9016ab678c_4.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990, unit_a3d24487e414, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9474fd2990 = True
    try:
        value_6 = local_t2p_l317_421895d534_3
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
        local_t2p_l319_55f9447d0a_10 = value_10
        value_12 = local_t2p_l318_9016ab678c_4
        value_13 = value_12 < 0.0
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l318_9016ab678c_4
            value_16 = local_t2p_l319_55f9447d0a_10
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_15 >= value_20
            value_14 = value_21
        if value_14:
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_22
        else:
            pass
        value_23 = local_t2p_l319_55f9447d0a_10
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = local_t2p_l318_9016ab678c_4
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
        value_28 = value_24.cells[value_27]
        value_28 = value_28._value if not value_28._state else value_28.get()
        local_t2p_l320_011cf9de93_28 = value_28
        value_30 = local_t2p_l315_124c45f2b1_1
        value_31 = local_t2p_l320_011cf9de93_28
        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        if not isinstance(value_30, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_30.check(state._heap, value_31, 1, "t2p: invalid weak-table handle")
        value_33 = value_30.entries.get(id(value_31))
        if value_33 is None:
            value_34 = value_32
        else:
            value_34 = value_33[1]
        value_35 = value_34
        local_t2p_l321_fbd27d887b_35 = value_35
        value_37 = local_t2p_l321_fbd27d887b_35
        value_38 = value_37.tag
        value_39 = value_38 != 0
        if value_39:
            value_40 = local_t2p_l321_fbd27d887b_35
            return value_40
        else:
            pass
        value_41 = local_t2p_l314_1c638b37ab_0
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_41, value_42, True)
        value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_43, True)
        local_t2p_l322_de35ee4485_44 = value_44
        value_46 = local_t2p_l322_de35ee4485_44
        value_47 = value_46.tag
        value_48 = value_47 == 7
        if value_48:
            value_49 = None
            try:
                value_51 = local_t2p_l322_de35ee4485_44
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_50 = value_53
            except PortableFault as value_54:
                value_49 = value_54
                value_50 = None
            if value_49 is not None:
                raise value_49
            value_50._cell(10).value = True
            value_55 = local_t2p_l320_011cf9de93_28
            value_56 = local_t2p_l317_421895d534_3
            value_57 = unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_Attrib_162fc9de7c(value_55, value_56)
            local_t2p_l323_ed570822ba_57 = _Cell(value_57)
            value_59 = local_t2p_l323_ed570822ba_57
            value_60 = value_59
            value_61 = _Cell(value_60)
            value_62 = _Vector([value_61], 1)
            local_t2p_l324_b4cf9a5979_62 = _Cell(value_62)
            value_64 = local_t2p_l324_b4cf9a5979_62
            value_65 = value_64
            local_t2p_l325_70cef00322_65 = value_65
            value_67 = local_t2p_l316_152145f1e3_2
            value_68 = local_t2p_l322_de35ee4485_44
            if value_68.tag != 7:
                raise PortableFault(1, None)
            value_69 = (value_68._payload[0] if type(value_68._payload) is tuple else value_68._payload[0].get())
            value_70 = local_t2p_l325_70cef00322_65
            if not isinstance(value_67, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_67.check(state._heap, value_69, 1, "t2p: invalid weak-table handle")
            value_67.set_entry(value_69, value_70)
        else:
            pass
        value_71 = local_t2p_l315_124c45f2b1_1
        value_72 = local_t2p_l320_011cf9de93_28
        value_73 = local_t2p_l322_de35ee4485_44
        if not isinstance(value_71, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_71.check(state._heap, value_72, 1, "t2p: invalid weak-table handle")
        value_71.set_entry(value_72, value_73)
        value_74 = local_t2p_l322_de35ee4485_44
        return value_74
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
