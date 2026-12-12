# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_media_ts_QueryList_795____9a0820044e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566366436353634363936313566373437335f733531373536353732373934633639373337343566333733393335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(1)

    @property
    def _slot_query_a8b771920b(self):
        return self._cell(2)

    @property
    def _slot_reported_8e752bb981(self):
        return self._cell(3)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(4)

    @property
    def _slot_wrapper_a622b10ddc(self):
        return self._cell(5)

class Type_t2p_rt_browser_media_ts_JsBrowserMedia_9_b5b34cb1fc(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566366436353634363936313566373437335f73346137333432373236663737373336353732346436353634363936313566333933363333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(1)

    @property
    def _slot_lists_4c14c4a453(self):
        return self._cell(2)

    @property
    def _slot_matchMedia_43950bb143(self):
        return self._cell(3)

def fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, local_t2p_l5899_0412408fc4_0, local_t2p_l5900_d6143dad24_1) -> bool:
    "Generated function: fn_t2p_rt_browser_media_ts_selected_1071____577fac4033"
    with state._heap.frame(state, (local_t2p_l5899_0412408fc4_0, local_t2p_l5900_d6143dad24_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5899_0412408fc4_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                if value_5:
                    value_7 = local_t2p_l5900_d6143dad24_1.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    value_6 = value_9
                else:
                    value_10 = local_t2p_l5900_d6143dad24_1.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                    value_6 = value_12
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204 = False
def fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, local_t2p_l5901_32269b25e1_0, local_t2p_l5902_797153a108_1):
    "Generated function: fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204"
    global _linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204 = True
    with state._heap.frame(state, (local_t2p_l5901_32269b25e1_0, local_t2p_l5902_797153a108_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5903_510894c5d4_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l5903_510894c5d4_2
                            value_5 = local_t2p_l5901_32269b25e1_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l5901_32269b25e1_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l5903_510894c5d4_2
                                value_19 = _roots.keep(value_18)
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l5902_797153a108_1.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_25, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l5901_32269b25e1_0.get()
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = local_t2p_l5903_510894c5d4_2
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
                                        value_37 = value_33.cells[value_36].get()
                                        _roots.operands[0].append(value_37)
                                        return value_37
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_38 = local_t2p_l5903_510894c5d4_2
                                value_39 = value_38 + 1.0
                                local_t2p_l5903_510894c5d4_2 = value_39
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_40 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_40)
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_40)
                _roots.operands[-1].append(value_41)
            try:
                value_42 = local_t2p_l5901_32269b25e1_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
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
                value_48 = value_45.cells[value_47].get()
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e = False
def fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e(state, local_t2p_l5904_089dcb574a_0, local_t2p_l5905_fbb4c8c3cf_1):
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e"
    global _linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e, unit_1b146fe98089, unit_557cc4ea44b0, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e = True
    with state._heap.frame(state, (local_t2p_l5904_089dcb574a_0, local_t2p_l5905_fbb4c8c3cf_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l5904_089dcb574a_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = local_t2p_l5905_fbb4c8c3cf_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l5906_7367b76b3d_5 = _roots.bind(_Cell(value_5))
                            finally:
                                _roots.heap.poll()
                            value_7 = _roots.keep(local_t2p_l5906_7367b76b3d_5)
                            value_8 = _roots.keep(value_7)
                        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_9)
                        value_10 = _roots.keep(Type_t2p_rt_browser_media_ts_JsBrowserMedia_9_b5b34cb1fc(value_3, value_4, value_8, value_9))
                        local_t2p_l5907_cb42007970_10 = _roots.bind(_Cell(value_10))
                    value_12 = _roots.keep(local_t2p_l5907_cb42007970_10)
                    value_13 = _roots.keep(value_12)
                local_t2p_l5908_b4f55f0cb3_13 = _roots.bind(_Cell(value_13))
            try:
                value_15 = local_t2p_l5904_089dcb574a_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                local_t2p_l5909_e185e422af_18 = _roots.bind(_Cell(value_18))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_20 = local_t2p_l5904_089dcb574a_0.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("MediaQueryList")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(True)
                _roots.operands[-1].append(value_25)
                value_26 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_23, value_24, value_25)
                _roots.operands[-1].append(value_26)
                local_t2p_l5910_ec468dd215_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                value_28 = _Cell("matchMedia")
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(1.0)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("function matchMedia() { [native code] }")
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(True)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l5904_089dcb574a_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l5908_b4f55f0cb3_13.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l5909_e185e422af_18.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l5910_ec468dd215_26.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture1.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture2.get()
                        value_49 = _storage._copy_37f69ecb266d05(value_48, True)
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _storage._copy_37f69ecb266d05(value_51, True)
                        value_53 = _Cell(value_52)
                        return value_43(value_45, value_47, value_50, value_53)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d), (state, capture0, capture1, capture2, capture3,))
                value_54 = _roots.keep(value_43(value_34, value_36, value_39, value_42))
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_28, value_29, value_30, value_31, value_32, value_55)
                _roots.operands[-1].append(value_56)
                local_t2p_l5911_98d63a2d5f_56 = _roots.bind(_Cell(value_56))
            try:
                value_58 = None
                try:
                    value_60 = local_t2p_l5908_b4f55f0cb3_13.get()
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    value_59 = value_61
                except PortableFault as value_62:
                    value_58 = value_62
                    value_59 = None
                value_63 = local_t2p_l5911_98d63a2d5f_56.get()
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                if value_58 is not None:
                    raise value_58
                value_59._cell(3).value = _storage._store_37f69ecb266d05(value_59._cell(3).value, value_64)
            finally:
                _roots.heap.poll()
            try:
                value_65 = local_t2p_l5908_b4f55f0cb3_13.get()
                local_t2p_l5912_944805674e_65 = _roots.bind(_Cell(value_65))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_67 = local_t2p_l5909_e185e422af_18.get()
                _roots.operands[-1].append(value_67)
                value_68 = _storage._read_tag_37f69ecb266d05(value_67, _roots.operands[-1])
                value_69 = value_68 == 6
                if value_69:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l5913_4580442697_69 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_71 = local_t2p_l5913_4580442697_69
                                    value_72 = local_t2p_l5909_e185e422af_18.get()
                                    if value_72.tag != 6:
                                        raise PortableFault(1, None)
                                    value_73 = value_72._read(0)
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    value_77 = len(value_76.cells)
                                    value_78 = int(value_77) & ((1 << 64) - 1)
                                    value_79 = float(value_78)
                                    value_80 = value_71 < value_79
                                    value_81 = value_80
                                finally:
                                    _roots.heap.poll()
                                if not value_81:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_82 = local_t2p_l5909_e185e422af_18.get()
                                            if value_82.tag != 6:
                                                raise PortableFault(1, None)
                                            value_83 = value_82._read(0)
                                            if value_83 is None:
                                                raise PortableFault(1, None)
                                            value_84 = value_83.get()
                                            value_85 = (value_84._fields[3].get() if value_84._addressed & (1 << 3) else value_84._fields[3])
                                            if value_85 is None:
                                                raise PortableFault(1, None)
                                            value_86 = value_85.get()
                                            value_87 = local_t2p_l5913_4580442697_69
                                            value_88 = value_87
                                            if math.isnan(value_88):
                                                value_88 = 0
                                            elif math.isinf(value_88):
                                                value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                            else:
                                                value_88 = int(value_88)
                                            value_89 = int(value_88) & ((1 << 64) - 1)
                                            if value_89 < 0 or value_89 >= len(value_86.cells):
                                                raise PortableFault(1, None)
                                            value_90 = value_86.cells[value_89].get()
                                            local_t2p_l5914_ee19b846a3_90 = _roots.bind(_Cell(value_90))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_92 = local_t2p_l5914_ee19b846a3_90.get()
                                            _roots.operands[-1].append(value_92)
                                            if value_92 is None:
                                                raise PortableFault(1, None)
                                            value_93 = value_92.get()
                                            _roots.operands[-1].append(value_93)
                                            value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                                            _roots.operands[-1].append(value_94)
                                            value_95 = _storage._read_tag_37f69ecb266d05(value_94, _roots.operands[-1])
                                            value_96 = value_95 == 4
                                            value_97 = value_96
                                            if value_96:
                                                value_98 = local_t2p_l5914_ee19b846a3_90.get()
                                                _roots.operands[-1].append(value_98)
                                                if value_98 is None:
                                                    raise PortableFault(1, None)
                                                value_99 = value_98.get()
                                                _roots.operands[-1].append(value_99)
                                                value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                                                _roots.operands[-1].append(value_100)
                                                if value_100.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_101 = value_100._read(0)
                                                value_102 = value_101 == "matchMedia"
                                                value_97 = value_102
                                            if value_97:
                                                def value_103():
                                                    nonlocal local_t2p_l5913_4580442697_69
                                                    try:
                                                        value_104 = None
                                                        try:
                                                            value_106 = local_t2p_l5914_ee19b846a3_90.get()
                                                            if value_106 is None:
                                                                raise PortableFault(1, None)
                                                            value_107 = value_106.get()
                                                            value_105 = value_107
                                                        except PortableFault as value_108:
                                                            value_104 = value_108
                                                            value_105 = None
                                                        value_109 = local_t2p_l5911_98d63a2d5f_56.get()
                                                        value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                                        if value_104 is not None:
                                                            raise value_104
                                                        value_105._cell(1).value = _storage._store_37f69ecb266d05(value_105._cell(1).value, value_110)
                                                    finally:
                                                        _roots.heap.poll()
                                                    try:
                                                        value_111 = None
                                                        try:
                                                            value_113 = local_t2p_l5914_ee19b846a3_90.get()
                                                            if value_113 is None:
                                                                raise PortableFault(1, None)
                                                            value_114 = value_113.get()
                                                            value_112 = value_114
                                                        except PortableFault as value_115:
                                                            value_111 = value_115
                                                            value_112 = None
                                                        if value_111 is not None:
                                                            raise value_111
                                                        value_112._cell(8).value = ""
                                                    finally:
                                                        _roots.heap.poll()
                                                value_103()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_116 = local_t2p_l5913_4580442697_69
                                        value_117 = value_116 + 1.0
                                        local_t2p_l5913_4580442697_69 = value_117
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_118 = local_t2p_l5910_ec468dd215_26.get()
                _roots.operands[-1].append(value_118)
                value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                _roots.operands[-1].append(value_119)
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                value_121 = _Cell("MediaQueryList.prototype")
                _roots.operands[-1].append(value_121)
                value_122 = _Cell("media")
                _roots.operands[-1].append(value_122)
                value_123 = _Cell("get")
                _roots.operands[-1].append(value_123)
                value_124 = local_t2p_l5912_944805674e_65.get()
                _roots.operands[-1].append(value_124)
                value_125 = _Cell(value_124)
                _roots.operands[-1].append(value_125)
                def value_126(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_127 = capture0.get()
                        value_128 = _Cell(value_127)
                        return value_126(value_128)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c), (state, capture0,))
                value_129 = _roots.keep(value_126(value_125))
                value_130 = _Cell(value_129)
                _roots.operands[-1].append(value_130)
                value_131 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_120, value_121, value_122, value_123, value_130)
                _roots.operands[-1].append(value_131)
            with _roots.heap.statement_context:
                value_132 = local_t2p_l5910_ec468dd215_26.get()
                _roots.operands[-1].append(value_132)
                value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = _Cell("MediaQueryList.prototype")
                _roots.operands[-1].append(value_135)
                value_136 = _Cell("matches")
                _roots.operands[-1].append(value_136)
                value_137 = _Cell("get")
                _roots.operands[-1].append(value_137)
                value_138 = local_t2p_l5912_944805674e_65.get()
                _roots.operands[-1].append(value_138)
                value_139 = _Cell(value_138)
                _roots.operands[-1].append(value_139)
                def value_140(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_141 = capture0.get()
                        value_142 = _Cell(value_141)
                        return value_140(value_142)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1), (state, capture0,))
                value_143 = _roots.keep(value_140(value_139))
                value_144 = _Cell(value_143)
                _roots.operands[-1].append(value_144)
                value_145 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_134, value_135, value_136, value_137, value_144)
                _roots.operands[-1].append(value_145)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5915_525e8a1b77_145 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_147 = local_t2p_l5915_525e8a1b77_145
                            value_148 = value_147 < 2.0
                            value_149 = value_148
                        finally:
                            _roots.heap.poll()
                        if not value_149:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_150 = local_t2p_l5915_525e8a1b77_145
                                value_151 = value_150 == 0.0
                                if value_151:
                                    value_152 = "addListener"
                                else:
                                    value_152 = "removeListener"
                                local_t2p_l5916_0972da2804_152 = value_152
                            with _roots.heap.statement_context:
                                value_154 = local_t2p_l5910_ec468dd215_26.get()
                                _roots.operands[-1].append(value_154)
                                value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                                _roots.operands[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _roots.operands[-1].append(value_156)
                                value_157 = _Cell("MediaQueryList.prototype")
                                _roots.operands[-1].append(value_157)
                                value_158 = local_t2p_l5916_0972da2804_152
                                value_159 = _Cell(value_158)
                                _roots.operands[-1].append(value_159)
                                value_160 = _Cell("value")
                                _roots.operands[-1].append(value_160)
                                value_161 = local_t2p_l5904_089dcb574a_0.get()
                                _roots.operands[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _roots.operands[-1].append(value_162)
                                value_163 = local_t2p_l5912_944805674e_65.get()
                                _roots.operands[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _roots.operands[-1].append(value_164)
                                value_165 = local_t2p_l5916_0972da2804_152
                                value_166 = _Cell(value_165)
                                _roots.operands[-1].append(value_166)
                                def value_167(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_168 = capture0.get()
                                        value_169 = _Cell(value_168)
                                        value_170 = capture1.get()
                                        value_171 = _Cell(value_170)
                                        value_172 = capture2.get()
                                        value_173 = _Cell(value_172)
                                        return value_167(value_169, value_171, value_173)
                                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4), (state, capture0, capture1, capture2,))
                                value_174 = _roots.keep(value_167(value_162, value_164, value_166))
                                value_175 = _Cell(value_174)
                                _roots.operands[-1].append(value_175)
                                value_176 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_156, value_157, value_159, value_160, value_175)
                                _roots.operands[-1].append(value_176)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_177 = local_t2p_l5915_525e8a1b77_145
                                value_178 = value_177 + 1.0
                                local_t2p_l5915_525e8a1b77_145 = value_178
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_179 = local_t2p_l5910_ec468dd215_26.get()
                _roots.operands[-1].append(value_179)
                value_180 = _storage._copy_37f69ecb266d05(value_179, False)
                _roots.operands[-1].append(value_180)
                value_181 = _Cell(value_180)
                _roots.operands[-1].append(value_181)
                value_182 = _Cell("MediaQueryList.prototype")
                _roots.operands[-1].append(value_182)
                value_183 = _Cell("onchange")
                _roots.operands[-1].append(value_183)
                value_184 = _Cell("get")
                _roots.operands[-1].append(value_184)
                value_185 = local_t2p_l5912_944805674e_65.get()
                _roots.operands[-1].append(value_185)
                value_186 = _Cell(value_185)
                _roots.operands[-1].append(value_186)
                def value_187(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_188 = capture0.get()
                        value_189 = _Cell(value_188)
                        return value_187(value_189)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6), (state, capture0,))
                value_190 = _roots.keep(value_187(value_186))
                value_191 = _Cell(value_190)
                _roots.operands[-1].append(value_191)
                value_192 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_181, value_182, value_183, value_184, value_191)
                _roots.operands[-1].append(value_192)
            with _roots.heap.statement_context:
                value_193 = local_t2p_l5910_ec468dd215_26.get()
                _roots.operands[-1].append(value_193)
                value_194 = _storage._copy_37f69ecb266d05(value_193, False)
                _roots.operands[-1].append(value_194)
                value_195 = _Cell(value_194)
                _roots.operands[-1].append(value_195)
                value_196 = _Cell("MediaQueryList.prototype")
                _roots.operands[-1].append(value_196)
                value_197 = _Cell("onchange")
                _roots.operands[-1].append(value_197)
                value_198 = _Cell("set")
                _roots.operands[-1].append(value_198)
                value_199 = local_t2p_l5904_089dcb574a_0.get()
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(value_199)
                _roots.operands[-1].append(value_200)
                value_201 = local_t2p_l5912_944805674e_65.get()
                _roots.operands[-1].append(value_201)
                value_202 = _Cell(value_201)
                _roots.operands[-1].append(value_202)
                def value_203(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_204 = capture0.get()
                        value_205 = _Cell(value_204)
                        value_206 = capture1.get()
                        value_207 = _Cell(value_206)
                        return value_203(value_205, value_207)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56), (state, capture0, capture1,))
                value_208 = _roots.keep(value_203(value_200, value_202))
                value_209 = _Cell(value_208)
                _roots.operands[-1].append(value_209)
                value_210 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_195, value_196, value_197, value_198, value_209)
                _roots.operands[-1].append(value_210)
            with _roots.heap.statement_context:
                value_211 = local_t2p_l5904_089dcb574a_0.get()
                _roots.operands[-1].append(value_211)
                if value_211 is None:
                    raise PortableFault(1, None)
                value_212 = value_211.get()
                _roots.operands[-1].append(value_212)
                value_213 = (value_212._fields[1].get() if value_212._addressed & (1 << 1) else value_212._fields[1])
                _roots.operands[-1].append(value_213)
                value_214 = _Cell(value_213)
                _roots.operands[-1].append(value_214)
                value_215 = _Cell("MediaQueryListEvent")
                _roots.operands[-1].append(value_215)
                value_216 = _Cell(True)
                _roots.operands[-1].append(value_216)
                value_217 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_214, value_215, value_216)
                _roots.operands[-1].append(value_217)
                local_t2p_l5917_399470c916_217 = _roots.bind(_Cell(value_217))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5918_66da9bc703_218 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_220 = local_t2p_l5918_66da9bc703_218
                            value_221 = value_220 < 2.0
                            value_222 = value_221
                        finally:
                            _roots.heap.poll()
                        if not value_222:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_223 = local_t2p_l5918_66da9bc703_218
                                value_224 = value_223 == 0.0
                                if value_224:
                                    value_225 = "media"
                                else:
                                    value_225 = "matches"
                                local_t2p_l5919_c29014e95f_225 = value_225
                            with _roots.heap.statement_context:
                                value_227 = local_t2p_l5917_399470c916_217.get()
                                _roots.operands[-1].append(value_227)
                                value_228 = _storage._copy_37f69ecb266d05(value_227, False)
                                _roots.operands[-1].append(value_228)
                                value_229 = _Cell(value_228)
                                _roots.operands[-1].append(value_229)
                                value_230 = _Cell("MediaQueryListEvent.prototype")
                                _roots.operands[-1].append(value_230)
                                value_231 = local_t2p_l5919_c29014e95f_225
                                value_232 = _Cell(value_231)
                                _roots.operands[-1].append(value_232)
                                value_233 = _Cell("get")
                                _roots.operands[-1].append(value_233)
                                value_234 = local_t2p_l5904_089dcb574a_0.get()
                                _roots.operands[-1].append(value_234)
                                value_235 = _Cell(value_234)
                                _roots.operands[-1].append(value_235)
                                value_236 = local_t2p_l5919_c29014e95f_225
                                value_237 = _Cell(value_236)
                                _roots.operands[-1].append(value_237)
                                def value_238(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_239 = capture0.get()
                                        value_240 = _Cell(value_239)
                                        value_241 = capture1.get()
                                        value_242 = _Cell(value_241)
                                        return value_238(value_240, value_242)
                                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806), (state, capture0, capture1,))
                                value_243 = _roots.keep(value_238(value_235, value_237))
                                value_244 = _Cell(value_243)
                                _roots.operands[-1].append(value_244)
                                value_245 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_229, value_230, value_232, value_233, value_244)
                                _roots.operands[-1].append(value_245)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_246 = local_t2p_l5918_66da9bc703_218
                                value_247 = value_246 + 1.0
                                local_t2p_l5918_66da9bc703_218 = value_247
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_248 = local_t2p_l5912_944805674e_65.get()
                _roots.operands[0].append(value_248)
                return value_248
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_media_ts_jsBrowserMediaSe_f31dcc7f03(state, local_t2p_l5920_6e0e355ada_0, local_t2p_l5921_13e3f0a304_1) -> None:
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMediaSe_f31dcc7f03"
    with state._heap.frame(state, (local_t2p_l5920_6e0e355ada_0, local_t2p_l5921_13e3f0a304_1,)) as _roots:
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l5920_6e0e355ada_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l5921_13e3f0a304_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(1).value = value_8
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98 = False
def fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98(state, local_t2p_l5922_2d5997253b_0) -> None:
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98"
    global _linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98 = True
    with state._heap.frame(state, (local_t2p_l5922_2d5997253b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l5923_cbca1359a0_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l5923_cbca1359a0_2)
                    value_5 = _roots.keep(value_4)
                local_t2p_l5924_c599b6762f_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l5925_b287a1278d_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l5925_b287a1278d_7)
                    value_10 = _roots.keep(value_9)
                local_t2p_l5926_760e19495c_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5927_4c57a17ab5_11 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l5927_4c57a17ab5_11
                            value_14 = local_t2p_l5922_2d5997253b_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_13 < value_20
                            value_22 = value_21
                        finally:
                            _roots.heap.poll()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l5922_2d5997253b_0.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l5927_4c57a17ab5_11
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    local_t2p_l5928_7e6904a013_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_32 = local_t2p_l5922_2d5997253b_0.get()
                                    _roots.operands[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _roots.operands[-1].append(value_33)
                                    value_34 = local_t2p_l5928_7e6904a013_30.get()
                                    _roots.operands[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, value_33, value_37)
                                    local_t2p_l5929_46f9a87d74_38 = value_38
                                with _roots.heap.statement_context:
                                    value_40 = local_t2p_l5928_7e6904a013_30.get()
                                    _roots.operands[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _roots.operands[-1].append(value_41)
                                    value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                                    value_43 = local_t2p_l5929_46f9a87d74_38
                                    value_44 = value_42 != value_43
                                    if value_44:
                                        def value_45():
                                            nonlocal local_t2p_l5927_4c57a17ab5_11, local_t2p_l5929_46f9a87d74_38
                                            try:
                                                value_46 = None
                                                try:
                                                    value_48 = local_t2p_l5928_7e6904a013_30.get()
                                                    if value_48 is None:
                                                        raise PortableFault(1, None)
                                                    value_49 = value_48.get()
                                                    value_47 = value_49
                                                except PortableFault as value_50:
                                                    value_46 = value_50
                                                    value_47 = None
                                                value_51 = local_t2p_l5929_46f9a87d74_38
                                                if value_46 is not None:
                                                    raise value_46
                                                value_47._cell(3).value = value_51
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                value_52 = local_t2p_l5924_c599b6762f_5.get()
                                                _roots.operands[-1].append(value_52)
                                                if value_52 is None:
                                                    raise PortableFault(1, None)
                                                value_53 = value_52.get()
                                                _roots.operands[-1].append(value_53)
                                                value_54 = local_t2p_l5928_7e6904a013_30.get()
                                                _roots.operands[-1].append(value_54)
                                                value_55 = _roots.keep(value_53.capacity)
                                                try:
                                                    value_53.cells.append(_Cell(value_54))
                                                    value_56 = _roots.keep(len(value_53.cells))
                                                    value_53.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                                                    if value_53.capacity != value_55:
                                                        value_53.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            with _roots.heap.statement_context:
                                                value_57 = local_t2p_l5926_760e19495c_10.get()
                                                _roots.operands[-1].append(value_57)
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_58 = value_57.get()
                                                _roots.operands[-1].append(value_58)
                                                value_59 = local_t2p_l5929_46f9a87d74_38
                                                value_60 = _roots.keep(value_58.capacity)
                                                try:
                                                    value_58.cells.append(_Cell(value_59))
                                                    value_61 = _roots.keep(len(value_58.cells))
                                                    value_58.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                                                    if value_58.capacity != value_60:
                                                        value_58.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_45()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_62 = local_t2p_l5927_4c57a17ab5_11
                                value_63 = value_62 + 1.0
                                local_t2p_l5927_4c57a17ab5_11 = value_63
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5930_7dd4ae37e9_63 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_65 = local_t2p_l5930_7dd4ae37e9_63
                            value_66 = local_t2p_l5924_c599b6762f_5.get()
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            value_68 = len(value_67.cells)
                            value_69 = int(value_68) & ((1 << 64) - 1)
                            value_70 = float(value_69)
                            value_71 = value_65 < value_70
                            value_72 = value_71
                        finally:
                            _roots.heap.poll()
                        if not value_72:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_73 = local_t2p_l5924_c599b6762f_5.get()
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    value_75 = local_t2p_l5930_7dd4ae37e9_63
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
                                    value_78 = value_74.cells[value_77].get()
                                    local_t2p_l5931_fa1145bd9d_78 = _roots.bind(_Cell(value_78))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_80 = local_t2p_l5922_2d5997253b_0.get()
                                    _roots.operands[-1].append(value_80)
                                    if value_80 is None:
                                        raise PortableFault(1, None)
                                    value_81 = value_80.get()
                                    _roots.operands[-1].append(value_81)
                                    value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = _Cell("MediaQueryListEvent")
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _Cell("change")
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _Cell(False)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(False)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _Cell(False)
                                    _roots.operands[-1].append(value_88)
                                    value_89 = _Cell(True)
                                    _roots.operands[-1].append(value_89)
                                    value_90 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_83, value_84, value_85, value_86, value_87, value_88, value_89)
                                    _roots.operands[-1].append(value_90)
                                    local_t2p_l5932_6cd92c6cc8_90 = _roots.bind(_Cell(value_90))
                                try:
                                    value_92 = None
                                    try:
                                        value_94 = local_t2p_l5932_6cd92c6cc8_90.get()
                                        if value_94 is None:
                                            raise PortableFault(1, None)
                                        value_95 = value_94.get()
                                        value_93 = value_95
                                    except PortableFault as value_96:
                                        value_92 = value_96
                                        value_93 = None
                                    if value_92 is not None:
                                        raise value_92
                                    value_93._cell(19).value = True
                                finally:
                                    _roots.heap.poll()
                                try:
                                    value_97 = None
                                    try:
                                        value_99 = local_t2p_l5932_6cd92c6cc8_90.get()
                                        if value_99 is None:
                                            raise PortableFault(1, None)
                                        value_100 = value_99.get()
                                        value_98 = value_100
                                    except PortableFault as value_101:
                                        value_97 = value_101
                                        value_98 = None
                                    value_102 = local_t2p_l5931_fa1145bd9d_78.get()
                                    if value_102 is None:
                                        raise PortableFault(1, None)
                                    value_103 = value_102.get()
                                    value_104 = (value_103._fields[2].get() if value_103._addressed & (1 << 2) else value_103._fields[2])
                                    if value_104 is None:
                                        raise PortableFault(1, None)
                                    value_105 = value_104.get()
                                    value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
                                    if value_97 is not None:
                                        raise value_97
                                    value_98._cell(17).value = value_106
                                finally:
                                    _roots.heap.poll()
                                try:
                                    value_107 = None
                                    try:
                                        value_109 = local_t2p_l5932_6cd92c6cc8_90.get()
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        value_108 = value_110
                                    except PortableFault as value_111:
                                        value_107 = value_111
                                        value_108 = None
                                    value_112 = local_t2p_l5926_760e19495c_10.get()
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    value_114 = local_t2p_l5930_7dd4ae37e9_63
                                    value_115 = value_114
                                    if math.isnan(value_115):
                                        value_115 = 0
                                    elif math.isinf(value_115):
                                        value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                    else:
                                        value_115 = int(value_115)
                                    value_116 = int(value_115) & ((1 << 64) - 1)
                                    if value_116 < 0 or value_116 >= len(value_113.cells):
                                        raise PortableFault(1, None)
                                    value_117 = value_113.cells[value_116].get()
                                    if value_107 is not None:
                                        raise value_107
                                    value_108._cell(18).value = value_117
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_118 = local_t2p_l5922_2d5997253b_0.get()
                                    _roots.operands[-1].append(value_118)
                                    if value_118 is None:
                                        raise PortableFault(1, None)
                                    value_119 = value_118.get()
                                    _roots.operands[-1].append(value_119)
                                    value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                                    _roots.operands[-1].append(value_120)
                                    if value_120 is None:
                                        raise PortableFault(1, None)
                                    value_121 = value_120.get()
                                    _roots.operands[-1].append(value_121)
                                    value_122 = (value_121._fields[6].get() if value_121._addressed & (1 << 6) else value_121._fields[6])
                                    _roots.operands[-1].append(value_122)
                                    value_123 = local_t2p_l5931_fa1145bd9d_78.get()
                                    _roots.operands[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _roots.operands[-1].append(value_124)
                                    value_125 = local_t2p_l5932_6cd92c6cc8_90.get()
                                    _roots.operands[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _roots.operands[-1].append(value_126)
                                    def value_127(capture0, capture1):
                                        def invoke():
                                            return fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16(state, capture0, capture1)
                                        def clone():
                                            value_128 = capture0.get()
                                            value_129 = _Cell(value_128)
                                            value_130 = capture1.get()
                                            value_131 = _Cell(value_130)
                                            return value_127(value_129, value_131)
                                        return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16), (state, capture0, capture1,))
                                    value_132 = _roots.keep(value_127(value_124, value_126))
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_133 = value_122.invoke(value_132)
                                    _roots.operands[-1].append(value_133)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_134 = local_t2p_l5930_7dd4ae37e9_63
                                value_135 = value_134 + 1.0
                                local_t2p_l5930_7dd4ae37e9_63 = value_135
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_media_ts_jsBrowserMediaRe_bdb79ba1fb(state, local_t2p_l5933_486bcfd2ea_0) -> None:
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMediaRe_bdb79ba1fb"
    with state._heap.frame(state, (local_t2p_l5933_486bcfd2ea_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _roots.keep(None)
                try:
                    value_4 = local_t2p_l5933_486bcfd2ea_0.get()
                    _roots.operands[-1].append(value_4)
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    _roots.operands[-1].append(value_5)
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l5934_98eae58daa_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l5934_98eae58daa_7)
                    value_10 = _roots.keep(value_9)
                if value_2 is not None:
                    raise value_2
                value_3._cell(2).value = value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d(state, local_t2p_l5935_e2e5852b2d_0, local_t2p_l5936_243fda5e1d_1, local_t2p_l5937_1c150fbd09_2, local_t2p_l5938_94d185ecb3_3, local_t2p_l5939_3f3de6106b_4, local_t2p_l5940_eb0df4abe3_5, local_t2p_l5941_928f7c9a0e_6, local_t2p_l5942_51ae26eb99_7):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d, unit_232313f05355, unit_51fda80c043a, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d4a918f8e741, unit_d79bc5f7d0bd, unit_e0e72d9f50fd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_media_query_31c6721ad2 as unit_e0e72d9f50fd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d = True
    with state._heap.frame(state, (local_t2p_l5935_e2e5852b2d_0, local_t2p_l5936_243fda5e1d_1, local_t2p_l5937_1c150fbd09_2, local_t2p_l5938_94d185ecb3_3, local_t2p_l5939_3f3de6106b_4, local_t2p_l5940_eb0df4abe3_5, local_t2p_l5941_928f7c9a0e_6, local_t2p_l5942_51ae26eb99_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l5941_928f7c9a0e_6.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l5941_928f7c9a0e_6.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                    value_15 = value_14 != 1
                    value_12 = value_15
                value_16 = value_12
                if value_12:
                    value_17 = local_t2p_l5941_928f7c9a0e_6.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _roots.operands[-1].append(value_19)
                    value_20 = local_t2p_l5937_1c150fbd09_2.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_19, value_22)
                    value_24 = _roots.keep(not (value_23))
                    value_16 = value_24
                if value_16:
                    with _roots.heap.statement_context:
                        value_25 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_25)
                        _roots.operands[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = _Cell("Window")
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("matchMedia")
                _roots.operands[-1].append(value_28)
                value_29 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_27, value_28)
                local_t2p_l5943_391e553f2c_29 = value_29
            with _roots.heap.statement_context:
                value_31 = local_t2p_l5942_51ae26eb99_7.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(1.0)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l5943_391e553f2c_29
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_32, value_33, value_35)
            with _roots.heap.statement_context:
                value_37 = local_t2p_l5942_51ae26eb99_7.get()
                _roots.operands[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _roots.operands[-1].append(value_38)
                value_39 = _roots.keep(0.0)
                if math.isnan(value_39):
                    value_39 = 0
                elif math.isinf(value_39):
                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                else:
                    value_39 = int(value_39)
                value_40 = int(value_39) & ((1 << 64) - 1)
                if value_40 < 0 or value_40 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_41 = value_38.cells[value_40].get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l5943_391e553f2c_29
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_43, value_45)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_e0e72d9f50fd.fn_t2p_rt_browser_media_query_ts_jsBrowserP_a615d0b405(state, value_47)
                _roots.operands[-1].append(value_48)
                local_t2p_l5944_61aad1f76e_48 = _roots.bind(_Cell(value_48))
            with _roots.heap.statement_context:
                value_50 = local_t2p_l5938_94d185ecb3_3.get()
                _roots.operands[-1].append(value_50)
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_52, value_54)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_56)
                _roots.operands[-1].append(value_57)
                local_t2p_l5945_e8f89df80c_57 = _roots.bind(_Cell(value_57))
            with _roots.heap.statement_context:
                value_59 = local_t2p_l5945_e8f89df80c_57.get()
                _roots.operands[-1].append(value_59)
                value_60 = _storage._read_tag_37f69ecb266d05(value_59, _roots.operands[-1])
                value_61 = value_60 == 6
                if value_61:
                    try:
                        value_62 = None
                        try:
                            value_64 = local_t2p_l5945_e8f89df80c_57.get()
                            if value_64.tag != 6:
                                raise PortableFault(1, None)
                            value_65 = value_64._read(0)
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            value_63 = value_66
                        except PortableFault as value_67:
                            value_62 = value_67
                            value_63 = None
                        if value_62 is not None:
                            raise value_62
                        value_63._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = local_t2p_l5935_e2e5852b2d_0.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l5945_e8f89df80c_57.get()
                _roots.operands[-1].append(value_70)
                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_69, value_72)
                _roots.operands[-1].append(value_73)
                local_t2p_l5946_8680263b58_73 = _roots.bind(_Cell(value_73))
            with _roots.heap.statement_context:
                value_75 = local_t2p_l5936_243fda5e1d_1.get()
                _roots.operands[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _roots.operands[-1].append(value_76)
                value_77 = (value_76._fields[2].get() if value_76._addressed & (1 << 2) else value_76._fields[2])
                _roots.operands[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _roots.operands[-1].append(value_78)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_79 = local_t2p_l5945_e8f89df80c_57.get()
                        _roots.operands[-1].append(value_79)
                        value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                        _roots.operands[-1].append(value_80)
                        value_81 = local_t2p_l5946_8680263b58_73.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = local_t2p_l5944_61aad1f76e_48.get()
                        _roots.operands[-1].append(value_82)
                        value_83 = local_t2p_l5936_243fda5e1d_1.get()
                        _roots.operands[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = local_t2p_l5944_61aad1f76e_48.get()
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _roots.operands[-1].append(value_86)
                        value_87 = fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, value_84, value_86)
                        value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_88)
                        value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_89)
                        value_90 = _roots.keep(Type_t2p_rt_browser_media_ts_QueryList_795____9a0820044e(value_80, value_81, value_82, value_87, value_88, value_89))
                        local_t2p_l5947_e9eead24cb_90 = _roots.bind(_Cell(value_90))
                    value_92 = _roots.keep(local_t2p_l5947_e9eead24cb_90)
                    value_93 = _roots.keep(value_92)
                value_94 = _roots.keep(value_78.capacity)
                try:
                    value_78.cells.append(_Cell(value_93))
                    value_95 = _roots.keep(len(value_78.cells))
                    value_78.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                    if value_78.capacity != value_94:
                        value_78.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_96 = local_t2p_l5945_e8f89df80c_57.get()
                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                _roots.operands[0].append(value_97)
                return value_97
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c(state, local_t2p_l5948_e11606c75f_0, local_t2p_l5949_8ab123a1c5_1, local_t2p_l5950_cedf4a1c17_2):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c = True
    with state._heap.frame(state, (local_t2p_l5948_e11606c75f_0, local_t2p_l5949_8ab123a1c5_1, local_t2p_l5950_cedf4a1c17_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5948_e11606c75f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l5949_8ab123a1c5_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1(state, local_t2p_l5951_32f6cdfae4_0, local_t2p_l5952_840c3d9e0c_1, local_t2p_l5953_c1b117d9aa_2):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1 = True
    with state._heap.frame(state, (local_t2p_l5951_32f6cdfae4_0, local_t2p_l5952_840c3d9e0c_1, local_t2p_l5953_c1b117d9aa_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5951_32f6cdfae4_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l5951_32f6cdfae4_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l5952_840c3d9e0c_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_7, value_10)
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, value_5, value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4(state, local_t2p_l5954_b89a7905b2_0, local_t2p_l5955_4ddfcebb91_1, local_t2p_l5956_10c42a55f1_2, local_t2p_l5957_f9877b8d1f_3, local_t2p_l5958_5271bf52e9_4):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4, unit_6ae9d39a37b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4 = True
    with state._heap.frame(state, (local_t2p_l5954_b89a7905b2_0, local_t2p_l5955_4ddfcebb91_1, local_t2p_l5956_10c42a55f1_2, local_t2p_l5957_f9877b8d1f_3, local_t2p_l5958_5271bf52e9_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l5955_4ddfcebb91_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l5957_f9877b8d1f_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_7, value_10)
                _roots.operands[-1].append(value_11)
            with _roots.heap.statement_context:
                value_12 = _Cell("MediaQueryList")
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l5956_10c42a55f1_2.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_12, value_14)
                local_t2p_l5959_1dca8df7aa_15 = value_15
            with _roots.heap.statement_context:
                value_17 = local_t2p_l5958_5271bf52e9_4.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(1.0)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l5959_1dca8df7aa_15
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_18, value_19, value_21)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l5958_5271bf52e9_4.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = _roots.keep(0.0)
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_27 = value_24.cells[value_26].get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 != 6
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l5958_5271bf52e9_4.get()
                    _roots.operands[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _roots.keep(0.0)
                    if math.isnan(value_33):
                        value_33 = 0
                    elif math.isinf(value_33):
                        value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                    else:
                        value_33 = int(value_33)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    if value_34 < 0 or value_34 >= len(value_32.cells):
                        raise PortableFault(1, None)
                    value_35 = value_32.cells[value_34].get()
                    _roots.operands[-1].append(value_35)
                    value_36 = _storage._read_tag_37f69ecb266d05(value_35, _roots.operands[-1])
                    value_37 = value_36 != 1
                    value_30 = value_37
                value_38 = value_30
                if value_30:
                    value_39 = local_t2p_l5958_5271bf52e9_4.get()
                    _roots.operands[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _roots.operands[-1].append(value_40)
                    value_41 = _roots.keep(0.0)
                    if math.isnan(value_41):
                        value_41 = 0
                    elif math.isinf(value_41):
                        value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                    else:
                        value_41 = int(value_41)
                    value_42 = int(value_41) & ((1 << 64) - 1)
                    if value_42 < 0 or value_42 >= len(value_40.cells):
                        raise PortableFault(1, None)
                    value_43 = value_40.cells[value_42].get()
                    _roots.operands[-1].append(value_43)
                    value_44 = _storage._read_tag_37f69ecb266d05(value_43, _roots.operands[-1])
                    value_45 = value_44 != 0
                    value_38 = value_45
                if value_38:
                    with _roots.heap.statement_context:
                        value_46 = local_t2p_l5959_1dca8df7aa_15
                        value_47 = value_46 + "parameter 1 is not of type 'Object'."
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_48)
                        _roots.operands[-1].append(value_49)
                        _roots.operands[0].append(value_49)
                        return value_49
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = local_t2p_l5954_b89a7905b2_0.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l5957_f9877b8d1f_3.get()
                _roots.operands[-1].append(value_52)
                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_55 = _Cell("change")
                        _roots.operands[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = local_t2p_l5958_5271bf52e9_4.get()
                        _roots.operands[-1].append(value_58)
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _roots.keep(0.0)
                        if math.isnan(value_60):
                            value_60 = 0
                        elif math.isinf(value_60):
                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                        else:
                            value_60 = int(value_60)
                        value_61 = int(value_60) & ((1 << 64) - 1)
                        if value_61 < 0 or value_61 >= len(value_59.cells):
                            raise PortableFault(1, None)
                        value_62 = value_59.cells[value_61].get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = _roots.keep(_Vector([value_57, value_64], 2))
                        local_t2p_l5960_a70fdb23dd_65 = _roots.bind(_Cell(value_65))
                    value_67 = _roots.keep(local_t2p_l5960_a70fdb23dd_65)
                    value_68 = _roots.keep(value_67)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l5956_10c42a55f1_2.get()
                value_71 = value_70 == "addListener"
                if value_71:
                    value_72 = "addEventListener"
                else:
                    value_72 = "removeEventListener"
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, value_51, value_54, value_69, value_73)
                _roots.operands[-1].append(value_74)
                _roots.operands[0].append(value_74)
                return value_74
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6(state, local_t2p_l5961_2856949c0f_0, local_t2p_l5962_3131b4056c_1, local_t2p_l5963_b327ef9474_2):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6"
    with state._heap.frame(state, (local_t2p_l5961_2856949c0f_0, local_t2p_l5962_3131b4056c_1, local_t2p_l5963_b327ef9474_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5961_2856949c0f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l5962_3131b4056c_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b(state, local_t2p_l5964_5252a72e41_0, local_t2p_l5965_b4a89edd86_1, local_t2p_l5966_7f7ca26921_2, local_t2p_l5967_25ba0be8a3_3, local_t2p_l5968_9e22c16559_4, local_t2p_l5969_4795cee7dc_5):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b = True
    with state._heap.frame(state, (local_t2p_l5964_5252a72e41_0, local_t2p_l5965_b4a89edd86_1, local_t2p_l5966_7f7ca26921_2, local_t2p_l5967_25ba0be8a3_3, local_t2p_l5968_9e22c16559_4, local_t2p_l5969_4795cee7dc_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l5965_b4a89edd86_1.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l5965_b4a89edd86_1.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l5969_4795cee7dc_5.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_11, value_16, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l5970_e544bf8cf1_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l5970_e544bf8cf1_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                value_23 = value_22 == 2
                value_24 = value_23
                if value_23:
                    value_25 = local_t2p_l5970_e544bf8cf1_19.get()
                    _roots.operands[-1].append(value_25)
                    if value_25.tag != 2:
                        raise PortableFault(1, None)
                    value_26 = value_25._read(0)
                    value_27 = _roots.keep(not (value_26))
                    value_24 = value_27
                if value_24:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l5964_5252a72e41_0.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l5969_4795cee7dc_5.get()
                        _roots.operands[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(0.0)
                        if math.isnan(value_32):
                            value_32 = 0
                        elif math.isinf(value_32):
                            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                        else:
                            value_32 = int(value_32)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        if value_33 < 0 or value_33 >= len(value_31.cells):
                            raise PortableFault(1, None)
                        value_34 = value_31.cells[value_33].get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_29, value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_38)
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56(state, local_t2p_l5971_03c2df4a55_0, local_t2p_l5972_b3138b084e_1, local_t2p_l5973_7c4a397123_2, local_t2p_l5974_967a59fc68_3):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56 = True
    with state._heap.frame(state, (local_t2p_l5971_03c2df4a55_0, local_t2p_l5972_b3138b084e_1, local_t2p_l5973_7c4a397123_2, local_t2p_l5974_967a59fc68_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l5972_b3138b084e_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5973_7c4a397123_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l5975_3865175715_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l5974_967a59fc68_3.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(0.0)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l5976_410e1721be_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l5976_410e1721be_15.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_19)
                value_21 = _roots.keep(not (value_20))
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = _roots.keep(None)
                        try:
                            value_24 = local_t2p_l5975_3865175715_10.get()
                            _roots.operands[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _roots.operands[-1].append(value_25)
                            value_23 = value_25
                        except PortableFault as value_26:
                            value_22 = value_26
                            value_23 = None
                        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_27)
                        if value_22 is not None:
                            raise value_22
                        value_23._cell(4).value = _storage._store_37f69ecb266d05(value_23._cell(4).value, value_27)
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l5975_3865175715_10.get()
                        _roots.operands[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                        value_32 = value_31 != 0
                        if value_32:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l5975_3865175715_10.get()
                                _roots.operands[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell("change")
                                _roots.operands[-1].append(value_37)
                                value_38 = local_t2p_l5975_3865175715_10.get()
                                _roots.operands[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                                _roots.operands[-1].append(value_40)
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                _roots.operands[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell(False)
                                _roots.operands[-1].append(value_43)
                                value_44 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_36, value_37, value_42, value_43)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_45 = _roots.keep(None)
                        try:
                            value_47 = local_t2p_l5975_3865175715_10.get()
                            _roots.operands[-1].append(value_47)
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            _roots.operands[-1].append(value_48)
                            value_46 = value_48
                        except PortableFault as value_49:
                            value_45 = value_49
                            value_46 = None
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_50)
                        if value_45 is not None:
                            raise value_45
                        value_46._cell(5).value = _storage._store_37f69ecb266d05(value_46._cell(5).value, value_50)
                    with _roots.heap.statement_context:
                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_51)
                        _roots.operands[0].append(value_51)
                        return value_51
                else:
                    pass
            try:
                value_52 = None
                try:
                    value_54 = local_t2p_l5975_3865175715_10.get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_53 = value_55
                except PortableFault as value_56:
                    value_52 = value_56
                    value_53 = None
                value_57 = local_t2p_l5976_410e1721be_15.get()
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                if value_52 is not None:
                    raise value_52
                value_53._cell(4).value = _storage._store_37f69ecb266d05(value_53._cell(4).value, value_58)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_59 = local_t2p_l5975_3865175715_10.get()
                _roots.operands[-1].append(value_59)
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _roots.operands[-1].append(value_60)
                value_61 = (value_60._fields[5].get() if value_60._addressed & (1 << 5) else value_60._fields[5])
                _roots.operands[-1].append(value_61)
                value_62 = _storage._read_tag_37f69ecb266d05(value_61, _roots.operands[-1])
                value_63 = value_62 == 0
                if value_63:
                    with _roots.heap.statement_context:
                        value_64 = _roots.keep(None)
                        try:
                            value_66 = local_t2p_l5975_3865175715_10.get()
                            _roots.operands[-1].append(value_66)
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            _roots.operands[-1].append(value_67)
                            value_65 = value_67
                        except PortableFault as value_68:
                            value_64 = value_68
                            value_65 = None
                        value_69 = _Cell("")
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(1.0)
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell("function () { [native code] }")
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(False)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(True)
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l5971_03c2df4a55_0.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = local_t2p_l5975_3865175715_10.get()
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _roots.operands[-1].append(value_77)
                        def value_78(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_79 = capture0.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture1.get()
                                value_82 = _Cell(value_81)
                                return value_78(value_80, value_82)
                            return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b), (state, capture0, capture1,))
                        value_83 = _roots.keep(value_78(value_75, value_77))
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_69, value_70, value_71, value_72, value_73, value_84)
                        _roots.operands[-1].append(value_85)
                        if value_64 is not None:
                            raise value_64
                        value_65._cell(5).value = _storage._store_37f69ecb266d05(value_65._cell(5).value, value_85)
                    with _roots.heap.statement_context:
                        value_86 = local_t2p_l5975_3865175715_10.get()
                        _roots.operands[-1].append(value_86)
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86.get()
                        _roots.operands[-1].append(value_87)
                        value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell("change")
                        _roots.operands[-1].append(value_90)
                        value_91 = local_t2p_l5975_3865175715_10.get()
                        _roots.operands[-1].append(value_91)
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        _roots.operands[-1].append(value_92)
                        value_93 = (value_92._fields[5].get() if value_92._addressed & (1 << 5) else value_92._fields[5])
                        _roots.operands[-1].append(value_93)
                        value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                        _roots.operands[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = _Cell(False)
                        _roots.operands[-1].append(value_96)
                        value_97 = _Cell(False)
                        _roots.operands[-1].append(value_97)
                        value_98 = _Cell(False)
                        _roots.operands[-1].append(value_98)
                        value_99 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_89, value_90, value_95, value_96, value_97, value_98)
                else:
                    pass
            with _roots.heap.statement_context:
                value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_100)
                _roots.operands[0].append(value_100)
                return value_100
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806(state, local_t2p_l5977_d3ed0bff35_0, local_t2p_l5978_56a1bc7a6a_1, local_t2p_l5979_55e36d5a83_2, local_t2p_l5980_bb1e8b1e2e_3):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806, unit_6ae9d39a37b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806 = True
    with state._heap.frame(state, (local_t2p_l5977_d3ed0bff35_0, local_t2p_l5978_56a1bc7a6a_1, local_t2p_l5979_55e36d5a83_2, local_t2p_l5980_bb1e8b1e2e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l5977_d3ed0bff35_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5979_55e36d5a83_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l5981_8efec676e1_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l5981_8efec676e1_10.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[19].get() if value_13._addressed & (1 << 19) else value_13._fields[19])
                value_15 = _roots.keep(not (value_14))
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l5978_56a1bc7a6a_1.get()
                value_19 = value_18 == "media"
                if value_19:
                    value_21 = local_t2p_l5981_8efec676e1_10.get()
                    _roots.operands[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = (value_22._fields[17].get() if value_22._addressed & (1 << 17) else value_22._fields[17])
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_24)
                    _roots.operands[-1].append(value_25)
                    value_20 = value_25
                else:
                    value_26 = local_t2p_l5981_8efec676e1_10.get()
                    _roots.operands[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = (value_27._fields[18].get() if value_27._addressed & (1 << 18) else value_27._fields[18])
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_29)
                    _roots.operands[-1].append(value_30)
                    value_20 = value_30
                _roots.operands[0].append(value_20)
                return value_20
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16(state, local_t2p_l5982_678ddbcc4e_0, local_t2p_l5983_6fbd2141ac_1):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16, unit_b33da46ed721, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16 = True
    with state._heap.frame(state, (local_t2p_l5982_678ddbcc4e_0, local_t2p_l5983_6fbd2141ac_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5982_678ddbcc4e_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5983_6fbd2141ac_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_6, value_8)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value
