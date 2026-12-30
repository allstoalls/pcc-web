# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_handlers_ts_Handler_682___dec8ae0eb1(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f68616e646c6572735f7473_s48616e646c65725f363832"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

    @property
    def _slot_wrapper_a622b10ddc(self):
        return self._cell(3)

    @property
    def _slot_active_9687961165(self):
        return self._cell(4)

class Type_t2p_rt_browser_handlers_ts_JsBrowserHand_2ba95cdb2b(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f68616e646c6572735f7473_s4a7342726f7773657248616e646c6572735f373737"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_slots_3b478a0a3f(self):
        return self._cell(1)

_linked_fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8 = False
def fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8 = True
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = local_t2p_l1_135d58562b_1
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_7, value_8, "Element", True)
        local_t2p_l2_2f5406a576_9 = value_9
        value_11 = local_t2p_l0_f2d30b3280_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
        value_18 = local_t2p_l2_2f5406a576_9
        value_19 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_17, value_18, True)
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
        value_22 = value_21 != "http://www.w3.org/1999/xhtml"
        if value_22:
            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            value_24 = -(1.0)
            return value_24
        else:
            pass
        value_25 = local_t2p_l2_2f5406a576_9
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86 = False
def fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, local_t2p_l6_67104717c4_3, local_t2p_l7_cf2c831fd4_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l4_683efe3e44_1 = local_t2p_l4_683efe3e44_1._value if not local_t2p_l4_683efe3e44_1._state else local_t2p_l4_683efe3e44_1.get()
        local_t2p_l5_b0cb50bf84_2 = local_t2p_l5_b0cb50bf84_2._value if not local_t2p_l5_b0cb50bf84_2._state else local_t2p_l5_b0cb50bf84_2.get()
        local_t2p_l6_67104717c4_3 = local_t2p_l6_67104717c4_3._value if not local_t2p_l6_67104717c4_3._state else local_t2p_l6_67104717c4_3.get()
    global _linked_fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86, unit_232313f05355, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86 = True
    try:
        local_t2p_l8_73d7c64049_5 = 0.0
        while True:
            value_7 = local_t2p_l8_73d7c64049_5
            value_8 = local_t2p_l3_4724bf89c3_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_7 < value_14
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l3_4724bf89c3_0
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l8_73d7c64049_5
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
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                value_27 = local_t2p_l4_683efe3e44_1
                value_28 = value_26 == value_27
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l3_4724bf89c3_0
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l8_73d7c64049_5
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    if value_36 < 0 or value_36 >= len(value_33.cells):
                        raise PortableFault(1, None)
                    value_37 = value_33.cells[value_36]
                    value_37 = value_37._value if not value_37._state else value_37.get()
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                    value_40 = local_t2p_l5_b0cb50bf84_2
                    value_41 = value_39 == value_40
                    value_29 = value_41
                if value_29:
                    value_42 = local_t2p_l3_4724bf89c3_0
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = local_t2p_l8_73d7c64049_5
                    value_47 = value_46
                    if math.isnan(value_47):
                        value_47 = 0
                    elif math.isinf(value_47):
                        value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                    else:
                        value_47 = int(value_47)
                    value_48 = int(value_47) & ((1 << 64) - 1)
                    if value_48 < 0 or value_48 >= len(value_45.cells):
                        raise PortableFault(1, None)
                    value_49 = value_45.cells[value_48]
                    value_49 = value_49._value if not value_49._state else value_49.get()
                    return value_49
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l8_73d7c64049_5
                value_51 = value_50 + 1.0
                local_t2p_l8_73d7c64049_5 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = local_t2p_l3_4724bf89c3_0
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
        value_59 = local_t2p_l4_683efe3e44_1
        value_60 = local_t2p_l5_b0cb50bf84_2
        value_61 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_58, value_59, value_60, True)
        local_t2p_l9_48b1474cb7_61 = value_61
        value_63 = local_t2p_l9_48b1474cb7_61
        value_64 = value_63.tag
        value_65 = value_64 == 4
        value_66 = value_65
        if value_65:
            value_67 = local_t2p_l9_48b1474cb7_61
            if value_67.tag != 4:
                raise PortableFault(1, None)
            value_68 = (value_67._payload[0] if type(value_67._payload) is tuple else value_67._payload[0].get())
            value_69 = value_68 != ""
            value_66 = value_69
        if value_66:
            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: inline HTML event handler needs original CSP and source compilation", True)
        else:
            pass
        value_71 = local_t2p_l4_683efe3e44_1
        value_72 = local_t2p_l5_b0cb50bf84_2
        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_75 = Type_t2p_rt_browser_handlers_ts_Handler_682___dec8ae0eb1(value_71, value_72, value_73, value_74, False)
        local_t2p_l10_bfb1783f2d_75 = _Cell(value_75)
        value_77 = local_t2p_l10_bfb1783f2d_75
        value_78 = value_77
        local_t2p_l11_3de17e38ad_78 = value_78
        value_80 = None
        try:
            value_82 = local_t2p_l11_3de17e38ad_78
            if value_82 is None:
                raise PortableFault(1, None)
            value_83 = value_82._value if not value_82._state else value_82.get()
            value_81 = value_83
        except PortableFault as value_84:
            value_80 = value_84
            value_81 = None
        value_85 = local_t2p_l3_4724bf89c3_0
        value_86 = _Cell(value_85)
        value_87 = local_t2p_l6_67104717c4_3
        value_88 = _Cell(value_87)
        value_89 = local_t2p_l11_3de17e38ad_78
        value_90 = _Cell(value_89)
        def value_91(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_92 = capture0._value if not capture0._state else capture0.get()
                value_93 = _Cell(value_92)
                value_94 = capture1._value if not capture1._state else capture1.get()
                value_95 = _storage._copy_e18b50ad06c684(value_94, True)
                value_96 = _Cell(value_95)
                value_97 = capture2._value if not capture2._state else capture2.get()
                value_98 = _Cell(value_97)
                return value_91(value_93, value_96, value_98)
            return _Function(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe, invoke, clone, state._function_code(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe), (state, capture0, capture1, capture2,))
        value_99 = value_91(value_86, value_88, value_90)
        value_100 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_99, True)
        if value_80 is not None:
            raise value_80
        value_81._cell(3).value = value_100
        value_101 = local_t2p_l3_4724bf89c3_0
        if value_101 is None:
            raise PortableFault(1, None)
        value_102 = value_101._value if not value_101._state else value_101.get()
        value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
        if value_103 is None:
            raise PortableFault(1, None)
        value_104 = value_103._value if not value_103._state else value_103.get()
        value_105 = local_t2p_l11_3de17e38ad_78
        value_106 = value_104.capacity
        try:
            value_104.cells.append(_Cell(value_105))
            value_107 = len(value_104.cells)
            value_104.capacity = value_106 if value_107 <= value_106 else max(value_107, max(1, value_106 * 2))
            if value_104.capacity != value_106:
                value_104.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_108 = local_t2p_l11_3de17e38ad_78
        return value_108
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c = False
def fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c(state, local_t2p_l12_ce5cecb714_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
    global _linked_fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c = True
    try:
        value_2 = local_t2p_l12_ce5cecb714_0
        value_3 = _Vector([], 0)
        local_t2p_l13_7c5e0b83ce_3 = _Cell(value_3)
        value_5 = local_t2p_l13_7c5e0b83ce_3
        value_6 = value_5
        value_7 = Type_t2p_rt_browser_handlers_ts_JsBrowserHand_2ba95cdb2b(value_2, value_6)
        local_t2p_l14_1e0578a88a_7 = _Cell(value_7)
        value_9 = local_t2p_l14_1e0578a88a_7
        value_10 = value_9
        local_t2p_l15_c11a0aeb31_10 = value_10
        value_12 = local_t2p_l12_ce5cecb714_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
        value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_14, "HTMLElement", True, True)
        local_t2p_l16_0ee134e0ea_15 = value_15
        value_17 = [_Cell(item) for item in ("click", "dblclick", "input", "change", "focus", "blur", "load", "error", "submit",)]
        value_18 = _Vector(value_17, 9)
        local_t2p_l17_abcbcd630c_18 = _Cell(value_18)
        value_20 = local_t2p_l17_abcbcd630c_18
        value_21 = value_20
        local_t2p_l18_8601e4b9fd_21 = value_21
        local_t2p_l19_4c1a73dcb3_22 = 0.0
        while True:
            value_24 = local_t2p_l19_4c1a73dcb3_22
            value_25 = local_t2p_l18_8601e4b9fd_21
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = len(value_26.cells)
            value_28 = int(value_27) & ((1 << 64) - 1)
            value_29 = float(value_28)
            value_30 = value_24 < value_29
            value_31 = value_30
            if not value_31:
                break
            try:
                value_32 = local_t2p_l18_8601e4b9fd_21
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l19_4c1a73dcb3_22
                value_35 = value_34
                if math.isnan(value_35):
                    value_35 = 0
                elif math.isinf(value_35):
                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                else:
                    value_35 = int(value_35)
                value_36 = int(value_35) & ((1 << 64) - 1)
                if value_36 < 0 or value_36 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_37 = value_33.cells[value_36]
                value_37 = value_37._value if not value_37._state else value_37.get()
                local_t2p_l20_414de710bd_37 = value_37
                value_39 = local_t2p_l20_414de710bd_37
                value_40 = "on" + value_39
                local_t2p_l21_5df930dc86_40 = value_40
                value_42 = local_t2p_l16_0ee134e0ea_15
                value_43 = local_t2p_l21_5df930dc86_40
                value_44 = local_t2p_l15_c11a0aeb31_10
                value_45 = _Cell(value_44)
                value_46 = local_t2p_l20_414de710bd_37
                value_47 = _Cell(value_46)
                value_48 = local_t2p_l21_5df930dc86_40
                value_49 = _Cell(value_48)
                def value_50(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_51 = capture0._value if not capture0._state else capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1._value if not capture1._state else capture1.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture2._value if not capture2._state else capture2.get()
                        value_56 = _Cell(value_55)
                        return value_50(value_52, value_54, value_56)
                    return _Function(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3, invoke, clone, state._function_code(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3), (state, capture0, capture1, capture2,))
                value_57 = value_50(value_45, value_47, value_49)
                value_58 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_42, "HTMLElement.prototype", value_43, "get", value_57, True)
                value_59 = local_t2p_l16_0ee134e0ea_15
                value_60 = local_t2p_l21_5df930dc86_40
                value_61 = local_t2p_l12_ce5cecb714_0
                value_62 = _Cell(value_61)
                value_63 = local_t2p_l15_c11a0aeb31_10
                value_64 = _Cell(value_63)
                value_65 = local_t2p_l20_414de710bd_37
                value_66 = _Cell(value_65)
                value_67 = local_t2p_l21_5df930dc86_40
                value_68 = _Cell(value_67)
                def value_69(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_70 = capture0._value if not capture0._state else capture0.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture1._value if not capture1._state else capture1.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture2._value if not capture2._state else capture2.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture3._value if not capture3._state else capture3.get()
                        value_77 = _Cell(value_76)
                        return value_69(value_71, value_73, value_75, value_77)
                    return _Function(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc, invoke, clone, state._function_code(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc), (state, capture0, capture1, capture2, capture3,))
                value_78 = value_69(value_62, value_64, value_66, value_68)
                value_79 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_59, "HTMLElement.prototype", value_60, "set", value_78, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_80 = local_t2p_l19_4c1a73dcb3_22
                value_81 = value_80 + 1.0
                local_t2p_l19_4c1a73dcb3_22 = value_81
            except _Continue:
                continue
            except _Break:
                break
        value_82 = local_t2p_l12_ce5cecb714_0
        if value_82 is None:
            raise PortableFault(1, None)
        value_83 = value_82._value if not value_82._state else value_82.get()
        value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
        if value_84 is None:
            raise PortableFault(1, None)
        value_85 = value_84._value if not value_84._state else value_84.get()
        value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
        if value_86 is None:
            raise PortableFault(1, None)
        value_87 = value_86._value if not value_86._state else value_86.get()
        value_88 = (value_87._fields[6].get() if value_87._addressed & (1 << 6) else value_87._fields[6])
        local_t2p_l22_ac72df1520_88 = value_88
        value_90 = None
        try:
            value_92 = local_t2p_l12_ce5cecb714_0
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
            if value_94 is None:
                raise PortableFault(1, None)
            value_95 = value_94._value if not value_94._state else value_94.get()
            value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
            if value_96 is None:
                raise PortableFault(1, None)
            value_97 = value_96._value if not value_96._state else value_96.get()
            value_91 = value_97
        except PortableFault as value_98:
            value_90 = value_98
            value_91 = None
        value_99 = local_t2p_l18_8601e4b9fd_21
        value_100 = _Cell(value_99)
        value_101 = local_t2p_l22_ac72df1520_88
        value_102 = _Cell(value_101)
        def value_103(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_104 = capture0._value if not capture0._state else capture0.get()
                value_105 = _Cell(value_104)
                value_106 = capture1._value if not capture1._state else capture1.get()
                value_107 = value_106.clone() if value_106 is not None else None
                value_108 = _Cell(value_107)
                return value_103(value_105, value_108)
            return _Function(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1, invoke, clone, state._function_code(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1), (state, capture0, capture1,))
        value_109 = value_103(value_100, value_102)
        if value_90 is not None:
            raise value_90
        value_91._cell(6).value = value_109
        value_110 = local_t2p_l15_c11a0aeb31_10
        return value_110
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_handlers_ts_jsBrowserHand_03507f5611(state, local_t2p_l23_70c7383ef8_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_handlers_ts_jsBrowserHand_03507f5611"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l23_70c7383ef8_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = _Vector([], 0)
        local_t2p_l24_80c640f929_7 = _Cell(value_7)
        value_9 = local_t2p_l24_80c640f929_7
        value_10 = value_9
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe = False
def fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
        local_t2p_l27_bbe1d21ecf_2 = local_t2p_l27_bbe1d21ecf_2._value if not local_t2p_l27_bbe1d21ecf_2._state else local_t2p_l27_bbe1d21ecf_2.get()
        local_t2p_l29_4c5d1997b2_4 = local_t2p_l29_4c5d1997b2_4._value if not local_t2p_l29_4c5d1997b2_4._state else local_t2p_l29_4c5d1997b2_4.get()
    global _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe = True
    try:
        value_6 = local_t2p_l27_bbe1d21ecf_2
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: noncallable HTML handler object needs its native report protocol", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l27_bbe1d21ecf_2
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
        value_15 = local_t2p_l26_3953cfda15_1
        value_16 = local_t2p_l29_4c5d1997b2_4
        value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_14, value_15, value_16, True)
        local_t2p_l30_f4b3324412_17 = value_17
        value_19 = local_t2p_l30_f4b3324412_17
        value_20 = value_19.tag
        value_21 = value_20 == 2
        value_22 = value_21
        if value_21:
            value_23 = local_t2p_l30_f4b3324412_17
            if value_23.tag != 2:
                raise PortableFault(1, None)
            value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
            value_25 = not (value_24)
            value_22 = value_25
        if value_22:
            value_26 = local_t2p_l25_e68f9c066f_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
            value_29 = local_t2p_l29_4c5d1997b2_4
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = 0.0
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
            value_34 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_28, value_33, True)
            value_35 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_34, True)
        else:
            pass
        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
        local_t2p_l33_2273933e52_2 = local_t2p_l33_2273933e52_2._value if not local_t2p_l33_2273933e52_2._state else local_t2p_l33_2273933e52_2.get()
        local_t2p_l34_ff37ecc8ca_3 = local_t2p_l34_ff37ecc8ca_3._value if not local_t2p_l34_ff37ecc8ca_3._state else local_t2p_l34_ff37ecc8ca_3.get()
    try:
        value_6 = local_t2p_l31_c45a39a612_0
        value_7 = local_t2p_l31_c45a39a612_0
        value_8 = local_t2p_l34_ff37ecc8ca_3
        value_9 = fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8(state, value_7, value_8, True)
        value_10 = local_t2p_l33_2273933e52_2
        value_11 = local_t2p_l34_ff37ecc8ca_3
        value_12 = local_t2p_l32_adacdc6612_1
        value_13 = _Cell(value_12)
        value_14 = fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86(state, value_6, value_9, value_10, value_11, value_13, True)
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc = False
def fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l41_2e65edf862_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l38_1ba6fabe56_2 = local_t2p_l38_1ba6fabe56_2._value if not local_t2p_l38_1ba6fabe56_2._state else local_t2p_l38_1ba6fabe56_2.get()
        local_t2p_l39_f5e4bdac94_3 = local_t2p_l39_f5e4bdac94_3._value if not local_t2p_l39_f5e4bdac94_3._state else local_t2p_l39_f5e4bdac94_3.get()
        local_t2p_l40_8779ef86a9_4 = local_t2p_l40_8779ef86a9_4._value if not local_t2p_l40_8779ef86a9_4._state else local_t2p_l40_8779ef86a9_4.get()
        local_t2p_l41_2e65edf862_5 = local_t2p_l41_2e65edf862_5._value if not local_t2p_l41_2e65edf862_5._state else local_t2p_l41_2e65edf862_5.get()
    global _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_b33da46ed721, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc = True
    try:
        value_7 = local_t2p_l37_91a9f6584d_1
        value_8 = local_t2p_l40_8779ef86a9_4
        value_9 = fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8(state, value_7, value_8, True)
        local_t2p_l42_cf6373f4d7_9 = value_9
        value_11 = local_t2p_l41_2e65edf862_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 == 0.0
        if value_16:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: direct HTML handler setter needs its original argument protocol", True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l37_91a9f6584d_1
        value_19 = local_t2p_l42_cf6373f4d7_9
        value_20 = local_t2p_l39_f5e4bdac94_3
        value_21 = local_t2p_l40_8779ef86a9_4
        value_22 = local_t2p_l38_1ba6fabe56_2
        value_23 = _Cell(value_22)
        value_24 = fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86(state, value_18, value_19, value_20, value_21, value_23, True)
        local_t2p_l43_afdf41e8b9_24 = value_24
        value_26 = local_t2p_l41_2e65edf862_5
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = 0.0
        if math.isnan(value_28):
            value_28 = 0
        elif math.isinf(value_28):
            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
        else:
            value_28 = int(value_28)
        value_29 = int(value_28) & ((1 << 64) - 1)
        if value_29 < 0 or value_29 >= len(value_27.cells):
            raise PortableFault(1, None)
        value_30 = value_27.cells[value_29]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = value_30.tag
        value_32 = value_31 == 7
        if value_32:
            value_34 = local_t2p_l41_2e65edf862_5
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = 0.0
            if math.isnan(value_36):
                value_36 = 0
            elif math.isinf(value_36):
                value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
            else:
                value_36 = int(value_36)
            value_37 = int(value_36) & ((1 << 64) - 1)
            if value_37 < 0 or value_37 >= len(value_35.cells):
                raise PortableFault(1, None)
            value_38 = value_35.cells[value_37]
            value_38 = value_38._value if not value_38._state else value_38.get()
            value_33 = value_38
        else:
            value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_33 = value_39
        local_t2p_l44_98e87f3811_39 = value_33
        value_41 = local_t2p_l44_98e87f3811_39
        value_42 = value_41.tag
        value_43 = value_42 == 7
        local_t2p_l45_43479e4ff3_43 = value_43
        value_45 = None
        try:
            value_47 = local_t2p_l43_afdf41e8b9_24
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_46 = value_48
        except PortableFault as value_49:
            value_45 = value_49
            value_46 = None
        value_50 = local_t2p_l44_98e87f3811_39
        if value_45 is not None:
            raise value_45
        value_46._cell(2).value = value_50
        value_51 = local_t2p_l45_43479e4ff3_43
        value_52 = value_51
        if value_51:
            value_53 = local_t2p_l43_afdf41e8b9_24
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
            value_56 = not (value_55)
            value_52 = value_56
        if value_52:
            value_57 = local_t2p_l36_817f2a98e4_0
            value_58 = local_t2p_l40_8779ef86a9_4
            value_59 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_57, value_58, True)
            value_60 = local_t2p_l38_1ba6fabe56_2
            value_61 = local_t2p_l43_afdf41e8b9_24
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[3].get() if value_62._addressed & (1 << 3) else value_62._fields[3])
            value_64 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_59, value_60, value_63, False, False, False, True)
        else:
            pass
        value_65 = local_t2p_l45_43479e4ff3_43
        value_66 = not (value_65)
        value_67 = value_66
        if value_66:
            value_68 = local_t2p_l43_afdf41e8b9_24
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = (value_69._fields[4].get() if value_69._addressed & (1 << 4) else value_69._fields[4])
            value_67 = value_70
        if value_67:
            value_71 = local_t2p_l36_817f2a98e4_0
            value_72 = local_t2p_l40_8779ef86a9_4
            value_73 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_71, value_72, True)
            value_74 = local_t2p_l38_1ba6fabe56_2
            value_75 = local_t2p_l43_afdf41e8b9_24
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = (value_76._fields[3].get() if value_76._addressed & (1 << 3) else value_76._fields[3])
            value_78 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_73, value_74, value_77, False, True)
        else:
            pass
        value_79 = None
        try:
            value_81 = local_t2p_l43_afdf41e8b9_24
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_80 = value_82
        except PortableFault as value_83:
            value_79 = value_83
            value_80 = None
        value_84 = local_t2p_l45_43479e4ff3_43
        if value_79 is not None:
            raise value_79
        value_80._cell(4).value = value_84
        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_85
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1 = False
def fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
        local_t2p_l48_6e13c3f6c3_2 = local_t2p_l48_6e13c3f6c3_2._value if not local_t2p_l48_6e13c3f6c3_2._state else local_t2p_l48_6e13c3f6c3_2.get()
        local_t2p_l49_dfa465f779_3 = local_t2p_l49_dfa465f779_3._value if not local_t2p_l49_dfa465f779_3._state else local_t2p_l49_dfa465f779_3.get()
    global _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1 = True
    try:
        value_5 = local_t2p_l47_e24738c294_1
        value_6 = local_t2p_l48_6e13c3f6c3_2
        value_7 = local_t2p_l49_dfa465f779_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_8 = value_5.invoke(value_6, value_7)
        local_t2p_l50_a93244f920_8 = 0.0
        while True:
            value_10 = local_t2p_l50_a93244f920_8
            value_11 = local_t2p_l46_1d7e83e9bb_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_10 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l49_dfa465f779_3
                value_19 = local_t2p_l46_1d7e83e9bb_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l50_a93244f920_8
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
                value_25 = "on" + value_24
                value_26 = value_18 == value_25
                if value_26:
                    value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: HTML handler attributes need original CSP and source compilation", True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l50_a93244f920_8
                value_29 = value_28 + 1.0
                local_t2p_l50_a93244f920_8 = value_29
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value
