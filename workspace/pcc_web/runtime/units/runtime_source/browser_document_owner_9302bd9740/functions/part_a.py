# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b = False
def fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b, unit_01f1acaed127, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b = True
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l1_135d58562b_1
        value_6 = _Cell(value_5)
        def value_7(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _Cell(value_8)
                value_10 = capture1._value if not capture1._state else capture1.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                return value_7(value_9, value_12)
            return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91), (state, capture0, capture1,))
        value_13 = value_7(value_4, value_6)
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "structuredClone", 1.0, "function structuredClone() { [native code] }", False, True, value_13, True)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a976d87d06 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_a976d87d06(state, local_t2p_l343_a5205c3b57_0, local_t2p_l344_14dfc5db96_1, local_t2p_l345_3f7dd99a61_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_a976d87d06"
    if not _by_value:
        local_t2p_l343_a5205c3b57_0 = local_t2p_l343_a5205c3b57_0._value if not local_t2p_l343_a5205c3b57_0._state else local_t2p_l343_a5205c3b57_0.get()
        local_t2p_l344_14dfc5db96_1 = local_t2p_l344_14dfc5db96_1._value if not local_t2p_l344_14dfc5db96_1._state else local_t2p_l344_14dfc5db96_1.get()
        local_t2p_l345_3f7dd99a61_2 = local_t2p_l345_3f7dd99a61_2._value if not local_t2p_l345_3f7dd99a61_2._state else local_t2p_l345_3f7dd99a61_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a976d87d06, unit_e5b6bd546569
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a976d87d06:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a976d87d06 = True
    try:
        value_4 = local_t2p_l345_3f7dd99a61_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_4._value = True
        value_4._state = 0
        value_5 = local_t2p_l344_14dfc5db96_1
        value_6 = _Vector([], 0)
        local_t2p_l346_6915abd1f2_6 = _Cell(value_6)
        value_8 = local_t2p_l346_6915abd1f2_6
        value_9 = value_8
        if value_5 is None:
            raise PortableFault(1, None)
        value_5._value = value_9
        value_5._state = 0
        value_10 = None
        try:
            value_12 = local_t2p_l343_a5205c3b57_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_11 = value_15
        except PortableFault as value_16:
            value_10 = value_16
            value_11 = None
        def value_17():
            def invoke(argument0):
                return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c156fa252(state, _Cell(argument0))
            def clone():
                return value_17()
            return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c156fa252, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c156fa252), (state, ))
        value_18 = value_17()
        if value_10 is not None:
            raise value_10
        value_11._cell(0).value = value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51963d9dfd = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_51963d9dfd(state, local_t2p_l457_5c93c63624_0, local_t2p_l458_738c2d6f83_1, local_t2p_l459_f025a8fe43_2, local_t2p_l460_9b507ad7c4_3, local_t2p_l461_2459c399db_4, local_t2p_l462_8dbc4a143e_5, local_t2p_l463_04970c883d_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_51963d9dfd"
    if not _by_value:
        local_t2p_l457_5c93c63624_0 = local_t2p_l457_5c93c63624_0._value if not local_t2p_l457_5c93c63624_0._state else local_t2p_l457_5c93c63624_0.get()
        local_t2p_l458_738c2d6f83_1 = local_t2p_l458_738c2d6f83_1._value if not local_t2p_l458_738c2d6f83_1._state else local_t2p_l458_738c2d6f83_1.get()
        local_t2p_l459_f025a8fe43_2 = local_t2p_l459_f025a8fe43_2._value if not local_t2p_l459_f025a8fe43_2._state else local_t2p_l459_f025a8fe43_2.get()
        local_t2p_l460_9b507ad7c4_3 = local_t2p_l460_9b507ad7c4_3._value if not local_t2p_l460_9b507ad7c4_3._state else local_t2p_l460_9b507ad7c4_3.get()
        local_t2p_l461_2459c399db_4 = local_t2p_l461_2459c399db_4._value if not local_t2p_l461_2459c399db_4._state else local_t2p_l461_2459c399db_4.get()
        local_t2p_l462_8dbc4a143e_5 = local_t2p_l462_8dbc4a143e_5._value if not local_t2p_l462_8dbc4a143e_5._state else local_t2p_l462_8dbc4a143e_5.get()
        local_t2p_l463_04970c883d_6 = local_t2p_l463_04970c883d_6._value if not local_t2p_l463_04970c883d_6._state else local_t2p_l463_04970c883d_6.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51963d9dfd, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51963d9dfd:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51963d9dfd = True
    try:
        value_8 = local_t2p_l457_5c93c63624_0
        value_9 = local_t2p_l462_8dbc4a143e_5
        value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_8, value_9, "Element", True)
        local_t2p_l464_06b95a23fa_10 = value_10
        local_t2p_l465_674f3ec0aa_11 = 0.0
        local_t2p_l466_b2a921a891_12 = 0.0
        local_t2p_l467_77efe3b9a4_13 = 0.0
        value_15 = local_t2p_l463_04970c883d_6
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = value_19 >= 2.0
        if value_20:
            value_21 = local_t2p_l460_9b507ad7c4_3
            value_22 = local_t2p_l463_04970c883d_6
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = 0.0
            if math.isnan(value_24):
                value_24 = 0
            elif math.isinf(value_24):
                value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
            else:
                value_24 = int(value_24)
            value_25 = int(value_24) & ((1 << 64) - 1)
            if value_25 < 0 or value_25 >= len(value_23.cells):
                raise PortableFault(1, None)
            value_26 = value_23.cells[value_25]
            value_26 = value_26._value if not value_26._state else value_26.get()
            if value_21 is None:
                raise PortableFault(1, None)
            value_27 = value_21.invoke(value_26)
            local_t2p_l465_674f3ec0aa_11 = value_27
            value_28 = local_t2p_l460_9b507ad7c4_3
            value_29 = local_t2p_l463_04970c883d_6
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = 1.0
            if math.isnan(value_31):
                value_31 = 0
            elif math.isinf(value_31):
                value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
            else:
                value_31 = int(value_31)
            value_32 = int(value_31) & ((1 << 64) - 1)
            if value_32 < 0 or value_32 >= len(value_30.cells):
                raise PortableFault(1, None)
            value_33 = value_30.cells[value_32]
            value_33 = value_33._value if not value_33._state else value_33.get()
            if value_28 is None:
                raise PortableFault(1, None)
            value_34 = value_28.invoke(value_33)
            local_t2p_l466_b2a921a891_12 = value_34
            local_t2p_l467_77efe3b9a4_13 = 3.0
        else:
            value_35 = local_t2p_l463_04970c883d_6
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = len(value_36.cells)
            value_38 = int(value_37) & ((1 << 64) - 1)
            value_39 = float(value_38)
            value_40 = value_39 == 1.0
            value_41 = value_40
            if value_40:
                value_42 = local_t2p_l463_04970c883d_6
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = 0.0
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_46 = value_43.cells[value_45]
                value_46 = value_46._value if not value_46._state else value_46.get()
                value_47 = value_46.tag
                value_48 = value_47 != 0
                value_41 = value_48
            value_49 = value_41
            if value_41:
                value_50 = local_t2p_l463_04970c883d_6
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = 0.0
                if math.isnan(value_52):
                    value_52 = 0
                elif math.isinf(value_52):
                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                else:
                    value_52 = int(value_52)
                value_53 = int(value_52) & ((1 << 64) - 1)
                if value_53 < 0 or value_53 >= len(value_51.cells):
                    raise PortableFault(1, None)
                value_54 = value_51.cells[value_53]
                value_54 = value_54._value if not value_54._state else value_54.get()
                value_55 = value_54.tag
                value_56 = value_55 != 1
                value_49 = value_56
            if value_49:
                value_57 = local_t2p_l463_04970c883d_6
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = 0.0
                if math.isnan(value_59):
                    value_59 = 0
                elif math.isinf(value_59):
                    value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                else:
                    value_59 = int(value_59)
                value_60 = int(value_59) & ((1 << 64) - 1)
                if value_60 < 0 or value_60 >= len(value_58.cells):
                    raise PortableFault(1, None)
                value_61 = value_58.cells[value_60]
                value_61 = value_61._value if not value_61._state else value_61.get()
                local_t2p_l468_2160f67ed6_61 = value_61
                value_63 = local_t2p_l468_2160f67ed6_61
                value_64 = value_63.tag
                value_65 = value_64 != 7
                if value_65:
                    value_66 = local_t2p_l461_2459c399db_4
                    value_67 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "Element", value_66, True)
                    value_68 = value_67 + "Expected a dictionary."
                    value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_68, True)
                    return value_69
                else:
                    pass
                value_70 = local_t2p_l468_2160f67ed6_61
                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "behavior", True)
                local_t2p_l469_aa49a37ac2_71 = value_71
                value_73 = local_t2p_l469_aa49a37ac2_71
                value_74 = value_73.tag
                value_75 = value_74 != 0
                if value_75:
                    value_76 = local_t2p_l469_aa49a37ac2_71
                    value_77 = local_t2p_l461_2459c399db_4
                    value_78 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "Element", value_77, True)
                    value_79 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_76, value_78, True)
                    local_t2p_l470_0dc2b312c2_79 = value_79
                    value_81 = local_t2p_l470_0dc2b312c2_79
                    value_82 = value_81 == "smooth"
                    if value_82:
                        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: smooth scrolling requires a native animation timeline", True)
                        return value_83
                    else:
                        pass
                    value_84 = local_t2p_l470_0dc2b312c2_79
                    value_85 = value_84 != "auto"
                    value_86 = value_85
                    if value_85:
                        value_87 = local_t2p_l470_0dc2b312c2_79
                        value_88 = value_87 != "instant"
                        value_86 = value_88
                    if value_86:
                        value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid ScrollBehavior", True)
                        return value_89
                    else:
                        pass
                else:
                    pass
                value_90 = local_t2p_l468_2160f67ed6_61
                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "left", True)
                local_t2p_l471_c83676c4ec_91 = value_91
                value_93 = local_t2p_l471_c83676c4ec_91
                value_94 = value_93.tag
                value_95 = value_94 != 0
                if value_95:
                    value_96 = local_t2p_l460_9b507ad7c4_3
                    value_97 = local_t2p_l471_c83676c4ec_91
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_98 = value_96.invoke(value_97)
                    local_t2p_l465_674f3ec0aa_11 = value_98
                    local_t2p_l467_77efe3b9a4_13 = 1.0
                else:
                    pass
                value_99 = local_t2p_l468_2160f67ed6_61
                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "top", True)
                local_t2p_l472_0e053d156a_100 = value_100
                value_102 = local_t2p_l472_0e053d156a_100
                value_103 = value_102.tag
                value_104 = value_103 != 0
                if value_104:
                    value_105 = local_t2p_l460_9b507ad7c4_3
                    value_106 = local_t2p_l472_0e053d156a_100
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_107 = value_105.invoke(value_106)
                    local_t2p_l466_b2a921a891_12 = value_107
                    value_108 = local_t2p_l467_77efe3b9a4_13
                    value_109 = value_108 + 2.0
                    local_t2p_l467_77efe3b9a4_13 = value_109
                else:
                    pass
            else:
                pass
        value_110 = local_t2p_l467_77efe3b9a4_13
        value_111 = value_110 != 0.0
        if value_111:
            value_112 = local_t2p_l461_2459c399db_4
            value_113 = value_112 == "scrollBy"
            if value_113:
                value_114 = local_t2p_l458_738c2d6f83_1
                value_115 = local_t2p_l464_06b95a23fa_10
                if value_114 is None:
                    raise PortableFault(1, None)
                value_116 = value_114.invoke(value_115, 0.0, 0.0, 0.0)
                local_t2p_l473_c953517ffb_116 = value_116
                value_118 = local_t2p_l465_674f3ec0aa_11
                value_119 = local_t2p_l473_c953517ffb_116
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119._value if not value_119._state else value_119.get()
                value_121 = 2.0
                if math.isnan(value_121):
                    value_121 = 0
                elif math.isinf(value_121):
                    value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                else:
                    value_121 = int(value_121)
                value_122 = int(value_121) & ((1 << 64) - 1)
                if value_122 < 0 or value_122 >= len(value_120.cells):
                    raise PortableFault(1, None)
                value_123 = value_120.cells[value_122]
                value_123 = value_123._value if not value_123._state else value_123.get()
                value_124 = value_118 + value_123
                local_t2p_l465_674f3ec0aa_11 = value_124
                value_125 = local_t2p_l466_b2a921a891_12
                value_126 = local_t2p_l473_c953517ffb_116
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126._value if not value_126._state else value_126.get()
                value_128 = 3.0
                if math.isnan(value_128):
                    value_128 = 0
                elif math.isinf(value_128):
                    value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                else:
                    value_128 = int(value_128)
                value_129 = int(value_128) & ((1 << 64) - 1)
                if value_129 < 0 or value_129 >= len(value_127.cells):
                    raise PortableFault(1, None)
                value_130 = value_127.cells[value_129]
                value_130 = value_130._value if not value_130._state else value_130.get()
                value_131 = value_125 + value_130
                local_t2p_l466_b2a921a891_12 = value_131
            else:
                pass
            value_132 = local_t2p_l459_f025a8fe43_2
            value_133 = local_t2p_l464_06b95a23fa_10
            value_134 = local_t2p_l467_77efe3b9a4_13
            value_135 = local_t2p_l465_674f3ec0aa_11
            value_136 = local_t2p_l466_b2a921a891_12
            if value_132 is None:
                raise PortableFault(1, None)
            value_137 = value_132.invoke(value_133, value_134, value_135, value_136)
        else:
            pass
        value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_138
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51bc1d4467 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_51bc1d4467(state, local_t2p_l524_fe15ee999e_0, local_t2p_l525_a3d70e171d_1, local_t2p_l526_573d1a5220_2, local_t2p_l527_e0c5459c24_3, local_t2p_l528_c499f3437c_4, local_t2p_l529_e1ecbfe862_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_51bc1d4467"
    if not _by_value:
        local_t2p_l524_fe15ee999e_0 = local_t2p_l524_fe15ee999e_0._value if not local_t2p_l524_fe15ee999e_0._state else local_t2p_l524_fe15ee999e_0.get()
        local_t2p_l525_a3d70e171d_1 = local_t2p_l525_a3d70e171d_1._value if not local_t2p_l525_a3d70e171d_1._state else local_t2p_l525_a3d70e171d_1.get()
        local_t2p_l526_573d1a5220_2 = local_t2p_l526_573d1a5220_2._value if not local_t2p_l526_573d1a5220_2._state else local_t2p_l526_573d1a5220_2.get()
        local_t2p_l527_e0c5459c24_3 = local_t2p_l527_e0c5459c24_3._value if not local_t2p_l527_e0c5459c24_3._state else local_t2p_l527_e0c5459c24_3.get()
        local_t2p_l528_c499f3437c_4 = local_t2p_l528_c499f3437c_4._value if not local_t2p_l528_c499f3437c_4._state else local_t2p_l528_c499f3437c_4.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51bc1d4467, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51bc1d4467:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51bc1d4467 = True
    try:
        value_7 = local_t2p_l525_a3d70e171d_1
        value_8 = local_t2p_l524_fe15ee999e_0
        value_9 = local_t2p_l528_c499f3437c_4
        value_10 = local_t2p_l526_573d1a5220_2
        if value_8 is None:
            raise PortableFault(1, None)
        value_11 = value_8.invoke(value_9, value_10)
        value_12 = local_t2p_l527_e0c5459c24_3
        if value_7 is None:
            raise PortableFault(1, None)
        value_13 = value_7.invoke(value_11, value_12)
        value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value
