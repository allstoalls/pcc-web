# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, local_t2p_l3866_5ccf54ee2d_0, local_t2p_l3867_e7565cc0e4_1) -> str:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l3867_e7565cc0e4_1.get()
            value_4 = "Failed to execute '" + value_3
            value_5 = value_4 + "' on '"
            value_6 = local_t2p_l3866_5ccf54ee2d_0.get()
            value_7 = value_5 + value_6
            value_8 = value_7 + "': "
            _leaf_result = value_8
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3866_5ccf54ee2d_0, local_t2p_l3867_e7565cc0e4_1, _leaf_result))

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613 = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, local_t2p_l3868_c5379fbb25_0, local_t2p_l3869_0722a4e760_1, local_t2p_l3870_f0ca896722_2) -> None:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613"
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613 = True
    with state._heap.frame(state, (local_t2p_l3868_c5379fbb25_0, local_t2p_l3869_0722a4e760_1, local_t2p_l3870_f0ca896722_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l3868_c5379fbb25_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = local_t2p_l3869_0722a4e760_1.get()
                value_10 = value_8 < value_9
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l3870_f0ca896722_2.get()
                        with _roots.heap.scope_context:
                            try:
                                value_12 = local_t2p_l3869_0722a4e760_1.get()
                                local_t2p_l3871_512b1a6e06_12 = value_12
                            finally:
                                _roots.heap.poll()
                            value_14 = local_t2p_l3871_512b1a6e06_12
                            value_15 = value_14 == 0.0
                            if value_15:
                                value_16 = "0"
                            else:
                                value_17 = local_t2p_l3871_512b1a6e06_12
                                value_18 = _roots.keep(_t2p_float_text(value_17, 64, "Decimal"))
                                value_16 = value_18
                            value_19 = _roots.keep(value_16)
                        value_20 = value_11 + value_19
                        value_21 = local_t2p_l3869_0722a4e760_1.get()
                        value_22 = value_21 == 1.0
                        if value_22:
                            value_23 = " argument required"
                        else:
                            value_23 = " arguments required"
                        value_24 = value_20 + value_23
                        value_25 = value_24 + ", but only "
                        with _roots.heap.scope_context:
                            try:
                                value_26 = local_t2p_l3868_c5379fbb25_0.get()
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                value_28 = len(value_27.cells)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                value_30 = float(value_29)
                                local_t2p_l3872_e74b92c07b_30 = value_30
                            finally:
                                _roots.heap.poll()
                            value_32 = local_t2p_l3872_e74b92c07b_30
                            value_33 = value_32 == 0.0
                            if value_33:
                                value_34 = "0"
                            else:
                                value_35 = local_t2p_l3872_e74b92c07b_30
                                value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                value_34 = value_36
                            value_37 = _roots.keep(value_34)
                        value_38 = value_25 + value_37
                        value_39 = value_38 + " present."
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_40)
                        _roots.operands[-1].append(value_41)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90 = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, local_t2p_l3873_eddbc3eac8_0, local_t2p_l3874_b49b831bde_1) -> str:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90"
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90 = True
    with state._heap.frame(state, (local_t2p_l3873_eddbc3eac8_0, local_t2p_l3874_b49b831bde_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l3873_eddbc3eac8_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("string")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l3874_b49b831bde_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3(state, value_5, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l3875_7d3782a292_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l3875_7d3782a292_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                value_13 = value_12 == 5
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l3874_b49b831bde_1.get()
                        value_15 = value_14 + "Cannot convert a Symbol value to a string"
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_16)
                        _roots.operands[-1].append(value_17)
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l3875_7d3782a292_9.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_20)
                return value_21
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb(state, local_t2p_l3876_9e67303504_0) -> bool:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb"
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb, unit_3e8550d7330a, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb = True
    with state._heap.frame(state, (local_t2p_l3876_9e67303504_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l3876_9e67303504_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l3877_898598f1f3_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l3877_898598f1f3_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l3878_0b55a940d4_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domAsciiA_f5c19c6b7f(state)
                _roots.operands[-1].append(value_10)
                local_t2p_l3879_8f0a91fd1c_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l3878_0b55a940d4_8.get()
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
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3880_8562d86ede_17 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_19 = local_t2p_l3880_8562d86ede_17
                            value_20 = local_t2p_l3878_0b55a940d4_8.get()
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_19 < value_24
                            value_26 = value_25
                        finally:
                            _roots.heap.poll()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_27 = local_t2p_l3878_0b55a940d4_8.get()
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = local_t2p_l3880_8562d86ede_17
                                value_30 = _roots.keep(value_29)
                                if math.isnan(value_30):
                                    value_30 = 0
                                elif math.isinf(value_30):
                                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                else:
                                    value_30 = int(value_30)
                                value_31 = int(value_30) & ((1 << 64) - 1)
                                if value_31 < 0 or value_31 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_32 = value_28.cells[value_31].get()
                                value_33 = value_32 > 127.0
                                if value_33:
                                    with _roots.heap.statement_context:
                                        value_34 = _Cell("t2p: non-ASCII attribute name validation needs the original browser profile")
                                        _roots.operands[-1].append(value_34)
                                        value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_34)
                                        _roots.operands[-1].append(value_35)
                                    try:
                                        return False
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_36 = local_t2p_l3879_8f0a91fd1c_10.get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = local_t2p_l3878_0b55a940d4_8.get()
                                _roots.operands[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = local_t2p_l3880_8562d86ede_17
                                value_41 = _roots.keep(value_40)
                                if math.isnan(value_41):
                                    value_41 = 0
                                elif math.isinf(value_41):
                                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                else:
                                    value_41 = int(value_41)
                                value_42 = int(value_41) & ((1 << 64) - 1)
                                if value_42 < 0 or value_42 >= len(value_39.cells):
                                    raise PortableFault(1, None)
                                value_43 = value_39.cells[value_42].get()
                                value_44 = _roots.keep(value_43)
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_37.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_37.cells[value_45].get()
                                value_47 = _roots.keep(not (value_46))
                                if value_47:
                                    try:
                                        return False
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
                                value_48 = local_t2p_l3880_8562d86ede_17
                                value_49 = value_48 + 1.0
                                local_t2p_l3880_8562d86ede_17 = value_49
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f(state, local_t2p_l3881_7c32a11c9d_0) -> bool:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f"
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f, unit_3e8550d7330a, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f = True
    with state._heap.frame(state, (local_t2p_l3881_7c32a11c9d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l3881_7c32a11c9d_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l3882_dec969d01c_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l3882_dec969d01c_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l3883_43b2620de2_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domAsciiT_304815b234(state)
                _roots.operands[-1].append(value_10)
                local_t2p_l3884_1986341455_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domAsciiT_655f24c0ce(state)
                _roots.operands[-1].append(value_12)
                local_t2p_l3885_435185c1ee_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l3883_43b2620de2_8.get()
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
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3886_9218b70aac_19 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l3886_9218b70aac_19
                            value_22 = local_t2p_l3883_43b2620de2_8.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            _roots.heap.poll()
                        if not value_28:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l3883_43b2620de2_8.get()
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = local_t2p_l3886_9218b70aac_19
                                value_32 = _roots.keep(value_31)
                                if math.isnan(value_32):
                                    value_32 = 0
                                elif math.isinf(value_32):
                                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                else:
                                    value_32 = int(value_32)
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                if value_33 < 0 or value_33 >= len(value_30.cells):
                                    raise PortableFault(1, None)
                                value_34 = value_30.cells[value_33].get()
                                value_35 = value_34 > 127.0
                                if value_35:
                                    with _roots.heap.statement_context:
                                        value_36 = _Cell("t2p: non-ASCII element name validation needs the original browser profile")
                                        _roots.operands[-1].append(value_36)
                                        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                                        _roots.operands[-1].append(value_37)
                                    try:
                                        return False
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_38 = local_t2p_l3886_9218b70aac_19
                                value_39 = value_38 == 0.0
                                if value_39:
                                    value_41 = local_t2p_l3884_1986341455_10.get()
                                    _roots.operands[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _roots.operands[-1].append(value_42)
                                    value_43 = local_t2p_l3883_43b2620de2_8.get()
                                    _roots.operands[-1].append(value_43)
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _roots.operands[-1].append(value_44)
                                    value_45 = local_t2p_l3886_9218b70aac_19
                                    value_46 = _roots.keep(value_45)
                                    if math.isnan(value_46):
                                        value_46 = 0
                                    elif math.isinf(value_46):
                                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                    else:
                                        value_46 = int(value_46)
                                    value_47 = int(value_46) & ((1 << 64) - 1)
                                    if value_47 < 0 or value_47 >= len(value_44.cells):
                                        raise PortableFault(1, None)
                                    value_48 = value_44.cells[value_47].get()
                                    value_49 = _roots.keep(value_48)
                                    if math.isnan(value_49):
                                        value_49 = 0
                                    elif math.isinf(value_49):
                                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                    else:
                                        value_49 = int(value_49)
                                    value_50 = int(value_49) & ((1 << 64) - 1)
                                    if value_50 < 0 or value_50 >= len(value_42.cells):
                                        raise PortableFault(1, None)
                                    value_51 = value_42.cells[value_50].get()
                                    value_40 = value_51
                                else:
                                    value_52 = local_t2p_l3885_435185c1ee_12.get()
                                    _roots.operands[-1].append(value_52)
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.get()
                                    _roots.operands[-1].append(value_53)
                                    value_54 = local_t2p_l3883_43b2620de2_8.get()
                                    _roots.operands[-1].append(value_54)
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    _roots.operands[-1].append(value_55)
                                    value_56 = local_t2p_l3886_9218b70aac_19
                                    value_57 = _roots.keep(value_56)
                                    if math.isnan(value_57):
                                        value_57 = 0
                                    elif math.isinf(value_57):
                                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                    else:
                                        value_57 = int(value_57)
                                    value_58 = int(value_57) & ((1 << 64) - 1)
                                    if value_58 < 0 or value_58 >= len(value_55.cells):
                                        raise PortableFault(1, None)
                                    value_59 = value_55.cells[value_58].get()
                                    value_60 = _roots.keep(value_59)
                                    if math.isnan(value_60):
                                        value_60 = 0
                                    elif math.isinf(value_60):
                                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                    else:
                                        value_60 = int(value_60)
                                    value_61 = int(value_60) & ((1 << 64) - 1)
                                    if value_61 < 0 or value_61 >= len(value_53.cells):
                                        raise PortableFault(1, None)
                                    value_62 = value_53.cells[value_61].get()
                                    value_40 = value_62
                                value_63 = _roots.keep(not (value_40))
                                if value_63:
                                    try:
                                        return False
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
                                value_64 = local_t2p_l3886_9218b70aac_19
                                value_65 = value_64 + 1.0
                                local_t2p_l3886_9218b70aac_19 = value_65
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
