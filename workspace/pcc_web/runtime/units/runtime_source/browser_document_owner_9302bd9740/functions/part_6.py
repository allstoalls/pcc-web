# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_resizeE_ae9fbde499 = False
def fn_t2p_rt_browser_document_owner_ts_resizeE_ae9fbde499(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_resizeE_ae9fbde499"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
        local_t2p_l153_32630c5be0_1 = local_t2p_l153_32630c5be0_1._value if not local_t2p_l153_32630c5be0_1._state else local_t2p_l153_32630c5be0_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_resizeE_ae9fbde499, unit_01f1acaed127, unit_53e69988cd49, unit_f1690520dd71
    if not _linked_fn_t2p_rt_browser_document_owner_ts_resizeE_ae9fbde499:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        _linked_fn_t2p_rt_browser_document_owner_ts_resizeE_ae9fbde499 = True
    try:
        value_3 = local_t2p_l152_3241db987f_0
        value_4 = _Cell(value_3)
        def value_5(capture0):
            def invoke(argument1, argument2):
                return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5b9020d6e7(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_6 = capture0._value if not capture0._state else capture0.get()
                value_7 = _Cell(value_6)
                return value_5(value_7)
            return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5b9020d6e7, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5b9020d6e7), (state, capture0,))
        value_8 = value_5(value_4)
        local_t2p_l154_d6377fcd0c_8 = value_8
        value_10 = local_t2p_l154_d6377fcd0c_8
        value_11 = [_Cell(item) for item in ("target", "contentRect", "contentBoxSize", "borderBoxSize", "devicePixelContentBoxSize",)]
        value_12 = _Vector(value_11, 5)
        local_t2p_l155_a896252f35_12 = _Cell(value_12)
        value_14 = local_t2p_l155_a896252f35_12
        value_15 = value_14
        if value_10 is None:
            raise PortableFault(1, None)
        value_16 = value_10.invoke("ResizeObserverEntry", value_15)
        local_t2p_l156_cfe87aebb9_16 = value_16
        value_18 = local_t2p_l154_d6377fcd0c_8
        value_19 = _Cell("inlineSize")
        value_20 = _Cell("blockSize")
        value_21 = _Vector([value_19, value_20], 2)
        local_t2p_l157_50fb04dc1b_21 = _Cell(value_21)
        value_23 = local_t2p_l157_50fb04dc1b_21
        value_24 = value_23
        if value_18 is None:
            raise PortableFault(1, None)
        value_25 = value_18.invoke("ResizeObserverSize", value_24)
        local_t2p_l158_d72a5b5a82_25 = value_25
        value_27 = local_t2p_l158_d72a5b5a82_25
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1, argument2):
                return unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1937936a7d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = value_30.clone() if value_30 is not None else None
                value_32 = _Cell(value_31)
                return value_29(value_32)
            return _Function(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1937936a7d, invoke, clone, state._function_code(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1937936a7d), (state, capture0,))
        value_33 = value_29(value_28)
        local_t2p_l159_6525af1b89_33 = value_33
        value_35 = local_t2p_l152_3241db987f_0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l153_32630c5be0_1
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l156_cfe87aebb9_16
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l159_6525af1b89_33
        value_42 = _Cell(value_41)
        def value_43(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d86eb2d34(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _Cell(value_44)
                value_46 = capture1._value if not capture1._state else capture1.get()
                value_47 = _Cell(value_46)
                value_48 = capture2._value if not capture2._state else capture2.get()
                value_49 = value_48.clone() if value_48 is not None else None
                value_50 = _Cell(value_49)
                value_51 = capture3._value if not capture3._state else capture3.get()
                value_52 = value_51.clone() if value_51 is not None else None
                value_53 = _Cell(value_52)
                return value_43(value_45, value_47, value_50, value_53)
            return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d86eb2d34, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d86eb2d34), (state, capture0, capture1, capture2, capture3,))
        value_54 = value_43(value_36, value_38, value_40, value_42)
        return value_54
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_94c14206f2 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_94c14206f2(state, local_t2p_l360_0fb3d2e78f_0, local_t2p_l361_5f6d7b4964_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_94c14206f2"
    if not _by_value:
        local_t2p_l360_0fb3d2e78f_0 = local_t2p_l360_0fb3d2e78f_0._value if not local_t2p_l360_0fb3d2e78f_0._state else local_t2p_l360_0fb3d2e78f_0.get()
        local_t2p_l361_5f6d7b4964_1 = local_t2p_l361_5f6d7b4964_1._value if not local_t2p_l361_5f6d7b4964_1._state else local_t2p_l361_5f6d7b4964_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_94c14206f2, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_94c14206f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_94c14206f2 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l362_879b73cb89_3 = _Cell(value_3)
        value_5 = local_t2p_l362_879b73cb89_3
        value_6 = value_5
        local_t2p_l363_609a962c3d_6 = value_6
        value_8 = local_t2p_l361_5f6d7b4964_1
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_12 = local_t2p_l360_0fb3d2e78f_0
            value_13 = local_t2p_l361_5f6d7b4964_1
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = local_t2p_l363_609a962c3d_6
            if not isinstance(value_12, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
            value_16 = value_12.entries.get(id(value_14))
            if value_16 is None:
                value_17 = value_15
            else:
                value_17 = value_16[1]
            value_18 = value_17
            value_11 = value_18
        else:
            value_19 = local_t2p_l363_609a962c3d_6
            value_11 = value_19
        local_t2p_l364_986e6144f4_19 = value_11
        value_21 = local_t2p_l364_986e6144f4_19
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 == 0.0
        if value_26:
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        value_28 = local_t2p_l364_986e6144f4_19
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = 0.0
        if math.isnan(value_30):
            value_30 = 0
        elif math.isinf(value_30):
            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
        else:
            value_30 = int(value_30)
        value_31 = int(value_30) & ((1 << 64) - 1)
        if value_31 < 0 or value_31 >= len(value_29.cells):
            raise PortableFault(1, None)
        value_32 = value_29.cells[value_31]
        value_32 = value_32._value if not value_32._state else value_32.get()
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f462389dc = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f462389dc(state, local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3, local_t2p_l425_ecf64a3b95_4, local_t2p_l426_7af04a8f4d_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f462389dc"
    if not _by_value:
        local_t2p_l421_8683cd7679_0 = local_t2p_l421_8683cd7679_0._value if not local_t2p_l421_8683cd7679_0._state else local_t2p_l421_8683cd7679_0.get()
        local_t2p_l422_e0d8907585_1 = local_t2p_l422_e0d8907585_1._value if not local_t2p_l422_e0d8907585_1._state else local_t2p_l422_e0d8907585_1.get()
        local_t2p_l423_fc274b76e1_2 = local_t2p_l423_fc274b76e1_2._value if not local_t2p_l423_fc274b76e1_2._state else local_t2p_l423_fc274b76e1_2.get()
        local_t2p_l424_7b20a309d4_3 = local_t2p_l424_7b20a309d4_3._value if not local_t2p_l424_7b20a309d4_3._state else local_t2p_l424_7b20a309d4_3.get()
        local_t2p_l425_ecf64a3b95_4 = local_t2p_l425_ecf64a3b95_4._value if not local_t2p_l425_ecf64a3b95_4._state else local_t2p_l425_ecf64a3b95_4.get()
        local_t2p_l426_7af04a8f4d_5 = local_t2p_l426_7af04a8f4d_5._value if not local_t2p_l426_7af04a8f4d_5._state else local_t2p_l426_7af04a8f4d_5.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f462389dc, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f462389dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f462389dc = True
    try:
        value_7 = local_t2p_l423_fc274b76e1_2
        local_t2p_l427_7597dba74e_7 = value_7
        while True:
            value_9 = local_t2p_l427_7597dba74e_7
            value_10 = value_9 > 0.0
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l421_8683cd7679_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                value_15 = local_t2p_l427_7597dba74e_7
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_15, True)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                local_t2p_l427_7597dba74e_7 = value_18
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
        value_19 = local_t2p_l427_7597dba74e_7
        value_20 = value_19 < 0.0
        if value_20:
            value_21 = [_Cell(item) for item in (0.0, 0.0, 0.0, 0.0,)]
            value_22 = _Vector(value_21, 4)
            local_t2p_l428_bb839307d8_22 = _Cell(value_22)
            value_24 = local_t2p_l428_bb839307d8_22
            value_25 = value_24
            return value_25
        else:
            pass
        value_26 = local_t2p_l422_e0d8907585_1
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28.invoke()
        value_30 = local_t2p_l422_e0d8907585_1
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
        value_33 = local_t2p_l423_fc274b76e1_2
        value_34 = local_t2p_l424_7b20a309d4_3
        value_35 = local_t2p_l425_ecf64a3b95_4
        value_36 = local_t2p_l426_7af04a8f4d_5
        if value_32 is None:
            raise PortableFault(1, None)
        value_37 = value_32.invoke(value_33, value_34, value_35, value_36)
        local_t2p_l429_566fb868c4_37 = value_37
        value_39 = local_t2p_l429_566fb868c4_37
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = len(value_40.cells)
        value_42 = int(value_41) & ((1 << 64) - 1)
        value_43 = float(value_42)
        value_44 = value_43 != 4.0
        if value_44:
            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: scroll position and extent require a measured scrollport", True)
            value_46 = _Vector([], 0)
            local_t2p_l430_688a88d892_46 = _Cell(value_46)
            value_48 = local_t2p_l430_688a88d892_46
            value_49 = value_48
            return value_49
        else:
            pass
        value_50 = local_t2p_l429_566fb868c4_37
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f5410e3dfb = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_f5410e3dfb(state, local_t2p_l510_f728cb540b_0, local_t2p_l511_fda375da5f_1, local_t2p_l512_06d1e42187_2, local_t2p_l513_e75f8ec5d5_3, local_t2p_l514_a1b60fd3d9_4, local_t2p_l515_5a7553e71f_5, local_t2p_l516_ae30b01bc5_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_f5410e3dfb"
    if not _by_value:
        local_t2p_l510_f728cb540b_0 = local_t2p_l510_f728cb540b_0._value if not local_t2p_l510_f728cb540b_0._state else local_t2p_l510_f728cb540b_0.get()
        local_t2p_l511_fda375da5f_1 = local_t2p_l511_fda375da5f_1._value if not local_t2p_l511_fda375da5f_1._state else local_t2p_l511_fda375da5f_1.get()
        local_t2p_l512_06d1e42187_2 = local_t2p_l512_06d1e42187_2._value if not local_t2p_l512_06d1e42187_2._state else local_t2p_l512_06d1e42187_2.get()
        local_t2p_l513_e75f8ec5d5_3 = local_t2p_l513_e75f8ec5d5_3._value if not local_t2p_l513_e75f8ec5d5_3._state else local_t2p_l513_e75f8ec5d5_3.get()
        local_t2p_l514_a1b60fd3d9_4 = local_t2p_l514_a1b60fd3d9_4._value if not local_t2p_l514_a1b60fd3d9_4._state else local_t2p_l514_a1b60fd3d9_4.get()
        local_t2p_l516_ae30b01bc5_6 = local_t2p_l516_ae30b01bc5_6._value if not local_t2p_l516_ae30b01bc5_6._state else local_t2p_l516_ae30b01bc5_6.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f5410e3dfb, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f5410e3dfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f5410e3dfb = True
    try:
        value_8 = local_t2p_l516_ae30b01bc5_6
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        local_t2p_l517_0d317d136f_9 = value_9
        value_11 = local_t2p_l517_0d317d136f_9
        value_12 = value_11.tag
        value_13 = value_12 != 7
        value_14 = value_13
        if value_13:
            value_15 = local_t2p_l517_0d317d136f_9
            value_16 = value_15.tag
            value_17 = value_16 != 1
            value_14 = value_17
        value_18 = value_14
        if value_14:
            value_19 = local_t2p_l517_0d317d136f_9
            value_20 = value_19.tag
            value_21 = value_20 != 0
            value_18 = value_21
        if value_18:
            value_22 = local_t2p_l514_a1b60fd3d9_4
            value_23 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_22, "fromRect", True)
            value_24 = value_23 + "The provided value is not of type 'DOMRectInit'."
            value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24, True)
            return value_25
        else:
            pass
        value_26 = [_Cell(item) for item in (0.0, 0.0, 0.0, 0.0,)]
        value_27 = _Vector(value_26, 4)
        local_t2p_l518_0660c091ee_27 = _Cell(value_27)
        value_29 = local_t2p_l518_0660c091ee_27
        value_30 = value_29
        local_t2p_l519_8cffd8b1b1_30 = value_30
        value_32 = [_Cell(item) for item in (3.0, 2.0, 0.0, 1.0,)]
        value_33 = _Vector(value_32, 4)
        local_t2p_l520_24a0ed1c81_33 = _Cell(value_33)
        value_35 = local_t2p_l520_24a0ed1c81_33
        value_36 = value_35
        local_t2p_l521_fb7dbd9e24_36 = value_36
        value_38 = local_t2p_l517_0d317d136f_9
        value_39 = value_38.tag
        value_40 = value_39 == 7
        if value_40:
            local_t2p_l522_60f1e343f3_40 = 0.0
            while True:
                value_42 = local_t2p_l522_60f1e343f3_40
                value_43 = value_42 < 4.0
                value_44 = value_43
                if not value_44:
                    break
                try:
                    value_45 = local_t2p_l521_fb7dbd9e24_36
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = local_t2p_l522_60f1e343f3_40
                    value_48 = value_47
                    if math.isnan(value_48):
                        value_48 = 0
                    elif math.isinf(value_48):
                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                    else:
                        value_48 = int(value_48)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    if value_49 < 0 or value_49 >= len(value_46.cells):
                        raise PortableFault(1, None)
                    value_50 = value_46.cells[value_49]
                    value_50 = value_50._value if not value_50._state else value_50.get()
                    local_t2p_l523_dc52ff6926_50 = value_50
                    value_52 = None
                    try:
                        value_54 = local_t2p_l519_8cffd8b1b1_30
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_53 = value_55
                    except PortableFault as value_56:
                        value_52 = value_56
                        value_53 = None
                    value_57 = local_t2p_l523_dc52ff6926_50
                    value_58 = value_57
                    if math.isnan(value_58):
                        value_58 = 0
                    elif math.isinf(value_58):
                        value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                    else:
                        value_58 = int(value_58)
                    value_59 = int(value_58) & ((1 << 64) - 1)
                    value_60 = local_t2p_l511_fda375da5f_1
                    value_61 = local_t2p_l517_0d317d136f_9
                    value_62 = local_t2p_l510_f728cb540b_0
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = local_t2p_l523_dc52ff6926_50
                    value_65 = value_64
                    if math.isnan(value_65):
                        value_65 = 0
                    elif math.isinf(value_65):
                        value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                    else:
                        value_65 = int(value_65)
                    value_66 = int(value_65) & ((1 << 64) - 1)
                    if value_66 < 0 or value_66 >= len(value_63.cells):
                        raise PortableFault(1, None)
                    value_67 = value_63.cells[value_66]
                    value_67 = value_67._value if not value_67._state else value_67.get()
                    value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, value_67, True)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_69 = value_60.invoke(value_68)
                    if value_52 is not None:
                        raise value_52
                    if value_59 < 0 or value_59 >= len(value_53.cells):
                        raise PortableFault(1, None)
                    value_53.cells[value_59].value = value_69
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_70 = local_t2p_l522_60f1e343f3_40
                    value_71 = value_70 + 1.0
                    local_t2p_l522_60f1e343f3_40 = value_71
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_72 = local_t2p_l512_06d1e42187_2
        value_73 = local_t2p_l513_e75f8ec5d5_3
        value_74 = not (value_73)
        value_75 = local_t2p_l519_8cffd8b1b1_30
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
        value_80 = local_t2p_l519_8cffd8b1b1_30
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
        value_85 = local_t2p_l519_8cffd8b1b1_30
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
        value_90 = local_t2p_l519_8cffd8b1b1_30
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
        if value_72 is None:
            raise PortableFault(1, None)
        value_95 = value_72.invoke(value_74, value_79, value_84, value_89, value_94)
        return value_95
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
