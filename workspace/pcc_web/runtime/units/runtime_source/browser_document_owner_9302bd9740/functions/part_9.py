# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_mutatio_ea31f80949 = False
def fn_t2p_rt_browser_document_owner_ts_mutatio_ea31f80949(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_mutatio_ea31f80949"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
        local_t2p_l50_a93244f920_1 = local_t2p_l50_a93244f920_1._value if not local_t2p_l50_a93244f920_1._state else local_t2p_l50_a93244f920_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_ea31f80949, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_ea31f80949:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_ea31f80949 = True
    try:
        value_3 = local_t2p_l50_a93244f920_1
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_7 = local_t2p_l50_a93244f920_1
            value_6 = value_7
        else:
            value_8 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
            value_8 = value_8._value if not value_8._state else value_8.get()
            value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_8, True)
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
            value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_9, value_10, True)
            value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_11, True)
            value_6 = value_12
        local_t2p_l51_495981ac44_12 = value_6
        value_14 = _Vector([], 0)
        local_t2p_l52_4223434bf1_14 = _Cell(value_14)
        value_16 = local_t2p_l52_4223434bf1_14
        value_17 = value_16
        local_t2p_l53_5fc9cb59f5_17 = value_17
        value_19 = local_t2p_l51_495981ac44_12
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "attributeFilter", True)
        local_t2p_l54_0591951947_20 = value_20
        value_22 = local_t2p_l54_0591951947_20
        value_23 = value_22.tag
        value_24 = value_23 != 0
        if value_24:
            value_25 = local_t2p_l54_0591951947_20
            value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_25, True)
            local_t2p_l55_88de113ff7_26 = value_26
            value_28 = local_t2p_l55_88de113ff7_26
            value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_28, 0.0, True)
            local_t2p_l56_3eec12e389_29 = value_29
            while True:
                value_31 = local_t2p_l56_3eec12e389_29
                value_32 = value_31 >= 0.0
                value_33 = value_32
                if not value_33:
                    break
                try:
                    value_34 = local_t2p_l53_5fc9cb59f5_17
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = local_t2p_l55_88de113ff7_26
                    value_37 = local_t2p_l56_3eec12e389_29
                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_36, value_37, True)
                    value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_38, True)
                    value_40 = value_35.capacity
                    try:
                        value_35.cells.append(_Cell(value_39))
                        value_41 = len(value_35.cells)
                        value_35.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                        if value_35.capacity != value_40:
                            value_35.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_42 = local_t2p_l55_88de113ff7_26
                    value_43 = local_t2p_l56_3eec12e389_29
                    value_44 = value_43 + 1.0
                    value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_42, value_44, True)
                    local_t2p_l56_3eec12e389_29 = value_45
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
        else:
            pass
        value_46 = local_t2p_l51_495981ac44_12
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "attributeOldValue", True)
        local_t2p_l57_b6d032597d_47 = value_47
        value_49 = local_t2p_l51_495981ac44_12
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "attributes", True)
        local_t2p_l58_6c79e4146d_50 = value_50
        value_52 = local_t2p_l51_495981ac44_12
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "characterData", True)
        local_t2p_l59_1390630493_53 = value_53
        value_55 = local_t2p_l51_495981ac44_12
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "characterDataOldValue", True)
        local_t2p_l60_9f8a8b22eb_56 = value_56
        value_58 = local_t2p_l51_495981ac44_12
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "childList", True)
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        local_t2p_l61_2f58a2b6a6_60 = value_60
        value_62 = local_t2p_l51_495981ac44_12
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "subtree", True)
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        local_t2p_l62_b3013a9588_64 = value_64
        value_66 = local_t2p_l54_0591951947_20
        value_67 = value_66.tag
        value_68 = value_67 != 0
        local_t2p_l63_db453540ac_68 = value_68
        value_70 = local_t2p_l57_b6d032597d_47
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
        local_t2p_l64_adcd6ff785_71 = value_71
        value_73 = local_t2p_l60_9f8a8b22eb_56
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_73, True)
        local_t2p_l65_f9c133897b_74 = value_74
        value_76 = local_t2p_l58_6c79e4146d_50
        value_77 = value_76.tag
        value_78 = value_77 == 0
        if value_78:
            value_80 = local_t2p_l63_db453540ac_68
            value_81 = value_80
            if not value_80:
                value_82 = local_t2p_l57_b6d032597d_47
                value_83 = value_82.tag
                value_84 = value_83 != 0
                value_81 = value_84
            value_79 = value_81
        else:
            value_85 = local_t2p_l58_6c79e4146d_50
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
            value_79 = value_86
        local_t2p_l66_5e235f308e_86 = value_79
        value_88 = local_t2p_l59_1390630493_53
        value_89 = value_88.tag
        value_90 = value_89 == 0
        if value_90:
            value_92 = local_t2p_l60_9f8a8b22eb_56
            value_93 = value_92.tag
            value_94 = value_93 != 0
            value_91 = value_94
        else:
            value_95 = local_t2p_l59_1390630493_53
            value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95, True)
            value_91 = value_96
        local_t2p_l67_c324e1f797_96 = value_91
        value_98 = local_t2p_l66_5e235f308e_86
        value_99 = not (value_98)
        value_100 = value_99
        if value_99:
            value_101 = local_t2p_l63_db453540ac_68
            value_102 = value_101
            if not value_101:
                value_103 = local_t2p_l64_adcd6ff785_71
                value_102 = value_103
            value_100 = value_102
        if value_100:
            value_104 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "MutationObserver attribute options require attributes", True)
        else:
            pass
        value_105 = local_t2p_l67_c324e1f797_96
        value_106 = not (value_105)
        value_107 = value_106
        if value_106:
            value_108 = local_t2p_l65_f9c133897b_74
            value_107 = value_108
        if value_107:
            value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "MutationObserver characterDataOldValue requires characterData", True)
        else:
            pass
        value_110 = local_t2p_l66_5e235f308e_86
        value_111 = not (value_110)
        value_112 = value_111
        if value_111:
            value_113 = local_t2p_l61_2f58a2b6a6_60
            value_114 = not (value_113)
            value_112 = value_114
        value_115 = value_112
        if value_112:
            value_116 = local_t2p_l67_c324e1f797_96
            value_117 = not (value_116)
            value_115 = value_117
        if value_115:
            value_118 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "MutationObserver requires at least one mutation type", True)
        else:
            pass
        value_119 = local_t2p_l49_dfa465f779_0
        value_120 = local_t2p_l62_b3013a9588_64
        value_121 = local_t2p_l61_2f58a2b6a6_60
        value_122 = local_t2p_l66_5e235f308e_86
        value_123 = local_t2p_l67_c324e1f797_96
        value_124 = local_t2p_l64_adcd6ff785_71
        value_125 = local_t2p_l65_f9c133897b_74
        value_126 = local_t2p_l63_db453540ac_68
        value_127 = local_t2p_l53_5fc9cb59f5_17
        value_128 = _Vector([], 0)
        local_t2p_l68_7c1e8a52bd_128 = _Cell(value_128)
        value_130 = local_t2p_l68_7c1e8a52bd_128
        value_131 = value_130
        value_132 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_Registr_2a36a9c3a8(value_119, value_120, value_121, value_122, value_123, value_124, value_125, value_126, value_127, value_131)
        local_t2p_l69_b7c6e616fa_132 = _Cell(value_132)
        value_134 = local_t2p_l69_b7c6e616fa_132
        value_135 = value_134
        return value_135
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6e690cb37f = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_6e690cb37f(state, local_t2p_l262_1a84a42345_0, local_t2p_l263_8a9df07565_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_6e690cb37f"
    if not _by_value:
        local_t2p_l262_1a84a42345_0 = local_t2p_l262_1a84a42345_0._value if not local_t2p_l262_1a84a42345_0._state else local_t2p_l262_1a84a42345_0.get()
        local_t2p_l263_8a9df07565_1 = local_t2p_l263_8a9df07565_1._value if not local_t2p_l263_8a9df07565_1._state else local_t2p_l263_8a9df07565_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6e690cb37f, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6e690cb37f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6e690cb37f = True
    try:
        value_3 = local_t2p_l262_1a84a42345_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = local_t2p_l262_1a84a42345_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = local_t2p_l263_8a9df07565_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l262_1a84a42345_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_10, value_14], 2)
        local_t2p_l264_f5e4a8caf5_15 = _Cell(value_15)
        value_17 = local_t2p_l264_f5e4a8caf5_15
        value_18 = value_17
        value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_5, value_8, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_c9a4e5b763 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_c9a4e5b763(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, local_t2p_l312_ab6f8b126c_2, local_t2p_l313_f74b5ddcdd_3, local_t2p_l314_1c638b37ab_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_c9a4e5b763"
    if not _by_value:
        local_t2p_l310_3975a271aa_0 = local_t2p_l310_3975a271aa_0._value if not local_t2p_l310_3975a271aa_0._state else local_t2p_l310_3975a271aa_0.get()
        local_t2p_l311_53ad2dc0e0_1 = local_t2p_l311_53ad2dc0e0_1._value if not local_t2p_l311_53ad2dc0e0_1._state else local_t2p_l311_53ad2dc0e0_1.get()
        local_t2p_l312_ab6f8b126c_2 = local_t2p_l312_ab6f8b126c_2._value if not local_t2p_l312_ab6f8b126c_2._state else local_t2p_l312_ab6f8b126c_2.get()
        local_t2p_l313_f74b5ddcdd_3 = local_t2p_l313_f74b5ddcdd_3._value if not local_t2p_l313_f74b5ddcdd_3._state else local_t2p_l313_f74b5ddcdd_3.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_c9a4e5b763, unit_557cc4ea44b0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_c9a4e5b763:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_c9a4e5b763 = True
    try:
        value_6 = _Vector([], 0)
        local_t2p_l315_124c45f2b1_6 = _Cell(value_6)
        value_8 = local_t2p_l315_124c45f2b1_6
        value_9 = value_8
        local_t2p_l316_152145f1e3_9 = value_9
        value_11 = local_t2p_l313_f74b5ddcdd_3
        value_12 = value_11.tag
        value_13 = value_12 == 7
        if value_13:
            value_15 = local_t2p_l311_53ad2dc0e0_1
            value_16 = local_t2p_l313_f74b5ddcdd_3
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = local_t2p_l316_152145f1e3_9
            if not isinstance(value_15, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
            value_19 = value_15.entries.get(id(value_17))
            if value_19 is None:
                value_20 = value_18
            else:
                value_20 = value_19[1]
            value_21 = value_20
            value_14 = value_21
        else:
            value_22 = local_t2p_l316_152145f1e3_9
            value_14 = value_22
        local_t2p_l317_421895d534_22 = value_14
        value_24 = local_t2p_l317_421895d534_22
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = len(value_25.cells)
        value_27 = int(value_26) & ((1 << 64) - 1)
        value_28 = float(value_27)
        value_29 = value_28 == 0.0
        if value_29:
            value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l317_421895d534_22
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = 0.0
        if math.isnan(value_33):
            value_33 = 0
        elif math.isinf(value_33):
            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
        else:
            value_33 = int(value_33)
        value_34 = int(value_33) & ((1 << 64) - 1)
        if value_34 < 0 or value_34 >= len(value_32.cells):
            raise PortableFault(1, None)
        value_35 = value_32.cells[value_34]
        value_35 = value_35._value if not value_35._state else value_35.get()
        local_t2p_l318_9016ab678c_35 = value_35
        value_37 = local_t2p_l318_9016ab678c_35
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
        local_t2p_l319_55f9447d0a_39 = value_39
        value_41 = local_t2p_l312_ab6f8b126c_2
        value_42 = value_41 == "type"
        if value_42:
            value_43 = local_t2p_l319_55f9447d0a_39
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
            value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_45, True)
            return value_46
        else:
            pass
        value_47 = local_t2p_l312_ab6f8b126c_2
        value_48 = value_47 == "target"
        if value_48:
            value_49 = local_t2p_l310_3975a271aa_0
            value_50 = local_t2p_l319_55f9447d0a_39
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
            value_53 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_49, value_52, True)
            return value_53
        else:
            pass
        value_54 = local_t2p_l312_ab6f8b126c_2
        value_55 = value_54 == "addedNodes"
        if value_55:
            value_56 = local_t2p_l318_9016ab678c_35
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
            return value_58
        else:
            pass
        value_59 = local_t2p_l312_ab6f8b126c_2
        value_60 = value_59 == "removedNodes"
        if value_60:
            value_61 = local_t2p_l318_9016ab678c_35
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
            return value_63
        else:
            pass
        value_64 = local_t2p_l312_ab6f8b126c_2
        value_65 = value_64 == "previousSibling"
        if value_65:
            value_66 = local_t2p_l310_3975a271aa_0
            value_67 = local_t2p_l319_55f9447d0a_39
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = (value_68._fields[6].get() if value_68._addressed & (1 << 6) else value_68._fields[6])
            value_70 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_66, value_69, True)
            return value_70
        else:
            pass
        value_71 = local_t2p_l312_ab6f8b126c_2
        value_72 = value_71 == "nextSibling"
        if value_72:
            value_73 = local_t2p_l310_3975a271aa_0
            value_74 = local_t2p_l319_55f9447d0a_39
            if value_74 is None:
                raise PortableFault(1, None)
            value_75 = value_74._value if not value_74._state else value_74.get()
            value_76 = (value_75._fields[7].get() if value_75._addressed & (1 << 7) else value_75._fields[7])
            value_77 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_73, value_76, True)
            return value_77
        else:
            pass
        value_78 = local_t2p_l312_ab6f8b126c_2
        value_79 = value_78 == "attributeName"
        value_80 = value_79
        if value_79:
            value_81 = local_t2p_l319_55f9447d0a_39
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
            value_84 = value_83 == "attributes"
            value_80 = value_84
        if value_80:
            value_85 = local_t2p_l319_55f9447d0a_39
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
            value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_87, True)
            return value_88
        else:
            pass
        value_89 = local_t2p_l312_ab6f8b126c_2
        value_90 = value_89 == "oldValue"
        if value_90:
            value_91 = local_t2p_l318_9016ab678c_35
            if value_91 is None:
                raise PortableFault(1, None)
            value_92 = value_91._value if not value_91._state else value_91.get()
            value_93 = (value_92._fields[3].get() if value_92._addressed & (1 << 3) else value_92._fields[3])
            return value_93
        else:
            pass
        value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        return value_94
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ae647ce11 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ae647ce11(state, local_t2p_l389_3da7494dc8_0, local_t2p_l390_a7b6cdc305_1, local_t2p_l391_0a6d4143c5_2, local_t2p_l392_0156687b58_3, local_t2p_l393_684f42a4bb_4, local_t2p_l394_ee865972b1_5, local_t2p_l395_a63f6b0a08_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ae647ce11"
    if not _by_value:
        local_t2p_l389_3da7494dc8_0 = local_t2p_l389_3da7494dc8_0._value if not local_t2p_l389_3da7494dc8_0._state else local_t2p_l389_3da7494dc8_0.get()
        local_t2p_l390_a7b6cdc305_1 = local_t2p_l390_a7b6cdc305_1._value if not local_t2p_l390_a7b6cdc305_1._state else local_t2p_l390_a7b6cdc305_1.get()
        local_t2p_l391_0a6d4143c5_2 = local_t2p_l391_0a6d4143c5_2._value if not local_t2p_l391_0a6d4143c5_2._state else local_t2p_l391_0a6d4143c5_2.get()
        local_t2p_l392_0156687b58_3 = local_t2p_l392_0156687b58_3._value if not local_t2p_l392_0156687b58_3._state else local_t2p_l392_0156687b58_3.get()
        local_t2p_l393_684f42a4bb_4 = local_t2p_l393_684f42a4bb_4._value if not local_t2p_l393_684f42a4bb_4._state else local_t2p_l393_684f42a4bb_4.get()
        local_t2p_l394_ee865972b1_5 = local_t2p_l394_ee865972b1_5._value if not local_t2p_l394_ee865972b1_5._state else local_t2p_l394_ee865972b1_5.get()
        local_t2p_l395_a63f6b0a08_6 = local_t2p_l395_a63f6b0a08_6._value if not local_t2p_l395_a63f6b0a08_6._state else local_t2p_l395_a63f6b0a08_6.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ae647ce11, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f0520b472821, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ae647ce11:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ae647ce11 = True
    try:
        value_8 = local_t2p_l390_a7b6cdc305_1
        value_9 = local_t2p_l394_ee865972b1_5
        if value_8 is None:
            raise PortableFault(1, None)
        value_10 = value_8.invoke(value_9)
        local_t2p_l396_9ca710b6bd_10 = value_10
        value_12 = local_t2p_l393_684f42a4bb_4
        value_13 = local_t2p_l395_a63f6b0a08_6
        if value_12 is None:
            raise PortableFault(1, None)
        value_14 = value_12.invoke("observe", value_13)
        local_t2p_l397_42544d1d8d_14 = value_14
        value_16 = local_t2p_l395_a63f6b0a08_6
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        local_t2p_l398_6356d2a8f4_17 = value_17
        value_19 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "ResizeObserver", "observe", True)
        local_t2p_l399_3667e9a70a_19 = value_19
        value_21 = local_t2p_l398_6356d2a8f4_17
        value_22 = value_21.tag
        value_23 = value_22 != 7
        value_24 = value_23
        if value_23:
            value_25 = local_t2p_l398_6356d2a8f4_17
            value_26 = value_25.tag
            value_27 = value_26 != 0
            value_24 = value_27
        value_28 = value_24
        if value_24:
            value_29 = local_t2p_l398_6356d2a8f4_17
            value_30 = value_29.tag
            value_31 = value_30 != 1
            value_28 = value_31
        if value_28:
            value_32 = local_t2p_l399_3667e9a70a_19
            value_33 = value_32 + "The provided value is not of type 'ResizeObserverOptions'."
            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_33, True)
            return value_34
        else:
            pass
        value_35 = local_t2p_l398_6356d2a8f4_17
        value_36 = value_35.tag
        value_37 = value_36 == 7
        if value_37:
            value_39 = local_t2p_l398_6356d2a8f4_17
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "box", True)
            value_38 = value_40
        else:
            value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_38 = value_41
        local_t2p_l400_502dc902b0_41 = value_38
        value_43 = local_t2p_l399_3667e9a70a_19
        value_44 = value_43 + "Failed to read the 'box' property from 'ResizeObserverOptions': "
        local_t2p_l401_708029a851_44 = value_44
        value_46 = local_t2p_l400_502dc902b0_41
        value_47 = value_46.tag
        value_48 = value_47 == 0
        if value_48:
            value_49 = "content-box"
        else:
            value_50 = local_t2p_l400_502dc902b0_41
            value_51 = local_t2p_l401_708029a851_44
            value_52 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_50, value_51, True)
            value_49 = value_52
        local_t2p_l402_f15f260e94_52 = value_49
        value_54 = local_t2p_l402_f15f260e94_52
        value_55 = value_54 != "border-box"
        value_56 = value_55
        if value_55:
            value_57 = local_t2p_l402_f15f260e94_52
            value_58 = value_57 != "content-box"
            value_56 = value_58
        value_59 = value_56
        if value_56:
            value_60 = local_t2p_l402_f15f260e94_52
            value_61 = value_60 != "device-pixel-content-box"
            value_59 = value_61
        if value_59:
            value_62 = local_t2p_l401_708029a851_44
            value_63 = value_62 + "The provided value '"
            value_64 = local_t2p_l402_f15f260e94_52
            value_65 = value_63 + value_64
            value_66 = value_65 + "' is not a valid enum value of type ResizeObserverBoxOptions."
            value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_66, True)
            return value_67
        else:
            pass
        local_t2p_l403_6b35d8057f_67 = 0.0
        while True:
            value_69 = local_t2p_l403_6b35d8057f_67
            value_70 = local_t2p_l396_9ca710b6bd_10
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = len(value_73.cells)
            value_75 = int(value_74) & ((1 << 64) - 1)
            value_76 = float(value_75)
            value_77 = value_69 < value_76
            value_78 = value_77
            if not value_78:
                break
            try:
                value_79 = local_t2p_l396_9ca710b6bd_10
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = (value_80._fields[2].get() if value_80._addressed & (1 << 2) else value_80._fields[2])
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_83 = local_t2p_l403_6b35d8057f_67
                value_84 = value_83
                if math.isnan(value_84):
                    value_84 = 0
                elif math.isinf(value_84):
                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                else:
                    value_84 = int(value_84)
                value_85 = int(value_84) & ((1 << 64) - 1)
                if value_85 < 0 or value_85 >= len(value_82.cells):
                    raise PortableFault(1, None)
                value_86 = value_82.cells[value_85]
                value_86 = value_86._value if not value_86._state else value_86.get()
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                value_89 = local_t2p_l397_42544d1d8d_14
                value_90 = value_88 == value_89
                if value_90:
                    value_91 = local_t2p_l396_9ca710b6bd_10
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91._value if not value_91._state else value_91.get()
                    value_93 = (value_92._fields[2].get() if value_92._addressed & (1 << 2) else value_92._fields[2])
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = local_t2p_l403_6b35d8057f_67
                    value_96 = value_95
                    if math.isnan(value_96):
                        value_96 = 0
                    elif math.isinf(value_96):
                        value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                    else:
                        value_96 = int(value_96)
                    value_97 = int(value_96) & ((1 << 64) - 1)
                    if value_97 < 0 or value_97 >= len(value_94.cells):
                        raise PortableFault(1, None)
                    value_98 = value_94.cells[value_97]
                    value_98 = value_98._value if not value_98._state else value_98.get()
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
                    value_101 = local_t2p_l402_f15f260e94_52
                    value_102 = value_100 == value_101
                    if value_102:
                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        return value_103
                    else:
                        pass
                    value_104 = local_t2p_l392_0156687b58_3
                    value_105 = local_t2p_l396_9ca710b6bd_10
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105._value if not value_105._state else value_105.get()
                    value_107 = (value_106._fields[2].get() if value_106._addressed & (1 << 2) else value_106._fields[2])
                    value_108 = local_t2p_l403_6b35d8057f_67
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_109 = value_104.invoke(value_107, value_108)
                    raise _Break()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_110 = local_t2p_l403_6b35d8057f_67
                value_111 = value_110 + 1.0
                local_t2p_l403_6b35d8057f_67 = value_111
            except _Continue:
                continue
            except _Break:
                break
        value_112 = local_t2p_l396_9ca710b6bd_10
        if value_112 is None:
            raise PortableFault(1, None)
        value_113 = value_112._value if not value_112._state else value_112.get()
        value_114 = (value_113._fields[2].get() if value_113._addressed & (1 << 2) else value_113._fields[2])
        if value_114 is None:
            raise PortableFault(1, None)
        value_115 = value_114._value if not value_114._state else value_114.get()
        value_116 = len(value_115.cells)
        value_117 = int(value_116) & ((1 << 64) - 1)
        value_118 = float(value_117)
        value_119 = value_118 == 0.0
        if value_119:
            value_120 = local_t2p_l391_0a6d4143c5_2
            value_121 = local_t2p_l396_9ca710b6bd_10
            if value_120 is None:
                raise PortableFault(1, None)
            value_122 = value_120.invoke(value_121)
            value_123 = local_t2p_l389_3da7494dc8_0
            if value_123 is None:
                raise PortableFault(1, None)
            value_124 = value_123._value if not value_123._state else value_123.get()
            value_125 = local_t2p_l396_9ca710b6bd_10
            value_126 = value_124.capacity
            try:
                value_124.cells.append(_Cell(value_125))
                value_127 = len(value_124.cells)
                value_124.capacity = value_126 if value_127 <= value_126 else max(value_127, max(1, value_126 * 2))
                if value_124.capacity != value_126:
                    value_124.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_128 = local_t2p_l396_9ca710b6bd_10
        if value_128 is None:
            raise PortableFault(1, None)
        value_129 = value_128._value if not value_128._state else value_128.get()
        value_130 = (value_129._fields[2].get() if value_129._addressed & (1 << 2) else value_129._fields[2])
        if value_130 is None:
            raise PortableFault(1, None)
        value_131 = value_130._value if not value_130._state else value_130.get()
        value_132 = local_t2p_l397_42544d1d8d_14
        value_133 = local_t2p_l402_f15f260e94_52
        value_134 = -(1.0)
        value_135 = -(1.0)
        value_136 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_ResizeW_6e89ef9acb(value_132, value_133, value_134, value_135)
        local_t2p_l404_5f22ac6c13_136 = _Cell(value_136)
        value_138 = local_t2p_l404_5f22ac6c13_136
        value_139 = value_138
        value_140 = value_131.capacity
        try:
            value_131.cells.append(_Cell(value_139))
            value_141 = len(value_131.cells)
            value_131.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
            if value_131.capacity != value_140:
                value_131.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_142
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d6d043fb77 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_d6d043fb77(state, local_t2p_l554_0f472eb6b2_0, local_t2p_l555_dfdcbc3755_1, local_t2p_l556_15b400df29_2, local_t2p_l557_e2803761bd_3, local_t2p_l558_a50ee4c0e6_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_d6d043fb77"
    if not _by_value:
        local_t2p_l554_0f472eb6b2_0 = local_t2p_l554_0f472eb6b2_0._value if not local_t2p_l554_0f472eb6b2_0._state else local_t2p_l554_0f472eb6b2_0.get()
        local_t2p_l555_dfdcbc3755_1 = local_t2p_l555_dfdcbc3755_1._value if not local_t2p_l555_dfdcbc3755_1._state else local_t2p_l555_dfdcbc3755_1.get()
        local_t2p_l556_15b400df29_2 = local_t2p_l556_15b400df29_2._value if not local_t2p_l556_15b400df29_2._state else local_t2p_l556_15b400df29_2.get()
        local_t2p_l557_e2803761bd_3 = local_t2p_l557_e2803761bd_3._value if not local_t2p_l557_e2803761bd_3._state else local_t2p_l557_e2803761bd_3.get()
        local_t2p_l558_a50ee4c0e6_4 = local_t2p_l558_a50ee4c0e6_4._value if not local_t2p_l558_a50ee4c0e6_4._state else local_t2p_l558_a50ee4c0e6_4.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d6d043fb77, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d6d043fb77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d6d043fb77 = True
    try:
        value_6 = local_t2p_l556_15b400df29_2
        value_7 = value_6 < 0.0
        if value_7:
            value_8 = local_t2p_l554_0f472eb6b2_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8.invoke(False, 0.0, 0.0, 0.0, 0.0)
            return value_9
        else:
            pass
        value_10 = local_t2p_l555_dfdcbc3755_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12.invoke()
        value_14 = local_t2p_l557_e2803761bd_3
        value_15 = value_14 < 0.0
        if value_15:
            value_16 = local_t2p_l555_dfdcbc3755_1
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            value_19 = local_t2p_l556_15b400df29_2
            if value_18 is None:
                raise PortableFault(1, None)
            value_20 = value_18.invoke(value_19)
            local_t2p_l559_2c535902bc_20 = value_20
            value_22 = local_t2p_l559_2c535902bc_20
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_26 != 1.0
            if value_27:
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: selected element requires its measured box", True)
                return value_28
            else:
                pass
            value_29 = local_t2p_l554_0f472eb6b2_0
            value_30 = local_t2p_l559_2c535902bc_20
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = 0.0
            if math.isnan(value_32):
                value_32 = 0
            elif math.isinf(value_32):
                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
            else:
                value_32 = int(value_32)
            value_33 = int(value_32) & ((1 << 64) - 1)
            if value_33 < 0 or value_33 >= len(value_31.cells):
                raise PortableFault(1, None)
            value_34 = value_31.cells[value_33]
            value_34 = value_34._value if not value_34._state else value_34.get()
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
            value_37 = local_t2p_l559_2c535902bc_20
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = 0.0
            if math.isnan(value_39):
                value_39 = 0
            elif math.isinf(value_39):
                value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
            else:
                value_39 = int(value_39)
            value_40 = int(value_39) & ((1 << 64) - 1)
            if value_40 < 0 or value_40 >= len(value_38.cells):
                raise PortableFault(1, None)
            value_41 = value_38.cells[value_40]
            value_41 = value_41._value if not value_41._state else value_41.get()
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
            value_44 = local_t2p_l559_2c535902bc_20
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = 0.0
            if math.isnan(value_46):
                value_46 = 0
            elif math.isinf(value_46):
                value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
            else:
                value_46 = int(value_46)
            value_47 = int(value_46) & ((1 << 64) - 1)
            if value_47 < 0 or value_47 >= len(value_45.cells):
                raise PortableFault(1, None)
            value_48 = value_45.cells[value_47]
            value_48 = value_48._value if not value_48._state else value_48.get()
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
            value_51 = local_t2p_l559_2c535902bc_20
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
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
            value_55 = value_52.cells[value_54]
            value_55 = value_55._value if not value_55._state else value_55.get()
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
            if value_29 is None:
                raise PortableFault(1, None)
            value_58 = value_29.invoke(False, value_36, value_43, value_50, value_57)
            return value_58
        else:
            pass
        value_59 = local_t2p_l555_dfdcbc3755_1
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = (value_60._fields[2].get() if value_60._addressed & (1 << 2) else value_60._fields[2])
        value_62 = local_t2p_l556_15b400df29_2
        value_63 = local_t2p_l557_e2803761bd_3
        value_64 = local_t2p_l558_a50ee4c0e6_4
        if value_61 is None:
            raise PortableFault(1, None)
        value_65 = value_61.invoke(value_62, value_63, value_64)
        local_t2p_l560_5d6fc149fa_65 = value_65
        value_67 = local_t2p_l560_5d6fc149fa_65
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = len(value_68.cells)
        value_70 = int(value_69) & ((1 << 64) - 1)
        value_71 = float(value_70)
        value_72 = value_71 != 4.0
        if value_72:
            value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: highlighted text requires a rendered range", True)
            return value_73
        else:
            pass
        value_74 = local_t2p_l554_0f472eb6b2_0
        value_75 = local_t2p_l560_5d6fc149fa_65
        if value_75 is None:
            raise PortableFault(1, None)
        value_76 = value_75._value if not value_75._state else value_75.get()
        value_77 = 0.0
        if math.isnan(value_77):
            value_77 = 0
        elif math.isinf(value_77):
            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
        else:
            value_77 = int(value_77)
        value_78 = int(value_77) & ((1 << 64) - 1)
        if value_78 < 0 or value_78 >= len(value_76.cells):
            raise PortableFault(1, None)
        value_79 = value_76.cells[value_78]
        value_79 = value_79._value if not value_79._state else value_79.get()
        value_80 = local_t2p_l560_5d6fc149fa_65
        if value_80 is None:
            raise PortableFault(1, None)
        value_81 = value_80._value if not value_80._state else value_80.get()
        value_82 = 1.0
        if math.isnan(value_82):
            value_82 = 0
        elif math.isinf(value_82):
            value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
        else:
            value_82 = int(value_82)
        value_83 = int(value_82) & ((1 << 64) - 1)
        if value_83 < 0 or value_83 >= len(value_81.cells):
            raise PortableFault(1, None)
        value_84 = value_81.cells[value_83]
        value_84 = value_84._value if not value_84._state else value_84.get()
        value_85 = local_t2p_l560_5d6fc149fa_65
        if value_85 is None:
            raise PortableFault(1, None)
        value_86 = value_85._value if not value_85._state else value_85.get()
        value_87 = 2.0
        if math.isnan(value_87):
            value_87 = 0
        elif math.isinf(value_87):
            value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
        else:
            value_87 = int(value_87)
        value_88 = int(value_87) & ((1 << 64) - 1)
        if value_88 < 0 or value_88 >= len(value_86.cells):
            raise PortableFault(1, None)
        value_89 = value_86.cells[value_88]
        value_89 = value_89._value if not value_89._state else value_89.get()
        value_90 = local_t2p_l560_5d6fc149fa_65
        if value_90 is None:
            raise PortableFault(1, None)
        value_91 = value_90._value if not value_90._state else value_90.get()
        value_92 = 3.0
        if math.isnan(value_92):
            value_92 = 0
        elif math.isinf(value_92):
            value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
        else:
            value_92 = int(value_92)
        value_93 = int(value_92) & ((1 << 64) - 1)
        if value_93 < 0 or value_93 >= len(value_91.cells):
            raise PortableFault(1, None)
        value_94 = value_91.cells[value_93]
        value_94 = value_94._value if not value_94._state else value_94.get()
        if value_74 is None:
            raise PortableFault(1, None)
        value_95 = value_74.invoke(False, value_79, value_84, value_89, value_94)
        return value_95
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d86eb2d34 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d86eb2d34(state, local_t2p_l610_8fcb7e5587_0, local_t2p_l611_023b6f0a0f_1, local_t2p_l612_762577214f_2, local_t2p_l613_d8b1291d46_3, local_t2p_l614_a15f3c9119_4, local_t2p_l615_35d3ad9da5_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d86eb2d34"
    if not _by_value:
        local_t2p_l610_8fcb7e5587_0 = local_t2p_l610_8fcb7e5587_0._value if not local_t2p_l610_8fcb7e5587_0._state else local_t2p_l610_8fcb7e5587_0.get()
        local_t2p_l611_023b6f0a0f_1 = local_t2p_l611_023b6f0a0f_1._value if not local_t2p_l611_023b6f0a0f_1._state else local_t2p_l611_023b6f0a0f_1.get()
        local_t2p_l612_762577214f_2 = local_t2p_l612_762577214f_2._value if not local_t2p_l612_762577214f_2._state else local_t2p_l612_762577214f_2.get()
        local_t2p_l613_d8b1291d46_3 = local_t2p_l613_d8b1291d46_3._value if not local_t2p_l613_d8b1291d46_3._state else local_t2p_l613_d8b1291d46_3.get()
        local_t2p_l614_a15f3c9119_4 = local_t2p_l614_a15f3c9119_4._value if not local_t2p_l614_a15f3c9119_4._state else local_t2p_l614_a15f3c9119_4.get()
        local_t2p_l615_35d3ad9da5_5 = local_t2p_l615_35d3ad9da5_5._value if not local_t2p_l615_35d3ad9da5_5._state else local_t2p_l615_35d3ad9da5_5.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d86eb2d34, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d86eb2d34:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d86eb2d34 = True
    try:
        value_7 = local_t2p_l611_023b6f0a0f_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
        value_10 = local_t2p_l615_35d3ad9da5_5
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
        value_13 = local_t2p_l615_35d3ad9da5_5
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
        value_16 = local_t2p_l615_35d3ad9da5_5
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[9].get() if value_17._addressed & (1 << 9) else value_17._fields[9])
        value_19 = local_t2p_l615_35d3ad9da5_5
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[10].get() if value_20._addressed & (1 << 10) else value_20._fields[10])
        if value_9 is None:
            raise PortableFault(1, None)
        value_22 = value_9.invoke(True, value_12, value_15, value_18, value_21)
        local_t2p_l616_95e6760c10_22 = value_22
        value_24 = local_t2p_l612_762577214f_2
        value_25 = local_t2p_l610_8fcb7e5587_0
        value_26 = local_t2p_l614_a15f3c9119_4
        value_27 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_25, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l616_95e6760c10_22
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l613_d8b1291d46_3
        value_32 = local_t2p_l615_35d3ad9da5_5
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[9].get() if value_33._addressed & (1 << 9) else value_33._fields[9])
        value_35 = local_t2p_l615_35d3ad9da5_5
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[10].get() if value_36._addressed & (1 << 10) else value_36._fields[10])
        if value_31 is None:
            raise PortableFault(1, None)
        value_38 = value_31.invoke(value_34, value_37)
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l613_d8b1291d46_3
        value_41 = local_t2p_l615_35d3ad9da5_5
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
        value_44 = local_t2p_l615_35d3ad9da5_5
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[3].get() if value_45._addressed & (1 << 3) else value_45._fields[3])
        if value_40 is None:
            raise PortableFault(1, None)
        value_47 = value_40.invoke(value_43, value_46)
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l613_d8b1291d46_3
        value_50 = local_t2p_l615_35d3ad9da5_5
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[13].get() if value_51._addressed & (1 << 13) else value_51._fields[13])
        value_53 = local_t2p_l615_35d3ad9da5_5
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[14].get() if value_54._addressed & (1 << 14) else value_54._fields[14])
        if value_49 is None:
            raise PortableFault(1, None)
        value_56 = value_49.invoke(value_52, value_55)
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_28, value_30, value_39, value_48, value_57], 5)
        local_t2p_l617_d121c3d9aa_58 = _Cell(value_58)
        value_60 = local_t2p_l617_d121c3d9aa_58
        value_61 = value_60
        if value_24 is None:
            raise PortableFault(1, None)
        value_62 = value_24.invoke(value_61)
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
