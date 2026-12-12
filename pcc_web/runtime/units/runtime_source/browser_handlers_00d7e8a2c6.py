# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_handlers_ts_Handler_682___dec8ae0eb1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363836313665363436633635373237333566373437335f7334383631366536343663363537323566333633383332"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363836313665363436633635373237333566373437335f73346137333432373236663737373336353732343836313665363436633635373237333566333733373337"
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
def fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8(state, local_t2p_l6574_0173588f3e_0, local_t2p_l6575_02e08ad377_1) -> float:
    "Generated function: fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8"
    global _linked_fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8 = True
    with state._heap.frame(state, (local_t2p_l6574_0173588f3e_0, local_t2p_l6575_02e08ad377_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6574_0173588f3e_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l6575_02e08ad377_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("Element")
                _roots.operands[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_8, value_11, value_12)
                local_t2p_l6576_9bede07c76_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l6574_0173588f3e_0.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l6576_9bede07c76_13
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_22, value_24)
                _roots.operands[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _roots.operands[-1].append(value_26)
                value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                value_28 = value_27 != "http://www.w3.org/1999/xhtml"
                if value_28:
                    with _roots.heap.statement_context:
                        value_29 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_29)
                        _roots.operands[-1].append(value_30)
                    try:
                        value_31 = -(1.0)
                        return value_31
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_32 = local_t2p_l6576_9bede07c76_13
                return value_32
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86 = False
def fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86(state, local_t2p_l6577_fe0e790d29_0, local_t2p_l6578_64da6bcb1f_1, local_t2p_l6579_edcdf1aa47_2, local_t2p_l6580_abadde4e66_3, local_t2p_l6581_ca580b8a50_4):
    "Generated function: fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86"
    global _linked_fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_bc6bfd611a40, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86 = True
    with state._heap.frame(state, (local_t2p_l6577_fe0e790d29_0, local_t2p_l6578_64da6bcb1f_1, local_t2p_l6579_edcdf1aa47_2, local_t2p_l6580_abadde4e66_3, local_t2p_l6581_ca580b8a50_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6582_7c95d7aaa4_5 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l6582_7c95d7aaa4_5
                            value_8 = local_t2p_l6577_fe0e790d29_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_7 < value_14
                            value_16 = value_15
                        finally:
                            _roots.heap.poll()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_17 = local_t2p_l6577_fe0e790d29_0.get()
                                _roots.operands[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l6582_7c95d7aaa4_5
                                value_22 = _roots.keep(value_21)
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                value_27 = local_t2p_l6578_64da6bcb1f_1.get()
                                value_28 = value_26 == value_27
                                value_29 = value_28
                                if value_28:
                                    value_30 = local_t2p_l6577_fe0e790d29_0.get()
                                    _roots.operands[-1].append(value_30)
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _roots.operands[-1].append(value_31)
                                    value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                    _roots.operands[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _roots.operands[-1].append(value_33)
                                    value_34 = local_t2p_l6582_7c95d7aaa4_5
                                    value_35 = _roots.keep(value_34)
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
                                    _roots.operands[-1].append(value_37)
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    _roots.operands[-1].append(value_38)
                                    value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                                    value_40 = local_t2p_l6579_edcdf1aa47_2.get()
                                    value_41 = value_39 == value_40
                                    value_29 = value_41
                                if value_29:
                                    try:
                                        value_42 = local_t2p_l6577_fe0e790d29_0.get()
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        value_46 = local_t2p_l6582_7c95d7aaa4_5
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
                                        value_49 = value_45.cells[value_48].get()
                                        _roots.operands[0].append(value_49)
                                        return value_49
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
                                value_50 = local_t2p_l6582_7c95d7aaa4_5
                                value_51 = value_50 + 1.0
                                local_t2p_l6582_7c95d7aaa4_5 = value_51
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_52 = local_t2p_l6577_fe0e790d29_0.get()
                _roots.operands[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _roots.operands[-1].append(value_53)
                value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                _roots.operands[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _roots.operands[-1].append(value_55)
                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                _roots.operands[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _roots.operands[-1].append(value_57)
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l6578_64da6bcb1f_1.get()
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l6579_edcdf1aa47_2.get()
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_59, value_61, value_63)
                _roots.operands[-1].append(value_64)
                local_t2p_l6583_82491d4dbb_64 = _roots.bind(_Cell(value_64))
            with _roots.heap.statement_context:
                value_66 = local_t2p_l6583_82491d4dbb_64.get()
                _roots.operands[-1].append(value_66)
                value_67 = _storage._read_tag_37f69ecb266d05(value_66, _roots.operands[-1])
                value_68 = value_67 == 4
                value_69 = value_68
                if value_68:
                    value_70 = local_t2p_l6583_82491d4dbb_64.get()
                    _roots.operands[-1].append(value_70)
                    if value_70.tag != 4:
                        raise PortableFault(1, None)
                    value_71 = value_70._read(0)
                    value_72 = value_71 != ""
                    value_69 = value_72
                if value_69:
                    with _roots.heap.statement_context:
                        value_73 = _Cell("t2p: inline HTML event handler needs original CSP and source compilation")
                        _roots.operands[-1].append(value_73)
                        value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_73)
                        _roots.operands[-1].append(value_74)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_75 = local_t2p_l6578_64da6bcb1f_1.get()
                        value_76 = local_t2p_l6579_edcdf1aa47_2.get()
                        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_77)
                        value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_78)
                        value_79 = _roots.keep(Type_t2p_rt_browser_handlers_ts_Handler_682___dec8ae0eb1(value_75, value_76, value_77, value_78, False))
                        local_t2p_l6584_628556d803_79 = _roots.bind(_Cell(value_79))
                    value_81 = _roots.keep(local_t2p_l6584_628556d803_79)
                    value_82 = _roots.keep(value_81)
                local_t2p_l6585_293a58fd80_82 = _roots.bind(_Cell(value_82))
            with _roots.heap.statement_context:
                value_84 = _roots.keep(None)
                try:
                    value_86 = local_t2p_l6585_293a58fd80_82.get()
                    _roots.operands[-1].append(value_86)
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86.get()
                    _roots.operands[-1].append(value_87)
                    value_85 = value_87
                except PortableFault as value_88:
                    value_84 = value_88
                    value_85 = None
                value_89 = _Cell("")
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(1.0)
                _roots.operands[-1].append(value_90)
                value_91 = local_t2p_l6577_fe0e790d29_0.get()
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = local_t2p_l6580_abadde4e66_3.get()
                _roots.operands[-1].append(value_93)
                value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = local_t2p_l6585_293a58fd80_82.get()
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                def value_98(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_99 = capture0.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture1.get()
                        value_102 = _storage._copy_37f69ecb266d05(value_101, True)
                        value_103 = _Cell(value_102)
                        value_104 = capture2.get()
                        value_105 = _Cell(value_104)
                        return value_98(value_100, value_103, value_105)
                    return _Function(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe, invoke, clone, state._function_code(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe), (state, capture0, capture1, capture2,))
                value_106 = _roots.keep(value_98(value_92, value_95, value_97))
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_89, value_90, value_107)
                _roots.operands[-1].append(value_108)
                if value_84 is not None:
                    raise value_84
                value_85._cell(3).value = _storage._store_37f69ecb266d05(value_85._cell(3).value, value_108)
            with _roots.heap.statement_context:
                value_109 = local_t2p_l6577_fe0e790d29_0.get()
                _roots.operands[-1].append(value_109)
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _roots.operands[-1].append(value_110)
                value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                _roots.operands[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _roots.operands[-1].append(value_112)
                value_113 = local_t2p_l6585_293a58fd80_82.get()
                _roots.operands[-1].append(value_113)
                value_114 = _roots.keep(value_112.capacity)
                try:
                    value_112.cells.append(_Cell(value_113))
                    value_115 = _roots.keep(len(value_112.cells))
                    value_112.capacity = value_114 if value_115 <= value_114 else max(value_115, max(1, value_114 * 2))
                    if value_112.capacity != value_114:
                        value_112.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_116 = local_t2p_l6585_293a58fd80_82.get()
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c = False
def fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c(state, local_t2p_l6586_ce8f251851_0):
    "Generated function: fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c"
    global _linked_fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c = True
    with state._heap.frame(state, (local_t2p_l6586_ce8f251851_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l6586_ce8f251851_0.get()
                        _roots.operands[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l6587_075d050cd2_3 = _roots.bind(_Cell(value_3))
                            finally:
                                _roots.heap.poll()
                            value_5 = _roots.keep(local_t2p_l6587_075d050cd2_3)
                            value_6 = _roots.keep(value_5)
                        value_7 = _roots.keep(Type_t2p_rt_browser_handlers_ts_JsBrowserHand_2ba95cdb2b(value_2, value_6))
                        local_t2p_l6588_818978047c_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l6588_818978047c_7)
                    value_10 = _roots.keep(value_9)
                local_t2p_l6589_f318f09800_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6586_ce8f251851_0.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("HTMLElement")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(True)
                _roots.operands[-1].append(value_17)
                value_18 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_15, value_16, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l6590_94472228ee_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_20 = [_Cell(item) for item in ("click", "dblclick", "input", "change", "focus", "blur", "load", "error", "submit",)]
                        value_21 = _Vector(value_20, 9)
                        local_t2p_l6591_739bb4fd24_21 = _roots.bind(_Cell(value_21))
                    finally:
                        _roots.heap.poll()
                    value_23 = _roots.keep(local_t2p_l6591_739bb4fd24_21)
                    value_24 = _roots.keep(value_23)
                local_t2p_l6592_29aec3d64d_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6593_c67825b18c_25 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l6593_c67825b18c_25
                            value_28 = local_t2p_l6592_29aec3d64d_24.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 < value_32
                            value_34 = value_33
                        finally:
                            _roots.heap.poll()
                        if not value_34:
                            break
                        try:
                            try:
                                value_35 = local_t2p_l6592_29aec3d64d_24.get()
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                value_37 = local_t2p_l6593_c67825b18c_25
                                value_38 = value_37
                                if math.isnan(value_38):
                                    value_38 = 0
                                elif math.isinf(value_38):
                                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                else:
                                    value_38 = int(value_38)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                if value_39 < 0 or value_39 >= len(value_36.cells):
                                    raise PortableFault(1, None)
                                value_40 = value_36.cells[value_39].get()
                                local_t2p_l6594_027d0df1e8_40 = value_40
                            finally:
                                _roots.heap.poll()
                            try:
                                value_42 = local_t2p_l6594_027d0df1e8_40
                                value_43 = "on" + value_42
                                local_t2p_l6595_8678eb5482_43 = value_43
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_45 = local_t2p_l6590_94472228ee_18.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell("HTMLElement.prototype")
                                _roots.operands[-1].append(value_48)
                                value_49 = local_t2p_l6595_8678eb5482_43
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                value_51 = _Cell("get")
                                _roots.operands[-1].append(value_51)
                                value_52 = local_t2p_l6589_f318f09800_10.get()
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = local_t2p_l6594_027d0df1e8_40
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = local_t2p_l6595_8678eb5482_43
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                def value_58(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_59 = capture0.get()
                                        value_60 = _Cell(value_59)
                                        value_61 = capture1.get()
                                        value_62 = _Cell(value_61)
                                        value_63 = capture2.get()
                                        value_64 = _Cell(value_63)
                                        return value_58(value_60, value_62, value_64)
                                    return _Function(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3, invoke, clone, state._function_code(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3), (state, capture0, capture1, capture2,))
                                value_65 = _roots.keep(value_58(value_53, value_55, value_57))
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_47, value_48, value_50, value_51, value_66)
                                _roots.operands[-1].append(value_67)
                            with _roots.heap.statement_context:
                                value_68 = local_t2p_l6590_94472228ee_18.get()
                                _roots.operands[-1].append(value_68)
                                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _roots.operands[-1].append(value_70)
                                value_71 = _Cell("HTMLElement.prototype")
                                _roots.operands[-1].append(value_71)
                                value_72 = local_t2p_l6595_8678eb5482_43
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = _Cell("set")
                                _roots.operands[-1].append(value_74)
                                value_75 = local_t2p_l6586_ce8f251851_0.get()
                                _roots.operands[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _roots.operands[-1].append(value_76)
                                value_77 = local_t2p_l6589_f318f09800_10.get()
                                _roots.operands[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _roots.operands[-1].append(value_78)
                                value_79 = local_t2p_l6594_027d0df1e8_40
                                value_80 = _Cell(value_79)
                                _roots.operands[-1].append(value_80)
                                value_81 = local_t2p_l6595_8678eb5482_43
                                value_82 = _Cell(value_81)
                                _roots.operands[-1].append(value_82)
                                def value_83(capture0, capture1, capture2, capture3):
                                    def invoke(argument4, argument5):
                                        return fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_84 = capture0.get()
                                        value_85 = _Cell(value_84)
                                        value_86 = capture1.get()
                                        value_87 = _Cell(value_86)
                                        value_88 = capture2.get()
                                        value_89 = _Cell(value_88)
                                        value_90 = capture3.get()
                                        value_91 = _Cell(value_90)
                                        return value_83(value_85, value_87, value_89, value_91)
                                    return _Function(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc, invoke, clone, state._function_code(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc), (state, capture0, capture1, capture2, capture3,))
                                value_92 = _roots.keep(value_83(value_76, value_78, value_80, value_82))
                                value_93 = _Cell(value_92)
                                _roots.operands[-1].append(value_93)
                                value_94 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_70, value_71, value_73, value_74, value_93)
                                _roots.operands[-1].append(value_94)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_95 = local_t2p_l6593_c67825b18c_25
                                value_96 = value_95 + 1.0
                                local_t2p_l6593_c67825b18c_25 = value_96
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_97 = local_t2p_l6586_ce8f251851_0.get()
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97.get()
                value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99.get()
                value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101.get()
                value_103 = (value_102._fields[5].get() if value_102._addressed & (1 << 5) else value_102._fields[5])
                local_t2p_l6596_6e1da24ad8_103 = _roots.bind(_Cell(value_103))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_105 = _roots.keep(None)
                try:
                    value_107 = local_t2p_l6586_ce8f251851_0.get()
                    _roots.operands[-1].append(value_107)
                    if value_107 is None:
                        raise PortableFault(1, None)
                    value_108 = value_107.get()
                    _roots.operands[-1].append(value_108)
                    value_109 = (value_108._fields[1].get() if value_108._addressed & (1 << 1) else value_108._fields[1])
                    _roots.operands[-1].append(value_109)
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109.get()
                    _roots.operands[-1].append(value_110)
                    value_111 = (value_110._fields[0].get() if value_110._addressed & (1 << 0) else value_110._fields[0])
                    _roots.operands[-1].append(value_111)
                    if value_111 is None:
                        raise PortableFault(1, None)
                    value_112 = value_111.get()
                    _roots.operands[-1].append(value_112)
                    value_106 = value_112
                except PortableFault as value_113:
                    value_105 = value_113
                    value_106 = None
                value_114 = local_t2p_l6592_29aec3d64d_24.get()
                _roots.operands[-1].append(value_114)
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = local_t2p_l6596_6e1da24ad8_103.get()
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                def value_118(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_119 = capture0.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture1.get()
                        value_122 = value_121.clone() if value_121 is not None else None
                        value_123 = _Cell(value_122)
                        return value_118(value_120, value_123)
                    return _Function(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1, invoke, clone, state._function_code(fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1), (state, capture0, capture1,))
                value_124 = _roots.keep(value_118(value_115, value_117))
                if value_105 is not None:
                    raise value_105
                value_106._cell(5).value = value_124
            try:
                value_125 = local_t2p_l6589_f318f09800_10.get()
                _roots.operands[0].append(value_125)
                return value_125
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_handlers_ts_jsBrowserHand_03507f5611(state, local_t2p_l6597_bb15a0688e_0) -> None:
    "Generated function: fn_t2p_rt_browser_handlers_ts_jsBrowserHand_03507f5611"
    with state._heap.frame(state, (local_t2p_l6597_bb15a0688e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _roots.keep(None)
                try:
                    value_4 = local_t2p_l6597_bb15a0688e_0.get()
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
                        local_t2p_l6598_7f24c9b15b_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l6598_7f24c9b15b_7)
                    value_10 = _roots.keep(value_9)
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe = False
def fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe(state, local_t2p_l6599_315fffee87_0, local_t2p_l6600_c3925d6da4_1, local_t2p_l6601_11b1616e90_2, local_t2p_l6602_7d6cf6ec0c_3, local_t2p_l6603_6a3c30d62e_4):
    "Generated function: fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe"
    global _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe, unit_6ae9d39a37b1, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_dd7031eabe = True
    with state._heap.frame(state, (local_t2p_l6599_315fffee87_0, local_t2p_l6600_c3925d6da4_1, local_t2p_l6601_11b1616e90_2, local_t2p_l6602_7d6cf6ec0c_3, local_t2p_l6603_6a3c30d62e_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l6601_11b1616e90_2.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                value_12 = _roots.keep(not (value_11))
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("t2p: noncallable HTML handler object needs its native report protocol")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l6601_11b1616e90_2.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l6600_c3925d6da4_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l6603_6a3c30d62e_4.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_19, value_22, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l6604_535c4ad1ca_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l6604_535c4ad1ca_25.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 == 2
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l6604_535c4ad1ca_25.get()
                    _roots.operands[-1].append(value_31)
                    if value_31.tag != 2:
                        raise PortableFault(1, None)
                    value_32 = value_31._read(0)
                    value_33 = _roots.keep(not (value_32))
                    value_30 = value_33
                if value_30:
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l6599_315fffee87_0.get()
                        _roots.operands[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = local_t2p_l6603_6a3c30d62e_4.get()
                        _roots.operands[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _roots.keep(0.0)
                        if math.isnan(value_40):
                            value_40 = 0
                        elif math.isinf(value_40):
                            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                        else:
                            value_40 = int(value_40)
                        value_41 = int(value_40) & ((1 << 64) - 1)
                        if value_41 < 0 or value_41 >= len(value_39.cells):
                            raise PortableFault(1, None)
                        value_42 = value_39.cells[value_41].get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_37, value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_46)
                else:
                    pass
            with _roots.heap.statement_context:
                value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3(state, local_t2p_l6605_5e0f8fdbf0_0, local_t2p_l6606_aa83c08f5a_1, local_t2p_l6607_193a618702_2, local_t2p_l6608_19dc96d70e_3, local_t2p_l6609_caeaa03b76_4):
    "Generated function: fn_t2p_rt_browser_handlers_ts_t2p_static_fn_077a73aac3"
    with state._heap.frame(state, (local_t2p_l6605_5e0f8fdbf0_0, local_t2p_l6606_aa83c08f5a_1, local_t2p_l6607_193a618702_2, local_t2p_l6608_19dc96d70e_3, local_t2p_l6609_caeaa03b76_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l6605_5e0f8fdbf0_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l6605_5e0f8fdbf0_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l6608_19dc96d70e_3.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8(state, value_9, value_12)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l6607_193a618702_2.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l6608_19dc96d70e_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l6606_aa83c08f5a_1.get()
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86(state, value_7, value_14, value_16, value_19, value_21)
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc = False
def fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc(state, local_t2p_l6610_9a07cbf52f_0, local_t2p_l6611_e902162309_1, local_t2p_l6612_588c408449_2, local_t2p_l6613_2aa09bbf27_3, local_t2p_l6614_844309ae70_4, local_t2p_l6615_af58ee4183_5):
    "Generated function: fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc"
    global _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc, unit_51fda80c043a, unit_6ae9d39a37b1, unit_73e301235121, unit_8bbb157562b1, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_37966eeebc = True
    with state._heap.frame(state, (local_t2p_l6610_9a07cbf52f_0, local_t2p_l6611_e902162309_1, local_t2p_l6612_588c408449_2, local_t2p_l6613_2aa09bbf27_3, local_t2p_l6614_844309ae70_4, local_t2p_l6615_af58ee4183_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l6611_e902162309_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l6614_844309ae70_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_handlers_ts_index_845____d2fdf80dc8(state, value_8, value_11)
                local_t2p_l6616_ae02293f16_12 = value_12
            with _roots.heap.statement_context:
                value_14 = local_t2p_l6615_af58ee4183_5.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = _roots.keep(len(value_15.cells))
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_18 == 0.0
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = _Cell("t2p: direct HTML handler setter needs its original argument protocol")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                        _roots.operands[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l6611_e902162309_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l6616_ae02293f16_12
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l6613_2aa09bbf27_3.get()
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l6614_844309ae70_4.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l6612_588c408449_2.get()
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = fn_t2p_rt_browser_handlers_ts_slot_1131____aabf5a1c86(state, value_23, value_25, value_27, value_30, value_32)
                _roots.operands[-1].append(value_33)
                local_t2p_l6617_2786f620d2_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                value_35 = local_t2p_l6615_af58ee4183_5.get()
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = _roots.keep(0.0)
                if math.isnan(value_37):
                    value_37 = 0
                elif math.isinf(value_37):
                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                else:
                    value_37 = int(value_37)
                value_38 = int(value_37) & ((1 << 64) - 1)
                if value_38 < 0 or value_38 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_39 = value_36.cells[value_38].get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                value_41 = value_40 == 6
                if value_41:
                    value_43 = local_t2p_l6615_af58ee4183_5.get()
                    _roots.operands[-1].append(value_43)
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43.get()
                    _roots.operands[-1].append(value_44)
                    value_45 = _roots.keep(0.0)
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_44.cells):
                        raise PortableFault(1, None)
                    value_47 = value_44.cells[value_46].get()
                    _roots.operands[-1].append(value_47)
                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                    _roots.operands[-1].append(value_48)
                    value_42 = value_48
                else:
                    value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_49)
                    value_42 = value_49
                local_t2p_l6618_e384ac8a59_49 = _roots.bind(_Cell(value_42))
            try:
                value_51 = local_t2p_l6618_e384ac8a59_49.get()
                value_52 = _storage._read_tag_37f69ecb266d05(value_51, None)
                value_53 = value_52 == 6
                local_t2p_l6619_c62f9c7f66_53 = value_53
            finally:
                _roots.heap.poll()
            try:
                value_55 = None
                try:
                    value_57 = local_t2p_l6617_2786f620d2_33.get()
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                value_60 = local_t2p_l6618_e384ac8a59_49.get()
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                if value_55 is not None:
                    raise value_55
                value_56._cell(2).value = _storage._store_37f69ecb266d05(value_56._cell(2).value, value_61)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_62 = local_t2p_l6619_c62f9c7f66_53
                value_63 = value_62
                if value_62:
                    value_64 = local_t2p_l6617_2786f620d2_33.get()
                    _roots.operands[-1].append(value_64)
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64.get()
                    _roots.operands[-1].append(value_65)
                    value_66 = (value_65._fields[4].get() if value_65._addressed & (1 << 4) else value_65._fields[4])
                    value_67 = _roots.keep(not (value_66))
                    value_63 = value_67
                if value_63:
                    with _roots.heap.statement_context:
                        value_68 = local_t2p_l6610_9a07cbf52f_0.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = local_t2p_l6614_844309ae70_4.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_69, value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = local_t2p_l6612_588c408449_2.get()
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = local_t2p_l6617_2786f620d2_33.get()
                        _roots.operands[-1].append(value_77)
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = (value_78._fields[3].get() if value_78._addressed & (1 << 3) else value_78._fields[3])
                        _roots.operands[-1].append(value_79)
                        value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell(False)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(False)
                        _roots.operands[-1].append(value_83)
                        value_84 = _Cell(False)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_74, value_76, value_81, value_82, value_83, value_84)
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l6619_c62f9c7f66_53
                value_87 = _roots.keep(not (value_86))
                value_88 = value_87
                if value_87:
                    value_89 = local_t2p_l6617_2786f620d2_33.get()
                    _roots.operands[-1].append(value_89)
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    _roots.operands[-1].append(value_90)
                    value_91 = (value_90._fields[4].get() if value_90._addressed & (1 << 4) else value_90._fields[4])
                    value_88 = value_91
                if value_88:
                    with _roots.heap.statement_context:
                        value_92 = local_t2p_l6610_9a07cbf52f_0.get()
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = local_t2p_l6614_844309ae70_4.get()
                        _roots.operands[-1].append(value_94)
                        value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                        _roots.operands[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _roots.operands[-1].append(value_96)
                        value_97 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_93, value_96)
                        _roots.operands[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _roots.operands[-1].append(value_98)
                        value_99 = local_t2p_l6612_588c408449_2.get()
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        value_101 = local_t2p_l6617_2786f620d2_33.get()
                        _roots.operands[-1].append(value_101)
                        if value_101 is None:
                            raise PortableFault(1, None)
                        value_102 = value_101.get()
                        _roots.operands[-1].append(value_102)
                        value_103 = (value_102._fields[3].get() if value_102._addressed & (1 << 3) else value_102._fields[3])
                        _roots.operands[-1].append(value_103)
                        value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        value_106 = _Cell(False)
                        _roots.operands[-1].append(value_106)
                        value_107 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_98, value_100, value_105, value_106)
                else:
                    pass
            try:
                value_108 = None
                try:
                    value_110 = local_t2p_l6617_2786f620d2_33.get()
                    if value_110 is None:
                        raise PortableFault(1, None)
                    value_111 = value_110.get()
                    value_109 = value_111
                except PortableFault as value_112:
                    value_108 = value_112
                    value_109 = None
                value_113 = local_t2p_l6619_c62f9c7f66_53
                if value_108 is not None:
                    raise value_108
                value_109._cell(4).value = value_113
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_114)
                _roots.operands[0].append(value_114)
                return value_114
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1 = False
def fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1(state, local_t2p_l6620_736cabd12a_0, local_t2p_l6621_713a6533ee_1, local_t2p_l6622_809d7bba7e_2, local_t2p_l6623_e317ad53d2_3) -> None:
    "Generated function: fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1"
    global _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_handlers_ts_t2p_static_fn_a44ea83ee1 = True
    with state._heap.frame(state, (local_t2p_l6620_736cabd12a_0, local_t2p_l6621_713a6533ee_1, local_t2p_l6622_809d7bba7e_2, local_t2p_l6623_e317ad53d2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6621_713a6533ee_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6622_809d7bba7e_2.get()
                value_7 = local_t2p_l6623_e317ad53d2_3.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_6, value_7)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6624_2bba745a48_8 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l6624_2bba745a48_8
                            value_11 = local_t2p_l6620_736cabd12a_0.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                        finally:
                            _roots.heap.poll()
                        if not value_17:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_18 = local_t2p_l6623_e317ad53d2_3.get()
                                value_19 = local_t2p_l6620_736cabd12a_0.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l6624_2bba745a48_8
                                value_22 = _roots.keep(value_21)
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                value_25 = "on" + value_24
                                value_26 = value_18 == value_25
                                if value_26:
                                    with _roots.heap.statement_context:
                                        value_27 = _Cell("t2p: HTML handler attributes need original CSP and source compilation")
                                        _roots.operands[-1].append(value_27)
                                        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_27)
                                        _roots.operands[-1].append(value_28)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_29 = local_t2p_l6624_2bba745a48_8
                                value_30 = value_29 + 1.0
                                local_t2p_l6624_2bba745a48_8 = value_30
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value
