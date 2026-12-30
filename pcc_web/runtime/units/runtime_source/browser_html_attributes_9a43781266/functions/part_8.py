# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc = False
def fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc(state, local_t2p_l7621_15c0a8f770_0, local_t2p_l7622_93345c5db6_1) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_c6954235e807
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        _linked_fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc = True
    with state._heap.frame(state, (local_t2p_l7621_15c0a8f770_0, local_t2p_l7622_93345c5db6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7621_15c0a8f770_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l7622_93345c5db6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_4, value_7)
                local_t2p_l7623_5cea46b4db_8 = value_8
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
                value_10 = local_t2p_l7621_15c0a8f770_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7623_5cea46b4db_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                value_19 = value_18 != "script"
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_20)
                        _stmt_stack[-1].append(value_21)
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
                        value_22 = -(1.0)
                        return value_22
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
            try:
                value_23 = local_t2p_l7623_5cea46b4db_8
                return value_23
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

_linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221 = False
def fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221(state, local_t2p_l7668_5093ed54f3_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221, unit_1b146fe98089, unit_232313f05355, unit_3fe2d36104ed, unit_466760dbac82, unit_557cc4ea44b0, unit_63336971e538, unit_7dbcdaa0f0fa, unit_8be3088411c7, unit_97cda5313dde, unit_a3f5c78ce292, unit_b4af222421c8, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_2 as unit_8be3088411c7
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221 = True
    with state._heap.frame(state, (local_t2p_l7668_5093ed54f3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd(state, value_3)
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
                value_5 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef(state, value_6)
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
                value_8 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2(state, value_9)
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
                value_11 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906(state, value_12)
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
                value_14 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd(state, value_15)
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
                        value_17 = _Cell("lang")
                        value_18 = _Cell("title")
                        value_19 = _Cell("dir")
                        value_20 = _Vector([value_17, value_18, value_19], 3)
                        local_t2p_l7669_f9c0c80355_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l7669_f9c0c80355_20)
                    value_23 = value_22
                local_t2p_l7670_f60ce33c0e_23 = value_23
                _roots.scopes[-1].append(local_t2p_l7670_f60ce33c0e_23)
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
                value_25 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("HTMLElement")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l7671_067c6c8100_29 = value_29
                _roots.scopes[-1].append(local_t2p_l7671_067c6c8100_29)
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
                        value_31 = _Vector([], 0)
                        local_t2p_l7672_f3b63d07c5_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l7672_f3b63d07c5_31)
                    value_34 = value_33
                local_t2p_l7673_462af914dd_34 = value_34
                _roots.scopes[-1].append(local_t2p_l7673_462af914dd_34)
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
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_36)
                local_t2p_l7674_e914fd89d8_36 = value_36
                _roots.scopes[-1].append(local_t2p_l7674_e914fd89d8_36)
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
                value_38 = local_t2p_l7674_e914fd89d8_36
                value_39 = _storage._read_tag_722c8d56560652(value_38, _roots.operands[-1])
                value_40 = value_39 == 7
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l7674_e914fd89d8_36
                        if value_41.tag != 7:
                            raise PortableFault(1, None)
                        value_42 = value_41._read(0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("DOMStringMap")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(False)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(True)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_43, value_46, value_49, value_50, value_51, value_52)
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
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l7671_067c6c8100_29
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("HTMLElement.prototype")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("dataset")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("get")
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l7673_462af914dd_34
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l7674_e914fd89d8_36
                value_65 = _storage._copy_722c8d56560652(value_64, False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture2.get()
                        value_73 = _storage._copy_722c8d56560652(value_72, True)
                        value_74 = _Cell(value_73)
                        return value_67(value_69, value_71, value_74)
                    return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488), (state, capture0, capture1, capture2,))
                value_75 = _roots.keep(value_67(value_61, value_63, value_66))
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_56, value_57, value_58, value_59, value_76)
                _stmt_stack[-1].append(value_77)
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
                    local_t2p_l7675_c69d61845e_77 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_79 = local_t2p_l7675_c69d61845e_77
                            value_80 = local_t2p_l7670_f60ce33c0e_23
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_82 = len(value_81.cells)
                            value_83 = int(value_82) & ((1 << 64) - 1)
                            value_84 = float(value_83)
                            value_85 = value_79 < value_84
                            value_86 = value_85
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_86:
                            break
                        try:
                            try:
                                value_87 = local_t2p_l7670_f60ce33c0e_23
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                value_89 = local_t2p_l7675_c69d61845e_77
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
                                local_t2p_l7676_17fd8a7898_92 = value_92
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_94 = local_t2p_l7671_067c6c8100_29
                                value_95 = _storage._copy_722c8d56560652(value_94, False)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell("HTMLElement.prototype")
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l7676_17fd8a7898_92
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell("get")
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l7668_5093ed54f3_0.get()
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = local_t2p_l7676_17fd8a7898_92
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                def value_105(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_106 = capture0.get()
                                        value_107 = _Cell(value_106)
                                        value_108 = capture1.get()
                                        value_109 = _Cell(value_108)
                                        return value_105(value_107, value_109)
                                    return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5), (state, capture0, capture1,))
                                value_110 = _roots.keep(value_105(value_102, value_104))
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_96, value_97, value_99, value_100, value_111)
                                _stmt_stack[-1].append(value_112)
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
                                value_113 = local_t2p_l7671_067c6c8100_29
                                value_114 = _storage._copy_722c8d56560652(value_113, False)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell("HTMLElement.prototype")
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l7676_17fd8a7898_92
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell("set")
                                _stmt_stack[-1].append(value_119)
                                value_120 = local_t2p_l7668_5093ed54f3_0.get()
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l7676_17fd8a7898_92
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                def value_124(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_125 = capture0.get()
                                        value_126 = _Cell(value_125)
                                        value_127 = capture1.get()
                                        value_128 = _Cell(value_127)
                                        return value_124(value_126, value_128)
                                    return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6), (state, capture0, capture1,))
                                value_129 = _roots.keep(value_124(value_121, value_123))
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_115, value_116, value_118, value_119, value_130)
                                _stmt_stack[-1].append(value_131)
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
                                value_132 = local_t2p_l7675_c69d61845e_77
                                value_133 = value_132 + 1.0
                                local_t2p_l7675_c69d61845e_77 = value_133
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
                value_134 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("Document")
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(True)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_135, value_136, value_137)
                _stmt_stack[-1].append(value_138)
                local_t2p_l7677_a1745ae14f_138 = value_138
                _roots.scopes[-1].append(local_t2p_l7677_a1745ae14f_138)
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
                value_140 = local_t2p_l7677_a1745ae14f_138
                value_141 = _storage._copy_722c8d56560652(value_140, False)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("title")
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("get")
                _stmt_stack[-1].append(value_145)
                value_146 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                def value_148(capture0):
                    def invoke(argument1, argument2):
                        return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_149 = capture0.get()
                        value_150 = _Cell(value_149)
                        return value_148(value_150)
                    return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d), (state, capture0,))
                value_151 = _roots.keep(value_148(value_147))
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_142, value_143, value_144, value_145, value_152)
                _stmt_stack[-1].append(value_153)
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
                value_154 = local_t2p_l7677_a1745ae14f_138
                value_155 = _storage._copy_722c8d56560652(value_154, False)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell("title")
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("set")
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l7668_5093ed54f3_0.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                def value_162(capture0):
                    def invoke(argument1, argument2):
                        return unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_163 = capture0.get()
                        value_164 = _Cell(value_163)
                        return value_162(value_164)
                    return _Function(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92, invoke, clone, state._function_code(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92), (state, capture0,))
                value_165 = _roots.keep(value_162(value_161))
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_156, value_157, value_158, value_159, value_166)
                _stmt_stack[-1].append(value_167)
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f(state, local_t2p_l7766_6d825c5507_0, local_t2p_l7767_dd0c36267a_1, local_t2p_l7768_80dd157cb4_2, local_t2p_l7769_453ccd1134_3, local_t2p_l7770_773450330f_4):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f, unit_bc6bfd611a40, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f = True
    with state._heap.frame(state, (local_t2p_l7766_6d825c5507_0, local_t2p_l7767_dd0c36267a_1, local_t2p_l7768_80dd157cb4_2, local_t2p_l7769_453ccd1134_3, local_t2p_l7770_773450330f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7766_6d825c5507_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7769_453ccd1134_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc(state, value_7, value_10)
                local_t2p_l7771_b3a3cdbca1_11 = value_11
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
                value_13 = local_t2p_l7766_6d825c5507_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7771_b3a3cdbca1_11
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("async")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_16, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = value_20.tag
                value_22 = value_21 != 1
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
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
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7772_8ed9b0ca21_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_26 = local_t2p_l7772_8ed9b0ca21_24
                            value_27 = local_t2p_l7768_80dd157cb4_2.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_26 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l7768_80dd157cb4_2.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l7772_8ed9b0ca21_24
                                value_37 = value_36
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
                                value_40 = local_t2p_l7771_b3a3cdbca1_11
                                value_41 = value_39 == value_40
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_42 = _Cell(False)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_42)
                                        _stmt_stack[-1].append(value_43)
                                        _roots.operands[0].append(value_43)
                                        return value_43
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
                                value_44 = local_t2p_l7772_8ed9b0ca21_24
                                value_45 = value_44 + 1.0
                                local_t2p_l7772_8ed9b0ca21_24 = value_45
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
                value_46 = local_t2p_l7771_b3a3cdbca1_11
                value_47 = local_t2p_l7767_dd0c36267a_1.get()
                value_48 = value_46 >= value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_49)
                _stmt_stack[-1].append(value_50)
                _roots.operands[0].append(value_50)
                return value_50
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
