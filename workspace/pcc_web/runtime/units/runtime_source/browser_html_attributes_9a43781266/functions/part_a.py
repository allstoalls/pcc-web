# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef = False
def fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef(state, local_t2p_l51_495981ac44_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef, unit_1b146fe98089, unit_557cc4ea44b0, unit_7dbcdaa0f0fa, unit_b4af222421c8, unit_c4871a41a0ae
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        _linked_fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef = True
    try:
        value_2 = local_t2p_l51_495981ac44_0
        value_3 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_2, "HTMLMetaElement", True, True)
        local_t2p_l52_4223434bf1_3 = value_3
        value_5 = local_t2p_l51_495981ac44_0
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1):
                return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951(state, capture0, _Cell(argument1))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _Cell(value_8)
                return value_7(value_9)
            return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951), (state, capture0,))
        value_10 = value_7(value_6)
        local_t2p_l53_5fc9cb59f5_10 = value_10
        value_12 = [_Cell(item) for item in ("name", "content", "httpEquiv", "media", "scheme",)]
        value_13 = _Vector(value_12, 5)
        local_t2p_l54_0591951947_13 = _Cell(value_13)
        value_15 = local_t2p_l54_0591951947_13
        value_16 = value_15
        local_t2p_l55_88de113ff7_16 = value_16
        local_t2p_l56_3eec12e389_17 = 0.0
        while True:
            value_19 = local_t2p_l56_3eec12e389_17
            value_20 = local_t2p_l55_88de113ff7_16
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_19 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l55_88de113ff7_16
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l56_3eec12e389_17
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_32 = value_28.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                local_t2p_l57_b6d032597d_32 = value_32
                value_34 = local_t2p_l57_b6d032597d_32
                value_35 = value_34 == "httpEquiv"
                if value_35:
                    value_36 = "http-equiv"
                else:
                    value_37 = local_t2p_l57_b6d032597d_32
                    value_36 = value_37
                local_t2p_l58_6c79e4146d_37 = value_36
                value_39 = local_t2p_l52_4223434bf1_3
                value_40 = local_t2p_l57_b6d032597d_32
                value_41 = local_t2p_l51_495981ac44_0
                value_42 = _Cell(value_41)
                value_43 = local_t2p_l53_5fc9cb59f5_10
                value_44 = _Cell(value_43)
                value_45 = local_t2p_l58_6c79e4146d_37
                value_46 = _Cell(value_45)
                def value_47(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_48 = capture0._value if not capture0._state else capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1._value if not capture1._state else capture1.get()
                        value_51 = value_50.clone() if value_50 is not None else None
                        value_52 = _Cell(value_51)
                        value_53 = capture2._value if not capture2._state else capture2.get()
                        value_54 = _Cell(value_53)
                        return value_47(value_49, value_52, value_54)
                    return _Function(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded, invoke, clone, state._function_code(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded), (state, capture0, capture1, capture2,))
                value_55 = value_47(value_42, value_44, value_46)
                value_56 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_39, "HTMLMetaElement.prototype", value_40, "get", value_55, True)
                value_57 = local_t2p_l52_4223434bf1_3
                value_58 = local_t2p_l57_b6d032597d_32
                value_59 = local_t2p_l51_495981ac44_0
                value_60 = _Cell(value_59)
                value_61 = local_t2p_l53_5fc9cb59f5_10
                value_62 = _Cell(value_61)
                value_63 = local_t2p_l57_b6d032597d_32
                value_64 = _Cell(value_63)
                value_65 = local_t2p_l58_6c79e4146d_37
                value_66 = _Cell(value_65)
                def value_67(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_68 = capture0._value if not capture0._state else capture0.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture1._value if not capture1._state else capture1.get()
                        value_71 = value_70.clone() if value_70 is not None else None
                        value_72 = _Cell(value_71)
                        value_73 = capture2._value if not capture2._state else capture2.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture3._value if not capture3._state else capture3.get()
                        value_76 = _Cell(value_75)
                        return value_67(value_69, value_72, value_74, value_76)
                    return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af), (state, capture0, capture1, capture2, capture3,))
                value_77 = value_67(value_60, value_62, value_64, value_66)
                value_78 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_57, "HTMLMetaElement.prototype", value_58, "set", value_77, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_79 = local_t2p_l56_3eec12e389_17
                value_80 = value_79 + 1.0
                local_t2p_l56_3eec12e389_17 = value_80
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8(state, local_t2p_l222_6f0d581dde_0, local_t2p_l223_5ab93ccfa9_1, local_t2p_l224_cf6aece5de_2, local_t2p_l225_a8efe57cb0_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8"
    if not _by_value:
        local_t2p_l222_6f0d581dde_0 = local_t2p_l222_6f0d581dde_0._value if not local_t2p_l222_6f0d581dde_0._state else local_t2p_l222_6f0d581dde_0.get()
        local_t2p_l223_5ab93ccfa9_1 = local_t2p_l223_5ab93ccfa9_1._value if not local_t2p_l223_5ab93ccfa9_1._state else local_t2p_l223_5ab93ccfa9_1.get()
        local_t2p_l224_cf6aece5de_2 = local_t2p_l224_cf6aece5de_2._value if not local_t2p_l224_cf6aece5de_2._state else local_t2p_l224_cf6aece5de_2.get()
        local_t2p_l225_a8efe57cb0_3 = local_t2p_l225_a8efe57cb0_3._value if not local_t2p_l225_a8efe57cb0_3._state else local_t2p_l225_a8efe57cb0_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8, unit_557cc4ea44b0, unit_ac73ed8aef22, unit_bc6bfd611a40, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8 = True
    try:
        value_5 = local_t2p_l225_a8efe57cb0_3
        value_6 = value_5.tag
        value_7 = value_6 == 4
        if value_7:
            value_9 = local_t2p_l225_a8efe57cb0_3
            if value_9.tag != 4:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_10, True)
            value_8 = value_11
        else:
            value_12 = -(1.0)
            value_8 = value_12
        local_t2p_l226_6c9e9c148d_12 = value_8
        value_14 = local_t2p_l223_5ab93ccfa9_1
        value_15 = value_14 < 0.0
        if value_15:
            value_17 = local_t2p_l224_cf6aece5de_2
            value_16 = value_17
        else:
            value_18 = local_t2p_l222_6f0d581dde_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
            value_21 = local_t2p_l223_5ab93ccfa9_1
            value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_20, value_21, True)
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
            value_16 = value_24
        local_t2p_l227_2d4d13c241_24 = value_16
        value_26 = local_t2p_l226_6c9e9c148d_12
        value_27 = value_26 >= 0.0
        value_28 = value_27
        if value_27:
            value_29 = local_t2p_l226_6c9e9c148d_12
            value_30 = local_t2p_l227_2d4d13c241_24
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = len(value_31.cells)
            value_33 = int(value_32) & ((1 << 64) - 1)
            value_34 = float(value_33)
            value_35 = value_29 < value_34
            value_28 = value_35
        if value_28:
            value_37 = local_t2p_l222_6f0d581dde_0
            value_38 = local_t2p_l227_2d4d13c241_24
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = local_t2p_l226_6c9e9c148d_12
            value_41 = value_40
            if math.isnan(value_41):
                value_41 = 0
            elif math.isinf(value_41):
                value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
            else:
                value_41 = int(value_41)
            value_42 = int(value_41) & ((1 << 64) - 1)
            if value_42 < 0 or value_42 >= len(value_39.cells):
                raise PortableFault(1, None)
            value_43 = value_39.cells[value_42]
            value_43 = value_43._value if not value_43._state else value_43.get()
            value_44 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_37, value_43, True)
            value_36 = value_44
        else:
            value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_36 = value_45
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d"
    if not _by_value:
        local_t2p_l398_6356d2a8f4_0 = local_t2p_l398_6356d2a8f4_0._value if not local_t2p_l398_6356d2a8f4_0._state else local_t2p_l398_6356d2a8f4_0.get()
        local_t2p_l399_3667e9a70a_1 = local_t2p_l399_3667e9a70a_1._value if not local_t2p_l399_3667e9a70a_1._state else local_t2p_l399_3667e9a70a_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d = True
    try:
        local_t2p_l400_502dc902b0_2 = 0.0
        while True:
            value_4 = local_t2p_l400_502dc902b0_2
            value_5 = local_t2p_l398_6356d2a8f4_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l398_6356d2a8f4_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l400_502dc902b0_2
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                value_20 = local_t2p_l399_3667e9a70a_1
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_19, value_20, True)
                if value_21:
                    value_22 = local_t2p_l398_6356d2a8f4_0
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = local_t2p_l400_502dc902b0_2
                    value_25 = value_24
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    if value_26 < 0 or value_26 >= len(value_23.cells):
                        raise PortableFault(1, None)
                    value_27 = value_23.cells[value_26]
                    value_27 = value_27._value if not value_27._state else value_27.get()
                    return value_27
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l400_502dc902b0_2
                value_29 = value_28 + 1.0
                local_t2p_l400_502dc902b0_2 = value_29
            except _Continue:
                continue
            except _Break:
                break
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_31 = local_t2p_l398_6356d2a8f4_0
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
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817(state, local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817"
    if not _by_value:
        local_t2p_l434_82ee72bd7a_0 = local_t2p_l434_82ee72bd7a_0._value if not local_t2p_l434_82ee72bd7a_0._state else local_t2p_l434_82ee72bd7a_0.get()
        local_t2p_l435_db9aa165d2_1 = local_t2p_l435_db9aa165d2_1._value if not local_t2p_l435_db9aa165d2_1._state else local_t2p_l435_db9aa165d2_1.get()
        local_t2p_l436_f9299e6a57_2 = local_t2p_l436_f9299e6a57_2._value if not local_t2p_l436_f9299e6a57_2._state else local_t2p_l436_f9299e6a57_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817, unit_7dbcdaa0f0fa, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l437_889804e607_4 = _Cell(value_4)
        value_6 = local_t2p_l437_889804e607_4
        value_7 = value_6
        local_t2p_l438_aa2616c465_7 = value_7
        value_9 = local_t2p_l435_db9aa165d2_1
        value_10 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_9, True)
        local_t2p_l439_3c123da189_10 = value_10
        local_t2p_l440_8d797c0d3a_11 = 0.0
        while True:
            value_13 = local_t2p_l440_8d797c0d3a_11
            value_14 = local_t2p_l439_3c123da189_10
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l438_aa2616c465_7
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l440_8d797c0d3a_11
                local_t2p_l441_8510a59661_23 = value_23
                value_25 = local_t2p_l441_8510a59661_23
                value_26 = value_25 == 0.0
                if value_26:
                    value_27 = "0"
                else:
                    value_28 = local_t2p_l441_8510a59661_23
                    value_29 = _t2p_float_text(value_28, 64, "Decimal")
                    value_27 = value_29
                value_30 = value_27
                value_31 = "" + value_30
                value_32 = value_22.capacity
                try:
                    value_22.cells.append(_Cell(value_31))
                    value_33 = len(value_22.cells)
                    value_22.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                    if value_22.capacity != value_32:
                        value_22.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l440_8d797c0d3a_11
                value_35 = value_34 + 1.0
                local_t2p_l440_8d797c0d3a_11 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = local_t2p_l436_f9299e6a57_2
        value_37 = not (value_36)
        if value_37:
            local_t2p_l442_981916214f_37 = 0.0
            while True:
                value_39 = local_t2p_l442_981916214f_37
                value_40 = local_t2p_l439_3c123da189_10
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = len(value_41.cells)
                value_43 = int(value_42) & ((1 << 64) - 1)
                value_44 = float(value_43)
                value_45 = value_39 < value_44
                value_46 = value_45
                if not value_46:
                    break
                try:
                    value_47 = local_t2p_l434_82ee72bd7a_0
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                    value_50 = local_t2p_l439_3c123da189_10
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = local_t2p_l442_981916214f_37
                    value_53 = value_52
                    if math.isnan(value_53):
                        value_53 = 0
                    elif math.isinf(value_53):
                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                    else:
                        value_53 = int(value_53)
                    value_54 = int(value_53) & ((1 << 64) - 1)
                    if value_54 < 0 or value_54 >= len(value_51.cells):
                        raise PortableFault(1, None)
                    value_55 = value_51.cells[value_54]
                    value_55 = value_55._value if not value_55._state else value_55.get()
                    value_56 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_49, value_55, True)
                    local_t2p_l443_7cdff1acde_56 = value_56
                    local_t2p_l444_0c7325cf67_57 = 0.0
                    while True:
                        value_59 = local_t2p_l444_0c7325cf67_57
                        value_60 = value_59 < 2.0
                        value_61 = value_60
                        if not value_61:
                            break
                        try:
                            value_62 = local_t2p_l444_0c7325cf67_57
                            value_63 = value_62 == 1.0
                            value_64 = value_63
                            if value_63:
                                value_65 = local_t2p_l443_7cdff1acde_56
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65._value if not value_65._state else value_65.get()
                                value_67 = (value_66._fields[3].get() if value_66._addressed & (1 << 3) else value_66._fields[3])
                                value_68 = value_67 != "http://www.w3.org/1999/xhtml"
                                value_64 = value_68
                            if value_64:
                                def value_69():
                                    nonlocal local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l442_981916214f_37, local_t2p_l444_0c7325cf67_57
                                    raise _Continue()
                                value_69()
                            else:
                                pass
                            value_70 = local_t2p_l434_82ee72bd7a_0
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70._value if not value_70._state else value_70.get()
                            value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                            value_73 = local_t2p_l439_3c123da189_10
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73._value if not value_73._state else value_73.get()
                            value_75 = local_t2p_l442_981916214f_37
                            value_76 = value_75
                            if math.isnan(value_76):
                                value_76 = 0
                            elif math.isinf(value_76):
                                value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                            else:
                                value_76 = int(value_76)
                            value_77 = int(value_76) & ((1 << 64) - 1)
                            if value_77 < 0 or value_77 >= len(value_74.cells):
                                raise PortableFault(1, None)
                            value_78 = value_74.cells[value_77]
                            value_78 = value_78._value if not value_78._state else value_78.get()
                            value_79 = local_t2p_l444_0c7325cf67_57
                            value_80 = value_79 == 0.0
                            if value_80:
                                value_81 = "id"
                            else:
                                value_81 = "name"
                            value_82 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_72, value_78, value_81, True)
                            local_t2p_l445_8af2c7bced_82 = value_82
                            value_84 = local_t2p_l445_8af2c7bced_82
                            value_85 = value_84.tag
                            value_86 = value_85 != 4
                            value_87 = value_86
                            if not value_86:
                                value_88 = local_t2p_l445_8af2c7bced_82
                                if value_88.tag != 4:
                                    raise PortableFault(1, None)
                                value_89 = (value_88._payload[0] if type(value_88._payload) is tuple else value_88._payload[0].get())
                                value_90 = value_89 == ""
                                value_87 = value_90
                            value_91 = value_87
                            if not value_87:
                                value_92 = local_t2p_l445_8af2c7bced_82
                                if value_92.tag != 4:
                                    raise PortableFault(1, None)
                                value_93 = (value_92._payload[0] if type(value_92._payload) is tuple else value_92._payload[0].get())
                                value_94 = value_93 == "length"
                                value_91 = value_94
                            value_95 = value_91
                            if not value_91:
                                value_96 = local_t2p_l445_8af2c7bced_82
                                if value_96.tag != 4:
                                    raise PortableFault(1, None)
                                value_97 = (value_96._payload[0] if type(value_96._payload) is tuple else value_96._payload[0].get())
                                value_98 = value_97 == "item"
                                value_95 = value_98
                            value_99 = value_95
                            if not value_95:
                                value_100 = local_t2p_l445_8af2c7bced_82
                                if value_100.tag != 4:
                                    raise PortableFault(1, None)
                                value_101 = (value_100._payload[0] if type(value_100._payload) is tuple else value_100._payload[0].get())
                                value_102 = value_101 == "namedItem"
                                value_99 = value_102
                            value_103 = value_99
                            if not value_99:
                                value_104 = local_t2p_l445_8af2c7bced_82
                                if value_104.tag != 4:
                                    raise PortableFault(1, None)
                                value_105 = (value_104._payload[0] if type(value_104._payload) is tuple else value_104._payload[0].get())
                                value_106 = value_105 == "constructor"
                                value_103 = value_106
                            if value_103:
                                def value_107():
                                    nonlocal local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l442_981916214f_37, local_t2p_l444_0c7325cf67_57
                                    raise _Continue()
                                value_107()
                            else:
                                pass
                            local_t2p_l446_a340583acc_107 = False
                            def value_109():
                                nonlocal local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l442_981916214f_37, local_t2p_l444_0c7325cf67_57, local_t2p_l446_a340583acc_107
                                local_t2p_l447_55e12650b7_109 = 0.0
                                while True:
                                    value_111 = local_t2p_l447_55e12650b7_109
                                    value_112 = local_t2p_l438_aa2616c465_7
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112._value if not value_112._state else value_112.get()
                                    value_114 = len(value_113.cells)
                                    value_115 = int(value_114) & ((1 << 64) - 1)
                                    value_116 = float(value_115)
                                    value_117 = value_111 < value_116
                                    value_118 = value_117
                                    if not value_118:
                                        break
                                    try:
                                        value_119 = local_t2p_l438_aa2616c465_7
                                        if value_119 is None:
                                            raise PortableFault(1, None)
                                        value_120 = value_119._value if not value_119._state else value_119.get()
                                        value_121 = local_t2p_l447_55e12650b7_109
                                        value_122 = value_121
                                        if math.isnan(value_122):
                                            value_122 = 0
                                        elif math.isinf(value_122):
                                            value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                                        else:
                                            value_122 = int(value_122)
                                        value_123 = int(value_122) & ((1 << 64) - 1)
                                        if value_123 < 0 or value_123 >= len(value_120.cells):
                                            raise PortableFault(1, None)
                                        value_124 = value_120.cells[value_123]
                                        value_124 = value_124._value if not value_124._state else value_124.get()
                                        value_125 = local_t2p_l445_8af2c7bced_82
                                        if value_125.tag != 4:
                                            raise PortableFault(1, None)
                                        value_126 = (value_125._payload[0] if type(value_125._payload) is tuple else value_125._payload[0].get())
                                        value_127 = value_124 == value_126
                                        if value_127:
                                            local_t2p_l446_a340583acc_107 = True
                                        else:
                                            pass
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        value_128 = local_t2p_l447_55e12650b7_109
                                        value_129 = value_128 + 1.0
                                        local_t2p_l447_55e12650b7_109 = value_129
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                            value_109()
                            value_130 = local_t2p_l446_a340583acc_107
                            value_131 = not (value_130)
                            if value_131:
                                def value_132():
                                    nonlocal local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l442_981916214f_37, local_t2p_l444_0c7325cf67_57, local_t2p_l446_a340583acc_107
                                    value_133 = local_t2p_l438_aa2616c465_7
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133._value if not value_133._state else value_133.get()
                                    value_135 = local_t2p_l445_8af2c7bced_82
                                    if value_135.tag != 4:
                                        raise PortableFault(1, None)
                                    value_136 = (value_135._payload[0] if type(value_135._payload) is tuple else value_135._payload[0].get())
                                    value_137 = value_134.capacity
                                    try:
                                        value_134.cells.append(_Cell(value_136))
                                        value_138 = len(value_134.cells)
                                        value_134.capacity = value_137 if value_138 <= value_137 else max(value_138, max(1, value_137 * 2))
                                        if value_134.capacity != value_137:
                                            value_134.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                value_132()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_139 = local_t2p_l444_0c7325cf67_57
                            value_140 = value_139 + 1.0
                            local_t2p_l444_0c7325cf67_57 = value_140
                        except _Continue:
                            continue
                        except _Break:
                            break
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_141 = local_t2p_l442_981916214f_37
                    value_142 = value_141 + 1.0
                    local_t2p_l442_981916214f_37 = value_142
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_143 = local_t2p_l438_aa2616c465_7
        return value_143
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_html_attributes_ts_sequen_d74120aeb9(state):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_sequen_d74120aeb9"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value
