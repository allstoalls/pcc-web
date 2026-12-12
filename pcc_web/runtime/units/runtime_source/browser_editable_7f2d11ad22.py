# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_editable_ts_index_615____5c150d63f1 = False
def fn_t2p_rt_browser_editable_ts_index_615____5c150d63f1(state, local_t2p_l6706_dc4cecd325_0, local_t2p_l6707_4efd147c80_1) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_index_615____5c150d63f1"
    global _linked_fn_t2p_rt_browser_editable_ts_index_615____5c150d63f1, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_index_615____5c150d63f1:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_index_615____5c150d63f1 = True
    with state._heap.frame(state, (local_t2p_l6706_dc4cecd325_0, local_t2p_l6707_4efd147c80_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6706_dc4cecd325_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l6707_4efd147c80_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("Element")
                _roots.operands[-1].append(value_8)
                value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_4, value_7, value_8)
                local_t2p_l6708_e4c04f3b7d_9 = value_9
            with _roots.heap.statement_context:
                value_11 = local_t2p_l6706_dc4cecd325_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l6708_e4c04f3b7d_9
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_14, value_16)
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                value_20 = value_19 != "http://www.w3.org/1999/xhtml"
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_21)
                        _roots.operands[-1].append(value_22)
                    try:
                        value_23 = -(1.0)
                        return value_23
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_24 = local_t2p_l6708_e4c04f3b7d_9
                return value_24
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_value_859____2ae07cd6b5 = False
def fn_t2p_rt_browser_editable_ts_value_859____2ae07cd6b5(state, local_t2p_l6709_58f17d9fb6_0, local_t2p_l6710_885dd1f18e_1) -> str:
    "Generated function: fn_t2p_rt_browser_editable_ts_value_859____2ae07cd6b5"
    global _linked_fn_t2p_rt_browser_editable_ts_value_859____2ae07cd6b5, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_editable_ts_value_859____2ae07cd6b5:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_editable_ts_value_859____2ae07cd6b5 = True
    with state._heap.frame(state, (local_t2p_l6709_58f17d9fb6_0, local_t2p_l6710_885dd1f18e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6709_58f17d9fb6_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6710_885dd1f18e_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("contenteditable")
                _roots.operands[-1].append(value_9)
                value_10 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_6, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l6711_329027dbb9_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6711_329027dbb9_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 != 4
                if value_14:
                    try:
                        return "inherit"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l6711_329027dbb9_10.get()
                _roots.operands[-1].append(value_15)
                if value_15.tag != 4:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_17)
                local_t2p_l6712_9537559940_18 = value_18
            with _roots.heap.statement_context:
                value_20 = local_t2p_l6712_9537559940_18
                value_21 = value_20 == ""
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l6712_9537559940_18
                    value_24 = value_23 == "true"
                    value_22 = value_24
                if value_22:
                    value_25 = "true"
                else:
                    value_26 = local_t2p_l6712_9537559940_18
                    value_27 = value_26 == "false"
                    if value_27:
                        value_28 = "false"
                    else:
                        value_29 = local_t2p_l6712_9537559940_18
                        value_30 = value_29 == "plaintext-only"
                        if value_30:
                            value_32 = local_t2p_l6712_9537559940_18
                            value_31 = value_32
                        else:
                            value_31 = "inherit"
                        value_28 = value_31
                    value_25 = value_28
                return value_25
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_6f0c7af988 = False
def fn_t2p_rt_browser_editable_ts_jsBrowserEdit_6f0c7af988(state, local_t2p_l6713_a973fb581c_0) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEdit_6f0c7af988"
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_6f0c7af988, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_6f0c7af988:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_6f0c7af988 = True
    with state._heap.frame(state, (local_t2p_l6713_a973fb581c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6713_a973fb581c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("HTMLElement")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_3, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l6714_a40bc0c374_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l6714_a40bc0c374_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("HTMLElement.prototype")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("contentEditable")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("get")
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l6713_a973fb581c_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                def value_16(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_e26b3ab593(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        return value_16(value_18)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_e26b3ab593, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_e26b3ab593), (state, capture0,))
                value_19 = _roots.keep(value_16(value_15))
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_10, value_11, value_12, value_13, value_20)
                _roots.operands[-1].append(value_21)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l6714_a40bc0c374_6.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("HTMLElement.prototype")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("contentEditable")
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("set")
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l6713_a973fb581c_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_330b395bb8(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        return value_30(value_32)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_330b395bb8, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_330b395bb8), (state, capture0,))
                value_33 = _roots.keep(value_30(value_29))
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_24, value_25, value_26, value_27, value_34)
                _roots.operands[-1].append(value_35)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l6714_a40bc0c374_6.get()
                _roots.operands[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell("HTMLElement.prototype")
                _roots.operands[-1].append(value_39)
                value_40 = _Cell("isContentEditable")
                _roots.operands[-1].append(value_40)
                value_41 = _Cell("get")
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l6713_a973fb581c_0.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                def value_44(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_ff3ffd1a4c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        return value_44(value_46)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_ff3ffd1a4c, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_ff3ffd1a4c), (state, capture0,))
                value_47 = _roots.keep(value_44(value_43))
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_38, value_39, value_40, value_41, value_48)
                _roots.operands[-1].append(value_49)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_e26b3ab593 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_e26b3ab593(state, local_t2p_l6715_632d87a775_0, local_t2p_l6716_997ced5d00_1, local_t2p_l6717_55cf8a9348_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_e26b3ab593"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_e26b3ab593, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_e26b3ab593:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_e26b3ab593 = True
    with state._heap.frame(state, (local_t2p_l6715_632d87a775_0, local_t2p_l6716_997ced5d00_1, local_t2p_l6717_55cf8a9348_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6715_632d87a775_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6715_632d87a775_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l6716_997ced5d00_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_editable_ts_index_615____5c150d63f1(state, value_7, value_10)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_editable_ts_value_859____2ae07cd6b5(state, value_5, value_12)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_330b395bb8 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_330b395bb8(state, local_t2p_l6718_db13ba05e1_0, local_t2p_l6719_13e19d4e62_1, local_t2p_l6720_01f38a7cc9_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_330b395bb8"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_330b395bb8, unit_557cc4ea44b0, unit_73e301235121, unit_8bbb157562b1, unit_bc6bfd611a40, unit_d4a918f8e741, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_330b395bb8:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_330b395bb8 = True
    with state._heap.frame(state, (local_t2p_l6718_db13ba05e1_0, local_t2p_l6719_13e19d4e62_1, local_t2p_l6720_01f38a7cc9_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6718_db13ba05e1_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6719_13e19d4e62_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_editable_ts_index_615____5c150d63f1(state, value_5, value_8)
                local_t2p_l6721_38cfd6ce59_9 = value_9
            try:
                local_t2p_l6722_cc4a912116_10 = "Failed to set the 'contentEditable' property on 'HTMLElement': "
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6720_01f38a7cc9_2.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = _roots.keep(len(value_13.cells))
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = _Cell("t2p: direct contentEditable setter needs its missing-argument protocol")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
                        _roots.operands[-1].append(value_19)
                        raise _Return(value_19)
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l6720_01f38a7cc9_2.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = _roots.keep(0.0)
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_24 = value_21.cells[value_23].get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l6722_cc4a912116_10
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_26, value_28)
                local_t2p_l6723_b7ed796c7f_29 = value_29
            with _roots.heap.statement_context:
                value_31 = local_t2p_l6723_b7ed796c7f_29
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_32)
                local_t2p_l6724_df1064e9cd_33 = value_33
            with _roots.heap.statement_context:
                value_35 = local_t2p_l6724_df1064e9cd_33
                value_36 = value_35 == "inherit"
                if value_36:
                    with _roots.heap.statement_context:
                        value_37 = local_t2p_l6718_db13ba05e1_0.get()
                        _roots.operands[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = local_t2p_l6721_38cfd6ce59_9
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell("contenteditable")
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_6759f16e67(state, value_40, value_42, value_43)
                else:
                    with _roots.heap.statement_context:
                        value_45 = local_t2p_l6724_df1064e9cd_33
                        value_46 = value_45 == "true"
                        value_47 = value_46
                        if not value_46:
                            value_48 = local_t2p_l6724_df1064e9cd_33
                            value_49 = value_48 == "false"
                            value_47 = value_49
                        value_50 = value_47
                        if not value_47:
                            value_51 = local_t2p_l6724_df1064e9cd_33
                            value_52 = value_51 == "plaintext-only"
                            value_50 = value_52
                        if value_50:
                            with _roots.heap.statement_context:
                                value_53 = local_t2p_l6718_db13ba05e1_0.get()
                                _roots.operands[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _roots.operands[-1].append(value_54)
                                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = local_t2p_l6721_38cfd6ce59_9
                                value_58 = _Cell(value_57)
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell("contenteditable")
                                _roots.operands[-1].append(value_59)
                                value_60 = local_t2p_l6724_df1064e9cd_33
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, value_56, value_58, value_59, value_61)
                        else:
                            with _roots.heap.statement_context:
                                value_63 = local_t2p_l6718_db13ba05e1_0.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = _Cell("SyntaxError")
                                _roots.operands[-1].append(value_65)
                                value_66 = local_t2p_l6722_cc4a912116_10
                                value_67 = value_66 + "The value provided ('"
                                value_68 = local_t2p_l6723_b7ed796c7f_29
                                value_69 = value_67 + value_68
                                value_70 = value_69 + "') is not one of 'true', 'false', 'plaintext-only', or 'inherit'."
                                value_71 = _Cell(value_70)
                                _roots.operands[-1].append(value_71)
                                value_72 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_64, value_65, value_71)
                                _roots.operands[-1].append(value_72)
                                raise _Thrown("_exception_37f69ecb266d05", value_72, True)
            with _roots.heap.statement_context:
                value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_73)
                raise _Return(value_73)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_ff3ffd1a4c = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_ff3ffd1a4c(state, local_t2p_l6725_119bd5e578_0, local_t2p_l6726_237bcb7ee3_1, local_t2p_l6727_76c29c5e5e_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_ff3ffd1a4c"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_ff3ffd1a4c, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_ff3ffd1a4c:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_ff3ffd1a4c = True
    with state._heap.frame(state, (local_t2p_l6725_119bd5e578_0, local_t2p_l6726_237bcb7ee3_1, local_t2p_l6727_76c29c5e5e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6725_119bd5e578_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6726_237bcb7ee3_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_editable_ts_index_615____5c150d63f1(state, value_5, value_8)
                local_t2p_l6728_f453f63465_9 = value_9
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_11 = local_t2p_l6728_f453f63465_9
                        value_12 = value_11 >= 0.0
                        value_13 = value_12
                    finally:
                        _roots.heap.poll()
                    if not value_13:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l6725_119bd5e578_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l6728_f453f63465_9
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_17, value_19)
                                _roots.operands[-1].append(value_20)
                                local_t2p_l6729_6d2187235c_20 = _roots.bind(_Cell(value_20))
                            with _roots.heap.statement_context:
                                value_22 = local_t2p_l6729_6d2187235c_20.get()
                                _roots.operands[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                                value_25 = value_24 == "http://www.w3.org/1999/xhtml"
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = local_t2p_l6725_119bd5e578_0.get()
                                        _roots.operands[-1].append(value_26)
                                        value_27 = _Cell(value_26)
                                        _roots.operands[-1].append(value_27)
                                        value_28 = local_t2p_l6728_f453f63465_9
                                        value_29 = _Cell(value_28)
                                        _roots.operands[-1].append(value_29)
                                        value_30 = fn_t2p_rt_browser_editable_ts_value_859____2ae07cd6b5(state, value_27, value_29)
                                        local_t2p_l6730_a396e41544_30 = value_30
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l6730_a396e41544_30
                                        value_33 = value_32 == "true"
                                        value_34 = value_33
                                        if not value_33:
                                            value_35 = local_t2p_l6730_a396e41544_30
                                            value_36 = value_35 == "plaintext-only"
                                            value_34 = value_36
                                        if value_34:
                                            def value_37():
                                                nonlocal local_t2p_l6728_f453f63465_9, local_t2p_l6730_a396e41544_30
                                                with _roots.heap.statement_context:
                                                    value_38 = _Cell(True)
                                                    _roots.operands[-1].append(value_38)
                                                    value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_38)
                                                    _roots.operands[-1].append(value_39)
                                                    raise _Return(value_39)
                                            value_37()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_40 = local_t2p_l6730_a396e41544_30
                                        value_41 = value_40 == "false"
                                        if value_41:
                                            def value_42():
                                                nonlocal local_t2p_l6728_f453f63465_9, local_t2p_l6730_a396e41544_30
                                                with _roots.heap.statement_context:
                                                    value_43 = _Cell(False)
                                                    _roots.operands[-1].append(value_43)
                                                    value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_43)
                                                    _roots.operands[-1].append(value_44)
                                                    raise _Return(value_44)
                                            value_42()
                                        else:
                                            pass
                                else:
                                    pass
                            try:
                                value_45 = local_t2p_l6729_6d2187235c_20.get()
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = (value_46._fields[5].get() if value_46._addressed & (1 << 5) else value_46._fields[5])
                                local_t2p_l6728_f453f63465_9 = value_47
                            finally:
                                _roots.heap.poll()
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
            with _roots.heap.statement_context:
                value_48 = _Cell(False)
                _roots.operands[-1].append(value_48)
                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_48)
                _roots.operands[-1].append(value_49)
                _roots.operands[0].append(value_49)
                return value_49
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
