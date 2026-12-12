# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_style_ts_Style_608____08e465ddcc(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566373337343739366336353566373437335f73353337343739366336353566333633303338"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_element_4459292672(self):
        return self._cell(1)

    @property
    def _slot_node_545ea53846(self):
        return self._cell(2)

class Type_t2p_rt_browser_style_ts_JsBrowserStyles__a1a0fad195(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566373337343739366336353566373437335f733461373334323732366637373733363537323533373437393663363537333566333733303332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_rows_bc51e9e65d(self):
        return self._cell(1)

    @property
    def _slot_present_4d4c7eee2e(self):
        return self._cell(2)

    @property
    def _slot_all_5ef5ef0364(self):
        return self._cell(3)

_linked_fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9 = False
def fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9(state, local_t2p_l6271_d6e4e84a2d_0, local_t2p_l6272_ce33e9f4a4_1) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9"
    global _linked_fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9, unit_73e301235121, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9 = True
    with state._heap.frame(state, (local_t2p_l6271_d6e4e84a2d_0, local_t2p_l6272_ce33e9f4a4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6271_d6e4e84a2d_0.get()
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
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l6272_ce33e9f4a4_1.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("style")
                _roots.operands[-1].append(value_13)
                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_10, value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l6273_e01824b09a_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l6273_e01824b09a_14.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 == 4
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l6273_e01824b09a_14.get()
                    _roots.operands[-1].append(value_20)
                    if value_20.tag != 4:
                        raise PortableFault(1, None)
                    value_21 = value_20._read(0)
                    value_22 = value_21 != ""
                    value_19 = value_22
                if value_19:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("t2p: nonempty inline CSS needs its declaration parser and activation owner")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_23)
                        _roots.operands[-1].append(value_24)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_state_1073____8c33c29375 = False
def fn_t2p_rt_browser_style_ts_state_1073____8c33c29375(state, local_t2p_l6274_4e3d9818c4_0, local_t2p_l6275_96457dde06_1):
    "Generated function: fn_t2p_rt_browser_style_ts_state_1073____8c33c29375"
    global _linked_fn_t2p_rt_browser_style_ts_state_1073____8c33c29375, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_style_ts_state_1073____8c33c29375:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_style_ts_state_1073____8c33c29375 = True
    with state._heap.frame(state, (local_t2p_l6274_4e3d9818c4_0, local_t2p_l6275_96457dde06_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6276_db9f6b9162_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l6276_db9f6b9162_2
                            value_5 = local_t2p_l6274_4e3d9818c4_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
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
                                value_14 = local_t2p_l6274_4e3d9818c4_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l6276_db9f6b9162_2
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
                                value_26 = local_t2p_l6275_96457dde06_1.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_25, value_28)
                                if value_29:
                                    with _roots.heap.statement_context:
                                        value_30 = local_t2p_l6274_4e3d9818c4_0.get()
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _roots.operands[-1].append(value_31)
                                        value_32 = local_t2p_l6274_4e3d9818c4_0.get()
                                        _roots.operands[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _roots.operands[-1].append(value_33)
                                        value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                                        _roots.operands[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _roots.operands[-1].append(value_35)
                                        value_36 = local_t2p_l6276_db9f6b9162_2
                                        value_37 = _roots.keep(value_36)
                                        if math.isnan(value_37):
                                            value_37 = 0
                                        elif math.isinf(value_37):
                                            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                        else:
                                            value_37 = int(value_37)
                                        value_38 = int(value_37) & ((1 << 64) - 1)
                                        if value_38 < 0 or value_38 >= len(value_35.cells):
                                            raise PortableFault(1, None)
                                        value_39 = value_35.cells[value_38].get()
                                        _roots.operands[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _roots.operands[-1].append(value_40)
                                        value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                        value_42 = _Cell(value_41)
                                        _roots.operands[-1].append(value_42)
                                        value_43 = fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9(state, value_31, value_42)
                                    try:
                                        value_44 = local_t2p_l6274_4e3d9818c4_0.get()
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_48 = local_t2p_l6276_db9f6b9162_2
                                        value_49 = value_48
                                        if math.isnan(value_49):
                                            value_49 = 0
                                        elif math.isinf(value_49):
                                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                        else:
                                            value_49 = int(value_49)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        if value_50 < 0 or value_50 >= len(value_47.cells):
                                            raise PortableFault(1, None)
                                        value_51 = value_47.cells[value_50].get()
                                        _roots.operands[0].append(value_51)
                                        return value_51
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
                                value_52 = local_t2p_l6276_db9f6b9162_2
                                value_53 = value_52 + 1.0
                                local_t2p_l6276_db9f6b9162_2 = value_53
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_54 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_54)
                value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_54)
                _roots.operands[-1].append(value_55)
            try:
                value_56 = local_t2p_l6274_4e3d9818c4_0.get()
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                value_60 = 0.0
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
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad = False
def fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad(state) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad"
    global _linked_fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: inline CSS declaration mutation needs its parser and activation owner")
                _roots.operands[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
                _roots.operands[-1].append(value_2)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__ac661508ab = False
def fn_t2p_rt_browser_style_ts_jsBrowserStyles__ac661508ab(state, local_t2p_l6277_b41d8f5eda_0):
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserStyles__ac661508ab"
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__ac661508ab, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__ac661508ab:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__ac661508ab = True
    with state._heap.frame(state, (local_t2p_l6277_b41d8f5eda_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l6277_b41d8f5eda_0.get()
                        _roots.operands[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l6278_897d098ed9_3 = _roots.bind(_Cell(value_3))
                            finally:
                                _roots.heap.poll()
                            value_5 = _roots.keep(local_t2p_l6278_897d098ed9_3)
                            value_6 = _roots.keep(value_5)
                        value_7 = _Cell(True)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domStyleK_3a4155f16f(state, value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(False)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domStyleK_3a4155f16f(state, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _roots.keep(Type_t2p_rt_browser_style_ts_JsBrowserStyles__a1a0fad195(value_2, value_6, value_8, value_10))
                        local_t2p_l6279_eeee04fa30_11 = _roots.bind(_Cell(value_11))
                    value_13 = _roots.keep(local_t2p_l6279_eeee04fa30_11)
                    value_14 = _roots.keep(value_13)
                local_t2p_l6280_e230f6eb28_14 = _roots.bind(_Cell(value_14))
            try:
                value_16 = local_t2p_l6277_b41d8f5eda_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                local_t2p_l6281_8fe8bfd3fc_18 = _roots.bind(_Cell(value_18))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_20 = local_t2p_l6281_8fe8bfd3fc_18.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("CSSStyleDeclaration")
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(True)
                _roots.operands[-1].append(value_23)
                value_24 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_21, value_22, value_23)
                _roots.operands[-1].append(value_24)
                local_t2p_l6282_ca34643374_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                value_26 = local_t2p_l6281_8fe8bfd3fc_18.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("HTMLElement")
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(True)
                _roots.operands[-1].append(value_29)
                value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_27, value_28, value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("HTMLElement.prototype")
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("style")
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("get")
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l6280_e230f6eb28_14.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l6281_8fe8bfd3fc_18.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l6282_ca34643374_24.get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                def value_42(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_17_b8282ea8af(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture1.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture2.get()
                        value_48 = _storage._copy_37f69ecb266d05(value_47, True)
                        value_49 = _Cell(value_48)
                        return value_42(value_44, value_46, value_49)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_17_b8282ea8af, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_17_b8282ea8af), (state, capture0, capture1, capture2,))
                value_50 = _roots.keep(value_42(value_36, value_38, value_41))
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_31, value_32, value_33, value_34, value_51)
                _roots.operands[-1].append(value_52)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l6281_8fe8bfd3fc_18.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell("HTMLElement")
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(True)
                _roots.operands[-1].append(value_56)
                value_57 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_54, value_55, value_56)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell("HTMLElement.prototype")
                _roots.operands[-1].append(value_59)
                value_60 = _Cell("style")
                _roots.operands[-1].append(value_60)
                value_61 = _Cell("set")
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l6281_8fe8bfd3fc_18.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                def value_64(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_31_bda22b301a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_65 = capture0.get()
                        value_66 = _Cell(value_65)
                        return value_64(value_66)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_31_bda22b301a, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_31_bda22b301a), (state, capture0,))
                value_67 = _roots.keep(value_64(value_63))
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_58, value_59, value_60, value_61, value_68)
                _roots.operands[-1].append(value_69)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_70 = _Cell("cssText")
                        value_71 = _Cell("length")
                        value_72 = _Cell("parentRule")
                        value_73 = _Vector([value_70, value_71, value_72], 3)
                        local_t2p_l6283_4de626f69c_73 = _roots.bind(_Cell(value_73))
                    finally:
                        _roots.heap.poll()
                    value_75 = _roots.keep(local_t2p_l6283_4de626f69c_73)
                    value_76 = _roots.keep(value_75)
                local_t2p_l6284_854b227eef_76 = _roots.bind(_Cell(value_76))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6285_d94e8ba894_77 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_79 = local_t2p_l6285_d94e8ba894_77
                            value_80 = local_t2p_l6284_854b227eef_76.get()
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_82 = len(value_81.cells)
                            value_83 = int(value_82) & ((1 << 64) - 1)
                            value_84 = float(value_83)
                            value_85 = value_79 < value_84
                            value_86 = value_85
                        finally:
                            _roots.heap.poll()
                        if not value_86:
                            break
                        try:
                            try:
                                value_87 = local_t2p_l6284_854b227eef_76.get()
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                value_89 = local_t2p_l6285_d94e8ba894_77
                                value_90 = value_89
                                if math.isnan(value_90):
                                    value_90 = 0
                                elif math.isinf(value_90):
                                    value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                else:
                                    value_90 = int(value_90)
                                value_91 = int(value_90) & ((1 << 64) - 1)
                                if value_91 < 0 or value_91 >= len(value_88.cells):
                                    raise PortableFault(1, None)
                                value_92 = value_88.cells[value_91].get()
                                local_t2p_l6286_51ba1f6bdd_92 = value_92
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_94 = local_t2p_l6282_ca34643374_24.get()
                                _roots.operands[-1].append(value_94)
                                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                _roots.operands[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _roots.operands[-1].append(value_96)
                                value_97 = _Cell("CSSStyleDeclaration.prototype")
                                _roots.operands[-1].append(value_97)
                                value_98 = local_t2p_l6286_51ba1f6bdd_92
                                value_99 = _Cell(value_98)
                                _roots.operands[-1].append(value_99)
                                value_100 = _Cell("get")
                                _roots.operands[-1].append(value_100)
                                value_101 = local_t2p_l6280_e230f6eb28_14.get()
                                _roots.operands[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _roots.operands[-1].append(value_102)
                                value_103 = local_t2p_l6286_51ba1f6bdd_92
                                value_104 = _Cell(value_103)
                                _roots.operands[-1].append(value_104)
                                def value_105(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_34_2e0b651d8b(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_106 = capture0.get()
                                        value_107 = _Cell(value_106)
                                        value_108 = capture1.get()
                                        value_109 = _Cell(value_108)
                                        return value_105(value_107, value_109)
                                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_34_2e0b651d8b, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_34_2e0b651d8b), (state, capture0, capture1,))
                                value_110 = _roots.keep(value_105(value_102, value_104))
                                value_111 = _Cell(value_110)
                                _roots.operands[-1].append(value_111)
                                value_112 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_96, value_97, value_99, value_100, value_111)
                                _roots.operands[-1].append(value_112)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_113 = local_t2p_l6285_d94e8ba894_77
                                value_114 = value_113 + 1.0
                                local_t2p_l6285_d94e8ba894_77 = value_114
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_115 = local_t2p_l6282_ca34643374_24.get()
                _roots.operands[-1].append(value_115)
                value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = _Cell("CSSStyleDeclaration.prototype")
                _roots.operands[-1].append(value_118)
                value_119 = _Cell("cssText")
                _roots.operands[-1].append(value_119)
                value_120 = _Cell("set")
                _roots.operands[-1].append(value_120)
                value_121 = local_t2p_l6280_e230f6eb28_14.get()
                _roots.operands[-1].append(value_121)
                value_122 = _Cell(value_121)
                _roots.operands[-1].append(value_122)
                def value_123(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9c0c8a41b2(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_124 = capture0.get()
                        value_125 = _Cell(value_124)
                        return value_123(value_125)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9c0c8a41b2, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9c0c8a41b2), (state, capture0,))
                value_126 = _roots.keep(value_123(value_122))
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_117, value_118, value_119, value_120, value_127)
                _roots.operands[-1].append(value_128)
            try:
                value_129 = local_t2p_l6280_e230f6eb28_14.get()
                _roots.operands[0].append(value_129)
                return value_129
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_style_ts_jsBrowserStylesR_eff859355f(state, local_t2p_l6287_d438ed0ec5_0) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserStylesR_eff859355f"
    with state._heap.frame(state, (local_t2p_l6287_d438ed0ec5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _roots.keep(None)
                try:
                    value_4 = local_t2p_l6287_d438ed0ec5_0.get()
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
                        local_t2p_l6288_01495e9663_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l6288_01495e9663_7)
                    value_10 = _roots.keep(value_9)
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_23_498e2141c7 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_23_498e2141c7(state, local_t2p_l6289_04892ac0ba_0, local_t2p_l6290_f32b233d85_1, local_t2p_l6291_139f745d81_2):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_23_498e2141c7"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_23_498e2141c7, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_23_498e2141c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_23_498e2141c7 = True
    with state._heap.frame(state, (local_t2p_l6289_04892ac0ba_0, local_t2p_l6290_f32b233d85_1, local_t2p_l6291_139f745d81_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6289_04892ac0ba_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6290_f32b233d85_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9(state, value_5, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l6291_139f745d81_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 4
                if value_11:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l6292_6715c85d68_11 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_13 = local_t2p_l6292_6715c85d68_11
                                    value_14 = local_t2p_l6289_04892ac0ba_0.get()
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
                                    with _roots.heap.statement_context:
                                        value_23 = local_t2p_l6289_04892ac0ba_0.get()
                                        _roots.operands[-1].append(value_23)
                                        if value_23 is None:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.get()
                                        _roots.operands[-1].append(value_24)
                                        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                        _roots.operands[-1].append(value_25)
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        _roots.operands[-1].append(value_26)
                                        value_27 = local_t2p_l6292_6715c85d68_11
                                        value_28 = _roots.keep(value_27)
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
                                        value_31 = local_t2p_l6291_139f745d81_2.get()
                                        _roots.operands[-1].append(value_31)
                                        if value_31.tag != 4:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        value_33 = value_30 == value_32
                                        if value_33:
                                            def value_34():
                                                nonlocal local_t2p_l6292_6715c85d68_11
                                                with _roots.heap.statement_context:
                                                    value_35 = _Cell("")
                                                    _roots.operands[-1].append(value_35)
                                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_35)
                                                    _roots.operands[-1].append(value_36)
                                                    raise _Return(value_36)
                                            value_34()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_37 = local_t2p_l6292_6715c85d68_11
                                        value_38 = value_37 + 1.0
                                        local_t2p_l6292_6715c85d68_11 = value_38
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_25_734f069206(state, local_t2p_l6293_03afce3ee5_0, local_t2p_l6294_138ff861ce_1) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_25_734f069206"
    with state._heap.frame(state, (local_t2p_l6293_03afce3ee5_0, local_t2p_l6294_138ff861ce_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad(state)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_25_edc1eb4c90(state, local_t2p_l6295_f19bc6184d_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_25_edc1eb4c90"
    with state._heap.frame(state, (local_t2p_l6295_f19bc6184d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad(state)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_26_a4707e618f(state, local_t2p_l6296_4b21e88361_0, local_t2p_l6297_46b0f957a3_1, local_t2p_l6298_a5fed31144_2):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_26_a4707e618f"
    with state._heap.frame(state, (local_t2p_l6296_4b21e88361_0, local_t2p_l6297_46b0f957a3_1, local_t2p_l6298_a5fed31144_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6296_4b21e88361_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6297_46b0f957a3_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9(state, value_5, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l6298_a5fed31144_2.get()
                if value_9:
                    value_11 = local_t2p_l6296_4b21e88361_0.get()
                    _roots.operands[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                    _roots.operands[-1].append(value_13)
                    value_10 = value_13
                else:
                    value_14 = local_t2p_l6296_4b21e88361_0.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                    _roots.operands[-1].append(value_16)
                    value_10 = value_16
                local_t2p_l6299_5a566a98c9_16 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l6300_ddaf82ab3c_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l6300_ddaf82ab3c_18)
                    value_21 = _roots.keep(value_20)
                local_t2p_l6301_baf9c6ab79_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6302_ae1f1e7b35_22 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l6302_ae1f1e7b35_22
                            value_25 = local_t2p_l6299_5a566a98c9_16.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 < value_29
                            value_31 = value_30
                        finally:
                            _roots.heap.poll()
                        if not value_31:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l6301_baf9c6ab79_21.get()
                                _roots.operands[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = local_t2p_l6299_5a566a98c9_16.get()
                                _roots.operands[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = local_t2p_l6302_ae1f1e7b35_22
                                value_37 = _roots.keep(value_36)
                                if math.isnan(value_37):
                                    value_37 = 0
                                elif math.isinf(value_37):
                                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                else:
                                    value_37 = int(value_37)
                                value_38 = int(value_37) & ((1 << 64) - 1)
                                if value_38 < 0 or value_38 >= len(value_35.cells):
                                    raise PortableFault(1, None)
                                value_39 = value_35.cells[value_38].get()
                                value_40 = _roots.keep(value_33.capacity)
                                try:
                                    value_33.cells.append(_Cell(value_39))
                                    value_41 = _roots.keep(len(value_33.cells))
                                    value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                    if value_33.capacity != value_40:
                                        value_33.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_42 = local_t2p_l6302_ae1f1e7b35_22
                                value_43 = value_42 + 1.0
                                local_t2p_l6302_ae1f1e7b35_22 = value_43
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_44 = local_t2p_l6301_baf9c6ab79_21.get()
                _roots.operands[0].append(value_44)
                return value_44
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_28_ae08f1a5ed(state, local_t2p_l6303_b0f01247aa_0, local_t2p_l6304_bd685ecbe9_1, local_t2p_l6305_d92733d6ae_2, local_t2p_l6306_73d10854c7_3) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_28_ae08f1a5ed"
    with state._heap.frame(state, (local_t2p_l6303_b0f01247aa_0, local_t2p_l6304_bd685ecbe9_1, local_t2p_l6305_d92733d6ae_2, local_t2p_l6306_73d10854c7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad(state)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_b8282ea8af = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_17_b8282ea8af(state, local_t2p_l6307_c0bfb22280_0, local_t2p_l6308_c86a77679f_1, local_t2p_l6309_01415672e3_2, local_t2p_l6310_21487db765_3, local_t2p_l6311_ade531ba0e_4):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_17_b8282ea8af"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_b8282ea8af, unit_232313f05355, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_b8282ea8af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_b8282ea8af = True
    with state._heap.frame(state, (local_t2p_l6307_c0bfb22280_0, local_t2p_l6308_c86a77679f_1, local_t2p_l6309_01415672e3_2, local_t2p_l6310_21487db765_3, local_t2p_l6311_ade531ba0e_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l6308_c86a77679f_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l6310_21487db765_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("Element")
                _roots.operands[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_7, value_10, value_11)
                local_t2p_l6312_9ff28a79b6_12 = value_12
            with _roots.heap.statement_context:
                value_14 = local_t2p_l6308_c86a77679f_1.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l6312_9ff28a79b6_12
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_17, value_19)
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                value_23 = value_22 != "http://www.w3.org/1999/xhtml"
                if value_23:
                    with _roots.heap.statement_context:
                        value_24 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_24)
                        _roots.operands[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l6307_c0bfb22280_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l6312_9ff28a79b6_12
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = fn_t2p_rt_browser_style_ts_empty_822____68cf5d6ec9(state, value_27, value_29)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6313_9b80c275bd_30 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_32 = local_t2p_l6313_9b80c275bd_30
                            value_33 = local_t2p_l6307_c0bfb22280_0.get()
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = len(value_36.cells)
                            value_38 = int(value_37) & ((1 << 64) - 1)
                            value_39 = float(value_38)
                            value_40 = value_32 < value_39
                            value_41 = value_40
                        finally:
                            _roots.heap.poll()
                        if not value_41:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_42 = local_t2p_l6307_c0bfb22280_0.get()
                                _roots.operands[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                                _roots.operands[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = local_t2p_l6313_9b80c275bd_30
                                value_47 = _roots.keep(value_46)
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
                                _roots.operands[-1].append(value_49)
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                _roots.operands[-1].append(value_50)
                                value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                                value_52 = local_t2p_l6312_9ff28a79b6_12
                                value_53 = value_51 == value_52
                                if value_53:
                                    try:
                                        value_54 = local_t2p_l6307_c0bfb22280_0.get()
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        value_58 = local_t2p_l6313_9b80c275bd_30
                                        value_59 = value_58
                                        if math.isnan(value_59):
                                            value_59 = 0
                                        elif math.isinf(value_59):
                                            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                        else:
                                            value_59 = int(value_59)
                                        value_60 = int(value_59) & ((1 << 64) - 1)
                                        if value_60 < 0 or value_60 >= len(value_57.cells):
                                            raise PortableFault(1, None)
                                        value_61 = value_57.cells[value_60].get()
                                        if value_61 is None:
                                            raise PortableFault(1, None)
                                        value_62 = value_61.get()
                                        value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                        _roots.operands[0].append(value_64)
                                        return value_64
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
                                value_65 = local_t2p_l6313_9b80c275bd_30
                                value_66 = value_65 + 1.0
                                local_t2p_l6313_9b80c275bd_30 = value_66
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_67 = local_t2p_l6309_01415672e3_2.get()
                _roots.operands[-1].append(value_67)
                value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l6307_c0bfb22280_0.get()
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = local_t2p_l6312_9ff28a79b6_12
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                def value_74(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_23_498e2141c7(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture1.get()
                        value_78 = _Cell(value_77)
                        return value_74(value_76, value_78)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_23_498e2141c7, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_23_498e2141c7), (state, capture0, capture1,))
                value_79 = _roots.keep(value_74(value_71, value_73))
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                def value_81():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_25_734f069206(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_81()
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_25_734f069206, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_25_734f069206), (state, ))
                value_82 = _roots.keep(value_81())
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                def value_84():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_25_edc1eb4c90(state, _Cell(argument0))
                    def clone():
                        return value_84()
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_25_edc1eb4c90, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_25_edc1eb4c90), (state, ))
                value_85 = _roots.keep(value_84())
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = local_t2p_l6307_c0bfb22280_0.get()
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = local_t2p_l6312_9ff28a79b6_12
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                def value_91(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_26_a4707e618f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_92 = capture0.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture1.get()
                        value_95 = _Cell(value_94)
                        return value_91(value_93, value_95)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_26_a4707e618f, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_26_a4707e618f), (state, capture0, capture1,))
                value_96 = _roots.keep(value_91(value_88, value_90))
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                def value_98():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_28_ae08f1a5ed(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_98()
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_28_ae08f1a5ed, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_28_ae08f1a5ed), (state, ))
                value_99 = _roots.keep(value_98())
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(16, [value_80, value_83, value_86, value_97, value_100])
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                value_103 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_69, value_102)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_104)
                _roots.operands[-1].append(value_105)
                local_t2p_l6314_695528ca90_105 = _roots.bind(_Cell(value_105))
            with _roots.heap.statement_context:
                value_107 = local_t2p_l6314_695528ca90_105.get()
                _roots.operands[-1].append(value_107)
                value_108 = _storage._read_tag_37f69ecb266d05(value_107, _roots.operands[-1])
                value_109 = value_108 == 6
                if value_109:
                    try:
                        value_110 = None
                        try:
                            value_112 = local_t2p_l6314_695528ca90_105.get()
                            if value_112.tag != 6:
                                raise PortableFault(1, None)
                            value_113 = value_112._read(0)
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113.get()
                            value_111 = value_114
                        except PortableFault as value_115:
                            value_110 = value_115
                            value_111 = None
                        if value_110 is not None:
                            raise value_110
                        value_111._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_116 = local_t2p_l6307_c0bfb22280_0.get()
                _roots.operands[-1].append(value_116)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _roots.operands[-1].append(value_117)
                value_118 = (value_117._fields[1].get() if value_117._addressed & (1 << 1) else value_117._fields[1])
                _roots.operands[-1].append(value_118)
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118.get()
                _roots.operands[-1].append(value_119)
                with _roots.heap.scope_context:
                    try:
                        value_120 = local_t2p_l6314_695528ca90_105.get()
                        value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                        value_122 = local_t2p_l6310_21487db765_3.get()
                        value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                        value_124 = local_t2p_l6312_9ff28a79b6_12
                        value_125 = Type_t2p_rt_browser_style_ts_Style_608____08e465ddcc(value_121, value_123, value_124)
                        local_t2p_l6315_b21c4b366b_125 = _roots.bind(_Cell(value_125))
                    finally:
                        _roots.heap.poll()
                    value_127 = _roots.keep(local_t2p_l6315_b21c4b366b_125)
                    value_128 = _roots.keep(value_127)
                value_129 = _roots.keep(value_119.capacity)
                try:
                    value_119.cells.append(_Cell(value_128))
                    value_130 = _roots.keep(len(value_119.cells))
                    value_119.capacity = value_129 if value_130 <= value_129 else max(value_130, max(1, value_129 * 2))
                    if value_119.capacity != value_129:
                        value_119.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_131 = local_t2p_l6314_695528ca90_105.get()
                value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                _roots.operands[0].append(value_132)
                return value_132
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_31_bda22b301a = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_31_bda22b301a(state, local_t2p_l6316_5761df2bf8_0, local_t2p_l6317_02b9ea91f2_1, local_t2p_l6318_7285ab0bea_2):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_31_bda22b301a"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_31_bda22b301a, unit_557cc4ea44b0, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_31_bda22b301a:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_31_bda22b301a = True
    with state._heap.frame(state, (local_t2p_l6316_5761df2bf8_0, local_t2p_l6317_02b9ea91f2_1, local_t2p_l6318_7285ab0bea_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6316_5761df2bf8_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6317_02b9ea91f2_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("Element")
                _roots.operands[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_5, value_8, value_9)
            with _roots.heap.statement_context:
                value_11 = fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad(state)
            with _roots.heap.statement_context:
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_2e0b651d8b = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_34_2e0b651d8b(state, local_t2p_l6319_9160024483_0, local_t2p_l6320_ef0e1b5193_1, local_t2p_l6321_0a36f6874d_2, local_t2p_l6322_7d9e8fd715_3):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_34_2e0b651d8b"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_2e0b651d8b, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_2e0b651d8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_2e0b651d8b = True
    with state._heap.frame(state, (local_t2p_l6319_9160024483_0, local_t2p_l6320_ef0e1b5193_1, local_t2p_l6321_0a36f6874d_2, local_t2p_l6322_7d9e8fd715_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6319_9160024483_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6321_0a36f6874d_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_style_ts_state_1073____8c33c29375(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l6320_ef0e1b5193_1.get()
                value_12 = value_11 == "cssText"
                if value_12:
                    value_14 = _Cell("")
                    _roots.operands[-1].append(value_14)
                    value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_14)
                    _roots.operands[-1].append(value_15)
                    value_13 = value_15
                else:
                    value_16 = local_t2p_l6320_ef0e1b5193_1.get()
                    value_17 = value_16 == "length"
                    if value_17:
                        value_19 = _Cell(0.0)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_19)
                        _roots.operands[-1].append(value_20)
                        value_18 = value_20
                    else:
                        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_21)
                        value_18 = value_21
                    value_13 = value_18
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9c0c8a41b2 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9c0c8a41b2(state, local_t2p_l6323_25c0f415bd_0, local_t2p_l6324_7a713fdc86_1, local_t2p_l6325_4b63c7fc54_2):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9c0c8a41b2"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9c0c8a41b2, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9c0c8a41b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9c0c8a41b2 = True
    with state._heap.frame(state, (local_t2p_l6323_25c0f415bd_0, local_t2p_l6324_7a713fdc86_1, local_t2p_l6325_4b63c7fc54_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6323_25c0f415bd_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6324_7a713fdc86_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_style_ts_state_1073____8c33c29375(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
            with _roots.heap.statement_context:
                value_10 = fn_t2p_rt_browser_style_ts_mutation_1328____fe02b48dad(state)
            with _roots.heap.statement_context:
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
