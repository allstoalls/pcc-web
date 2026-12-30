# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef = False
def fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef(state, local_t2p_l7629_92b21bee1b_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef, unit_1b146fe98089, unit_557cc4ea44b0, unit_7dbcdaa0f0fa, unit_b4af222421c8, unit_c4871a41a0ae
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        _linked_fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef = True
    with state._heap.frame(state, (local_t2p_l7629_92b21bee1b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7629_92b21bee1b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("HTMLMetaElement")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_3, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l7630_83c2f5d35a_6 = value_6
                _roots.scopes[-1].append(local_t2p_l7630_83c2f5d35a_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7629_92b21bee1b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0):
                    def invoke(argument1):
                        return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951(state, capture0, _Cell(argument1))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        return value_10(value_12)
                    return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951), (state, capture0,))
                value_13 = _roots.keep(value_10(value_9))
                local_t2p_l7631_db6b142b6e_13 = value_13
                _roots.scopes[-1].append(local_t2p_l7631_db6b142b6e_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_15 = [_Cell(item) for item in ("name", "content", "httpEquiv", "media", "scheme",)]
                        value_16 = _Vector(value_15, 5)
                        local_t2p_l7632_4e62133237_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l7632_4e62133237_16)
                    value_19 = value_18
                local_t2p_l7633_4913572f6f_19 = value_19
                _roots.scopes[-1].append(local_t2p_l7633_4913572f6f_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7634_49af10e8e6_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l7634_49af10e8e6_20
                            value_23 = local_t2p_l7633_4913572f6f_19
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 < value_27
                            value_29 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            try:
                                value_30 = local_t2p_l7633_4913572f6f_19
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                value_32 = local_t2p_l7634_49af10e8e6_20
                                value_33 = value_32
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                if value_34 < 0 or value_34 >= len(value_31.cells):
                                    raise PortableFault(1, None)
                                value_35 = value_31.cells[value_34].get()
                                local_t2p_l7635_71f616bdaa_35 = value_35
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l7635_71f616bdaa_35
                                value_38 = value_37 == "httpEquiv"
                                if value_38:
                                    value_39 = "http-equiv"
                                else:
                                    value_40 = local_t2p_l7635_71f616bdaa_35
                                    value_39 = value_40
                                local_t2p_l7636_28338a1012_40 = value_39
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l7630_83c2f5d35a_6
                                value_43 = _storage._copy_722c8d56560652(value_42, False)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("HTMLMetaElement.prototype")
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l7635_71f616bdaa_35
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell("get")
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l7629_92b21bee1b_0.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l7631_db6b142b6e_13
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l7636_28338a1012_40
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                def value_55(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_56 = capture0.get()
                                        value_57 = _Cell(value_56)
                                        value_58 = capture1.get()
                                        value_59 = value_58.clone() if value_58 is not None else None
                                        value_60 = _Cell(value_59)
                                        value_61 = capture2.get()
                                        value_62 = _Cell(value_61)
                                        return value_55(value_57, value_60, value_62)
                                    return _Function(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded, invoke, clone, state._function_code(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded), (state, capture0, capture1, capture2,))
                                value_63 = _roots.keep(value_55(value_50, value_52, value_54))
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_44, value_45, value_47, value_48, value_64)
                                _stmt_stack[-1].append(value_65)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_66 = local_t2p_l7630_83c2f5d35a_6
                                value_67 = _storage._copy_722c8d56560652(value_66, False)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell("HTMLMetaElement.prototype")
                                _stmt_stack[-1].append(value_69)
                                value_70 = local_t2p_l7635_71f616bdaa_35
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell("set")
                                _stmt_stack[-1].append(value_72)
                                value_73 = local_t2p_l7629_92b21bee1b_0.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l7631_db6b142b6e_13
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l7635_71f616bdaa_35
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l7636_28338a1012_40
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                def value_81(capture0, capture1, capture2, capture3):
                                    def invoke(argument4, argument5):
                                        return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_82 = capture0.get()
                                        value_83 = _Cell(value_82)
                                        value_84 = capture1.get()
                                        value_85 = value_84.clone() if value_84 is not None else None
                                        value_86 = _Cell(value_85)
                                        value_87 = capture2.get()
                                        value_88 = _Cell(value_87)
                                        value_89 = capture3.get()
                                        value_90 = _Cell(value_89)
                                        return value_81(value_83, value_86, value_88, value_90)
                                    return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af), (state, capture0, capture1, capture2, capture3,))
                                value_91 = _roots.keep(value_81(value_74, value_76, value_78, value_80))
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_68, value_69, value_71, value_72, value_92)
                                _stmt_stack[-1].append(value_93)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_94 = local_t2p_l7634_49af10e8e6_20
                                value_95 = value_94 + 1.0
                                local_t2p_l7634_49af10e8e6_20 = value_95
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8(state, local_t2p_l7800_e2b5f36bfb_0, local_t2p_l7801_993a2b18a1_1, local_t2p_l7802_a4b7ffe4bb_2, local_t2p_l7803_a2a97b6307_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8, unit_557cc4ea44b0, unit_ac73ed8aef22, unit_bc6bfd611a40, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8 = True
    with state._heap.frame(state, (local_t2p_l7800_e2b5f36bfb_0, local_t2p_l7801_993a2b18a1_1, local_t2p_l7802_a4b7ffe4bb_2, local_t2p_l7803_a2a97b6307_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7803_a2a97b6307_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 == 4
                if value_7:
                    value_9 = local_t2p_l7803_a2a97b6307_3.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9.tag != 4:
                        raise PortableFault(1, None)
                    value_10 = value_9._read(0)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_11)
                    value_8 = value_12
                else:
                    value_13 = -(1.0)
                    value_8 = value_13
                local_t2p_l7804_15149e1fa1_13 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7801_993a2b18a1_1.get()
                value_16 = value_15 < 0.0
                if value_16:
                    value_18 = local_t2p_l7802_a4b7ffe4bb_2.get()
                    _stmt_stack[-1].append(value_18)
                    value_17 = value_18
                else:
                    value_19 = local_t2p_l7800_e2b5f36bfb_0.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l7801_993a2b18a1_1.get()
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_22, value_24)
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[6].get() if value_26._addressed & (1 << 6) else value_26._fields[6])
                    _stmt_stack[-1].append(value_27)
                    value_17 = value_27
                local_t2p_l7805_1fc4f28141_27 = value_17
                _roots.scopes[-1].append(local_t2p_l7805_1fc4f28141_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l7804_15149e1fa1_13
                value_30 = value_29 >= 0.0
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l7804_15149e1fa1_13
                    value_33 = local_t2p_l7805_1fc4f28141_27
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = len(value_34.cells)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    value_37 = float(value_36)
                    value_38 = value_32 < value_37
                    value_31 = value_38
                if value_31:
                    value_40 = local_t2p_l7800_e2b5f36bfb_0.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l7805_1fc4f28141_27
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l7804_15149e1fa1_13
                    value_45 = value_44
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_43.cells):
                        raise PortableFault(1, None)
                    value_47 = value_43.cells[value_46].get()
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_41, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_39 = value_49
                else:
                    value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_50)
                    value_39 = value_50
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d(state, local_t2p_l7976_d28c435a6c_0, local_t2p_l7977_5e2c080c85_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d = True
    with state._heap.frame(state, (local_t2p_l7976_d28c435a6c_0, local_t2p_l7977_5e2c080c85_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7978_e54892b66d_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l7978_e54892b66d_2
                            value_5 = local_t2p_l7976_d28c435a6c_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l7976_d28c435a6c_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l7978_e54892b66d_2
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
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                _stmt_stack[-1].append(value_19)
                                value_20 = _storage._copy_722c8d56560652(value_19, False)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l7977_5e2c080c85_1.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_21, value_24)
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l7976_d28c435a6c_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = local_t2p_l7978_e54892b66d_2
                                        value_29 = value_28
                                        if math.isnan(value_29):
                                            value_29 = 0
                                        elif math.isinf(value_29):
                                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                        else:
                                            value_29 = int(value_29)
                                        value_30 = int(value_29) & ((1 << 64) - 1)
                                        if value_30 < 0 or value_30 >= len(value_27.cells):
                                            raise PortableFault(1, None)
                                        value_31 = value_27.cells[value_30].get()
                                        _roots.operands[0].append(value_31)
                                        return value_31
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_32 = local_t2p_l7978_e54892b66d_2
                                value_33 = value_32 + 1.0
                                local_t2p_l7978_e54892b66d_2 = value_33
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_34)
                _stmt_stack[-1].append(value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_36 = local_t2p_l7976_d28c435a6c_0.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                value_38 = 0.0
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                if value_39 < 0 or value_39 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_40 = value_37.cells[value_39].get()
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817(state, local_t2p_l8012_4933b48cf3_0, local_t2p_l8013_9faf789b04_1, local_t2p_l8014_2856fb982c_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817, unit_7dbcdaa0f0fa, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817 = True
    with state._heap.frame(state, (local_t2p_l8012_4933b48cf3_0, local_t2p_l8013_9faf789b04_1, local_t2p_l8014_2856fb982c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l8015_1e783661df_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l8015_1e783661df_4)
                    value_7 = value_6
                local_t2p_l8016_b14c542232_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8013_9faf789b04_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l8017_9a5c702c09_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l8018_cf4d45ceba_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_14 = local_t2p_l8018_cf4d45ceba_12
                            value_15 = local_t2p_l8017_9a5c702c09_11.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_14 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l8016_b14c542232_7.get()
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                with _roots.heap.scope_context:
                                    try:
                                        value_24 = local_t2p_l8018_cf4d45ceba_12
                                        local_t2p_l8019_f25b60c865_24 = value_24
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_26 = local_t2p_l8019_f25b60c865_24
                                    value_27 = value_26 == 0.0
                                    if value_27:
                                        value_28 = "0"
                                    else:
                                        value_29 = local_t2p_l8019_f25b60c865_24
                                        value_30 = _roots.keep(_t2p_float_text(value_29, 64, "Decimal"))
                                        value_28 = value_30
                                    value_31 = _roots.keep(value_28)
                                value_32 = "" + value_31
                                value_33 = value_23.capacity
                                try:
                                    value_23.cells.append(_Cell(value_32))
                                    value_34 = len(value_23.cells)
                                    value_23.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                                    if value_23.capacity != value_33:
                                        value_23.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_35 = local_t2p_l8018_cf4d45ceba_12
                                value_36 = value_35 + 1.0
                                local_t2p_l8018_cf4d45ceba_12 = value_36
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_37 = local_t2p_l8014_2856fb982c_2.get()
                value_38 = not (value_37)
                if value_38:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l8020_f537b73b8c_38 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_40 = local_t2p_l8020_f537b73b8c_38
                                    value_41 = local_t2p_l8017_9a5c702c09_11.get()
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_43 = len(value_42.cells)
                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                    value_45 = float(value_44)
                                    value_46 = value_40 < value_45
                                    value_47 = value_46
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_47:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_48 = local_t2p_l8012_4933b48cf3_0.get()
                                            _stmt_stack[-1].append(value_48)
                                            if value_48 is None:
                                                raise PortableFault(1, None)
                                            value_49 = value_48.get()
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = local_t2p_l8017_9a5c702c09_11.get()
                                            _stmt_stack[-1].append(value_52)
                                            if value_52 is None:
                                                raise PortableFault(1, None)
                                            value_53 = value_52.get()
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = local_t2p_l8020_f537b73b8c_38
                                            value_55 = value_54
                                            if math.isnan(value_55):
                                                value_55 = 0
                                            elif math.isinf(value_55):
                                                value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                                            else:
                                                value_55 = int(value_55)
                                            value_56 = int(value_55) & ((1 << 64) - 1)
                                            if value_56 < 0 or value_56 >= len(value_53.cells):
                                                raise PortableFault(1, None)
                                            value_57 = value_53.cells[value_56].get()
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_51, value_58)
                                            _stmt_stack[-1].append(value_59)
                                            local_t2p_l8021_190f22b7ec_59 = _roots.bind(_Cell(value_59))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_61():
                                                nonlocal local_t2p_l8020_f537b73b8c_38
                                                try:
                                                    local_t2p_l8022_b361a5dfb3_61 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_63 = local_t2p_l8022_b361a5dfb3_61
                                                            value_64 = value_63 < 2.0
                                                            value_65 = value_64
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_65:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_66 = local_t2p_l8022_b361a5dfb3_61
                                                                    value_67 = value_66 == 1.0
                                                                    value_68 = value_67
                                                                    if value_67:
                                                                        value_69 = local_t2p_l8021_190f22b7ec_59.get()
                                                                        _stmt_stack[-1].append(value_69)
                                                                        if value_69 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_70 = value_69.get()
                                                                        _stmt_stack[-1].append(value_70)
                                                                        value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                                                                        value_72 = value_71 != "http://www.w3.org/1999/xhtml"
                                                                        value_68 = value_72
                                                                    if value_68:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_73 = local_t2p_l8012_4933b48cf3_0.get()
                                                                    _stmt_stack[-1].append(value_73)
                                                                    if value_73 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_74 = value_73.get()
                                                                    _stmt_stack[-1].append(value_74)
                                                                    value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                                                                    _stmt_stack[-1].append(value_75)
                                                                    value_76 = _Cell(value_75)
                                                                    _stmt_stack[-1].append(value_76)
                                                                    value_77 = local_t2p_l8017_9a5c702c09_11.get()
                                                                    _stmt_stack[-1].append(value_77)
                                                                    if value_77 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_78 = value_77.get()
                                                                    _stmt_stack[-1].append(value_78)
                                                                    value_79 = local_t2p_l8020_f537b73b8c_38
                                                                    value_80 = value_79
                                                                    if math.isnan(value_80):
                                                                        value_80 = 0
                                                                    elif math.isinf(value_80):
                                                                        value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                                                    else:
                                                                        value_80 = int(value_80)
                                                                    value_81 = int(value_80) & ((1 << 64) - 1)
                                                                    if value_81 < 0 or value_81 >= len(value_78.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_82 = value_78.cells[value_81].get()
                                                                    value_83 = _Cell(value_82)
                                                                    _stmt_stack[-1].append(value_83)
                                                                    value_84 = local_t2p_l8022_b361a5dfb3_61
                                                                    value_85 = value_84 == 0.0
                                                                    if value_85:
                                                                        value_86 = "id"
                                                                    else:
                                                                        value_86 = "name"
                                                                    value_87 = _Cell(value_86)
                                                                    _stmt_stack[-1].append(value_87)
                                                                    value_88 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_76, value_83, value_87)
                                                                    _stmt_stack[-1].append(value_88)
                                                                    local_t2p_l8023_7a5a665339_88 = value_88
                                                                    _roots.scopes[-1].append(local_t2p_l8023_7a5a665339_88)
                                                                with _roots.heap.statement_context:
                                                                    value_90 = local_t2p_l8023_7a5a665339_88
                                                                    value_91 = _storage._read_tag_722c8d56560652(value_90, _roots.operands[-1])
                                                                    value_92 = value_91 != 4
                                                                    value_93 = value_92
                                                                    if not value_92:
                                                                        value_94 = local_t2p_l8023_7a5a665339_88
                                                                        if value_94.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_95 = value_94._read(0)
                                                                        value_96 = value_95 == ""
                                                                        value_93 = value_96
                                                                    value_97 = value_93
                                                                    if not value_93:
                                                                        value_98 = local_t2p_l8023_7a5a665339_88
                                                                        if value_98.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_99 = value_98._read(0)
                                                                        value_100 = value_99 == "length"
                                                                        value_97 = value_100
                                                                    value_101 = value_97
                                                                    if not value_97:
                                                                        value_102 = local_t2p_l8023_7a5a665339_88
                                                                        if value_102.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_103 = value_102._read(0)
                                                                        value_104 = value_103 == "item"
                                                                        value_101 = value_104
                                                                    value_105 = value_101
                                                                    if not value_101:
                                                                        value_106 = local_t2p_l8023_7a5a665339_88
                                                                        if value_106.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_107 = value_106._read(0)
                                                                        value_108 = value_107 == "namedItem"
                                                                        value_105 = value_108
                                                                    value_109 = value_105
                                                                    if not value_105:
                                                                        value_110 = local_t2p_l8023_7a5a665339_88
                                                                        if value_110.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_111 = value_110._read(0)
                                                                        value_112 = value_111 == "constructor"
                                                                        value_109 = value_112
                                                                    if value_109:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                try:
                                                                    local_t2p_l8024_85b9e5c6cf_112 = False
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        local_t2p_l8025_d5185f4699_113 = 0.0
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_115 = local_t2p_l8025_d5185f4699_113
                                                                                value_116 = local_t2p_l8016_b14c542232_7.get()
                                                                                if value_116 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_117 = value_116.get()
                                                                                value_118 = len(value_117.cells)
                                                                                value_119 = int(value_118) & ((1 << 64) - 1)
                                                                                value_120 = float(value_119)
                                                                                value_121 = value_115 < value_120
                                                                                value_122 = value_121
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_122:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_123 = local_t2p_l8016_b14c542232_7.get()
                                                                                    _stmt_stack[-1].append(value_123)
                                                                                    if value_123 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_124 = value_123.get()
                                                                                    _stmt_stack[-1].append(value_124)
                                                                                    value_125 = local_t2p_l8025_d5185f4699_113
                                                                                    value_126 = value_125
                                                                                    if math.isnan(value_126):
                                                                                        value_126 = 0
                                                                                    elif math.isinf(value_126):
                                                                                        value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                                                                    else:
                                                                                        value_126 = int(value_126)
                                                                                    value_127 = int(value_126) & ((1 << 64) - 1)
                                                                                    if value_127 < 0 or value_127 >= len(value_124.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_128 = value_124.cells[value_127].get()
                                                                                    value_129 = local_t2p_l8023_7a5a665339_88
                                                                                    if value_129.tag != 4:
                                                                                        raise PortableFault(1, None)
                                                                                    value_130 = value_129._read(0)
                                                                                    value_131 = value_128 == value_130
                                                                                    if value_131:
                                                                                        def value_132():
                                                                                            nonlocal local_t2p_l8020_f537b73b8c_38, local_t2p_l8022_b361a5dfb3_61, local_t2p_l8024_85b9e5c6cf_112, local_t2p_l8025_d5185f4699_113
                                                                                            try:
                                                                                                local_t2p_l8024_85b9e5c6cf_112 = True
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_132()
                                                                                    else:
                                                                                        pass
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_133 = local_t2p_l8025_d5185f4699_113
                                                                                    value_134 = value_133 + 1.0
                                                                                    local_t2p_l8025_d5185f4699_113 = value_134
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                                with _roots.heap.statement_context:
                                                                    value_135 = local_t2p_l8024_85b9e5c6cf_112
                                                                    value_136 = not (value_135)
                                                                    if value_136:
                                                                        with _roots.heap.statement_context:
                                                                            value_137 = local_t2p_l8016_b14c542232_7.get()
                                                                            _stmt_stack[-1].append(value_137)
                                                                            if value_137 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_138 = value_137.get()
                                                                            _stmt_stack[-1].append(value_138)
                                                                            value_139 = local_t2p_l8023_7a5a665339_88
                                                                            if value_139.tag != 4:
                                                                                raise PortableFault(1, None)
                                                                            value_140 = value_139._read(0)
                                                                            value_141 = value_138.capacity
                                                                            try:
                                                                                value_138.cells.append(_Cell(value_140))
                                                                                value_142 = len(value_138.cells)
                                                                                value_138.capacity = value_141 if value_142 <= value_141 else max(value_142, max(1, value_141 * 2))
                                                                                if value_138.capacity != value_141:
                                                                                    value_138.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    else:
                                                                        pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_143 = local_t2p_l8022_b361a5dfb3_61
                                                                value_144 = value_143 + 1.0
                                                                local_t2p_l8022_b361a5dfb3_61 = value_144
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_61()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_145 = local_t2p_l8020_f537b73b8c_38
                                        value_146 = value_145 + 1.0
                                        local_t2p_l8020_f537b73b8c_38 = value_146
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_147 = local_t2p_l8016_b14c542232_7.get()
                _roots.operands[0].append(value_147)
                return value_147
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_html_attributes_ts_sequen_d74120aeb9(state):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_sequen_d74120aeb9"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
