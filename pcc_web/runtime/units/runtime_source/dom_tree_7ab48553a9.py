# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_dom_tree_ts_create_266____04ecad962d = False
def fn_t2p_rt_dom_tree_ts_create_266____04ecad962d(state, local_t2p_l3887_4b392d64ea_0, local_t2p_l3888_ae2169f0e5_1, local_t2p_l3889_38ccbe6bec_2, local_t2p_l3890_94597f3538_3, local_t2p_l3891_914c2b2885_4) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_create_266____04ecad962d"
    global _linked_fn_t2p_rt_dom_tree_ts_create_266____04ecad962d, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_create_266____04ecad962d:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_create_266____04ecad962d = True
    with state._heap.frame(state, (local_t2p_l3887_4b392d64ea_0, local_t2p_l3888_ae2169f0e5_1, local_t2p_l3889_38ccbe6bec_2, local_t2p_l3890_94597f3538_3, local_t2p_l3891_914c2b2885_4,)) as _roots:
        try:
            try:
                value_6 = local_t2p_l3887_4b392d64ea_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                local_t2p_l3892_bc6cbd8cb9_12 = value_12
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_14 = local_t2p_l3887_4b392d64ea_0.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l3892_bc6cbd8cb9_12
                        value_19 = local_t2p_l3888_ae2169f0e5_1.get()
                        value_20 = local_t2p_l3889_38ccbe6bec_2.get()
                        value_21 = local_t2p_l3890_94597f3538_3.get()
                        value_22 = local_t2p_l3891_914c2b2885_4.get()
                        value_23 = _roots.keep(-(1.0))
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l3893_99b7d79967_24 = _roots.bind(_Cell(value_24))
                            finally:
                                _roots.heap.poll()
                            value_26 = _roots.keep(local_t2p_l3893_99b7d79967_24)
                            value_27 = _roots.keep(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_28 = _Vector([], 0)
                                local_t2p_l3894_183c09a86e_28 = _roots.bind(_Cell(value_28))
                            finally:
                                _roots.heap.poll()
                            value_30 = _roots.keep(local_t2p_l3894_183c09a86e_28)
                            value_31 = _roots.keep(value_30)
                        value_32 = _roots.keep(-(1.0))
                        value_33 = _roots.keep(unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomNode_434____d9f7d57a99(value_18, value_19, value_20, value_21, value_22, value_23, value_27, 0.0, value_31, value_32))
                        local_t2p_l3895_e0df159cc8_33 = _roots.bind(_Cell(value_33))
                    value_35 = _roots.keep(local_t2p_l3895_e0df159cc8_33)
                    value_36 = _roots.keep(value_35)
                value_37 = _roots.keep(value_17.capacity)
                try:
                    value_17.cells.append(_Cell(value_36))
                    value_38 = _roots.keep(len(value_17.cells))
                    value_17.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                    if value_17.capacity != value_37:
                        value_17.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_39 = local_t2p_l3892_bc6cbd8cb9_12
                return value_39
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_55_de19d38db9 = False
def fn_t2p_rt_dom_tree_ts_jsDomCreateElement_55_de19d38db9(state, local_t2p_l3896_ec5103c7eb_0, local_t2p_l3897_bbf548d1f6_1, local_t2p_l3898_dcfdfad600_2) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateElement_55_de19d38db9"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_55_de19d38db9, unit_73e301235121
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_55_de19d38db9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_55_de19d38db9 = True
    with state._heap.frame(state, (local_t2p_l3896_ec5103c7eb_0, local_t2p_l3897_bbf548d1f6_1, local_t2p_l3898_dcfdfad600_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l3897_bbf548d1f6_1.get()
                value_5 = value_4 == ""
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l3897_bbf548d1f6_1.get()
                    value_8 = value_7 == "template"
                    value_9 = value_8
                    if value_8:
                        value_10 = local_t2p_l3898_dcfdfad600_2.get()
                        value_11 = value_10 == "http://www.w3.org/1999/xhtml"
                        value_9 = value_11
                    value_6 = value_9
                if value_6:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: this normalized element needs its independent construction protocol")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                    try:
                        value_14 = -(1.0)
                        return value_14
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l3896_ec5103c7eb_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l3897_bbf548d1f6_1.get()
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l3897_bbf548d1f6_1.get()
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l3898_dcfdfad600_2.get()
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("")
                _roots.operands[-1].append(value_23)
                value_24 = fn_t2p_rt_dom_tree_ts_create_266____04ecad962d(state, value_16, value_18, value_20, value_22, value_23)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_1ae6407191 = False
def fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_1ae6407191(state, local_t2p_l3899_0f9c71178a_0, local_t2p_l3900_dcea64ea88_1, local_t2p_l3901_9c516daf3a_2, local_t2p_l3902_759ce84f36_3) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_1ae6407191"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_1ae6407191, unit_73e301235121
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_1ae6407191:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_1ae6407191 = True
    with state._heap.frame(state, (local_t2p_l3899_0f9c71178a_0, local_t2p_l3900_dcea64ea88_1, local_t2p_l3901_9c516daf3a_2, local_t2p_l3902_759ce84f36_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l3901_9c516daf3a_2.get()
                value_6 = value_5 == ""
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l3901_9c516daf3a_2.get()
                    value_9 = value_8 == "template"
                    value_10 = value_9
                    if value_9:
                        value_11 = local_t2p_l3902_759ce84f36_3.get()
                        value_12 = value_11 == "http://www.w3.org/1999/xhtml"
                        value_10 = value_12
                    value_7 = value_10
                if value_7:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("t2p: qualified element needs its independent construction protocol")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                    try:
                        value_15 = -(1.0)
                        return value_15
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l3899_0f9c71178a_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l3900_dcea64ea88_1.get()
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l3901_9c516daf3a_2.get()
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l3902_759ce84f36_3.get()
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("")
                _roots.operands[-1].append(value_24)
                value_25 = fn_t2p_rt_dom_tree_ts_create_266____04ecad962d(state, value_17, value_19, value_21, value_23, value_24)
                return value_25
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_tree_ts_jsDomCreateText_1229__09f5de320f(state, local_t2p_l3903_70d35cc4c7_0, local_t2p_l3904_b9f590ac35_1) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateText_1229__09f5de320f"
    with state._heap.frame(state, (local_t2p_l3903_70d35cc4c7_0, local_t2p_l3904_b9f590ac35_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l3903_70d35cc4c7_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("#text")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l3904_b9f590ac35_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_dom_tree_ts_create_266____04ecad962d(state, value_4, value_5, value_6, value_7, value_9)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_tree_ts_jsDomCreateFragment_1_ab68e013d2(state, local_t2p_l3905_2e8af64e2f_0) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateFragment_1_ab68e013d2"
    with state._heap.frame(state, (local_t2p_l3905_2e8af64e2f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l3905_2e8af64e2f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("#document-fragment")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("")
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_tree_ts_create_266____04ecad962d(state, value_3, value_4, value_5, value_6, value_7)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_1_f2b9336138 = False
def fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_1_f2b9336138(state, local_t2p_l3906_1172a91ae2_0, local_t2p_l3907_0850f2baa0_1, local_t2p_l3908_6be419af5f_2) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_1_f2b9336138"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_1_f2b9336138, unit_73e301235121, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_1_f2b9336138:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_1_f2b9336138 = True
    with state._heap.frame(state, (local_t2p_l3906_1172a91ae2_0, local_t2p_l3907_0850f2baa0_1, local_t2p_l3908_6be419af5f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l3906_1172a91ae2_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l3907_0850f2baa0_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l3909_e2848e50b3_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l3909_e2848e50b3_8.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = value_12 == "#text"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l3909_e2848e50b3_8.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                    value_18 = value_17 == "#comment"
                    value_14 = value_18
                if value_14:
                    try:
                        value_19 = None
                        try:
                            value_21 = local_t2p_l3909_e2848e50b3_8.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_20 = value_22
                        except PortableFault as value_23:
                            value_19 = value_23
                            value_20 = None
                        value_24 = local_t2p_l3908_6be419af5f_2.get()
                        if value_19 is not None:
                            raise value_19
                        value_20._cell(4).value = value_24
                    finally:
                        _roots.heap.poll()
                    try:
                        value_25 = None
                        try:
                            value_27 = local_t2p_l3906_1172a91ae2_0.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_26 = value_28
                        except PortableFault as value_29:
                            value_25 = value_29
                            value_26 = None
                        value_30 = local_t2p_l3906_1172a91ae2_0.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                        value_33 = value_32 + 1.0
                        if value_25 is not None:
                            raise value_25
                        value_26._cell(4).value = value_33
                    finally:
                        _roots.heap.poll()
                    try:
                        value_34 = None
                        try:
                            value_36 = local_t2p_l3906_1172a91ae2_0.get()
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_35 = value_37
                        except PortableFault as value_38:
                            value_34 = value_38
                            value_35 = None
                        value_39 = local_t2p_l3906_1172a91ae2_0.get()
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                        value_42 = value_41 + 1.0
                        if value_34 is not None:
                            raise value_34
                        value_35._cell(3).value = value_42
                    finally:
                        _roots.heap.poll()
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_43 = local_t2p_l3909_e2848e50b3_8.get()
                _roots.operands[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _roots.operands[-1].append(value_44)
                value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                value_46 = value_45 == "#document"
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l3909_e2848e50b3_8.get()
                    _roots.operands[-1].append(value_48)
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    _roots.operands[-1].append(value_49)
                    value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                    value_51 = value_50 == "#documentType"
                    value_47 = value_51
                if value_47:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_52 = local_t2p_l3909_e2848e50b3_8.get()
                _roots.operands[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _roots.operands[-1].append(value_53)
                value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                value_55 = value_54 == ""
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l3909_e2848e50b3_8.get()
                    _roots.operands[-1].append(value_57)
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _roots.operands[-1].append(value_58)
                    value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                    value_60 = value_59 != "#document-fragment"
                    value_56 = value_60
                if value_56:
                    with _roots.heap.statement_context:
                        value_61 = _Cell("t2p: this node text replacement is not admitted")
                        _roots.operands[-1].append(value_61)
                        value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_61)
                        _roots.operands[-1].append(value_62)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3910_2e4c3c1aa8_62 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_64 = local_t2p_l3910_2e4c3c1aa8_62
                            value_65 = local_t2p_l3909_e2848e50b3_8.get()
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            value_67 = (value_66._fields[6].get() if value_66._addressed & (1 << 6) else value_66._fields[6])
                            if value_67 is None:
                                raise PortableFault(1, None)
                            value_68 = value_67.get()
                            value_69 = len(value_68.cells)
                            value_70 = int(value_69) & ((1 << 64) - 1)
                            value_71 = float(value_70)
                            value_72 = value_64 < value_71
                            value_73 = value_72
                        finally:
                            _roots.heap.poll()
                        if not value_73:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_74 = local_t2p_l3906_1172a91ae2_0.get()
                                _roots.operands[-1].append(value_74)
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.get()
                                _roots.operands[-1].append(value_75)
                                value_76 = (value_75._fields[6].get() if value_75._addressed & (1 << 6) else value_75._fields[6])
                                _roots.operands[-1].append(value_76)
                                value_77 = local_t2p_l3909_e2848e50b3_8.get()
                                _roots.operands[-1].append(value_77)
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77.get()
                                _roots.operands[-1].append(value_78)
                                value_79 = (value_78._fields[6].get() if value_78._addressed & (1 << 6) else value_78._fields[6])
                                _roots.operands[-1].append(value_79)
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                _roots.operands[-1].append(value_80)
                                value_81 = local_t2p_l3910_2e4c3c1aa8_62
                                value_82 = _roots.keep(value_81)
                                if math.isnan(value_82):
                                    value_82 = 0
                                elif math.isinf(value_82):
                                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                else:
                                    value_82 = int(value_82)
                                value_83 = int(value_82) & ((1 << 64) - 1)
                                if value_83 < 0 or value_83 >= len(value_80.cells):
                                    raise PortableFault(1, None)
                                value_84 = value_80.cells[value_83].get()
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_85 = value_76.invoke(value_84)
                            try:
                                value_86 = None
                                try:
                                    value_88 = local_t2p_l3906_1172a91ae2_0.get()
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    value_87 = value_89
                                except PortableFault as value_90:
                                    value_86 = value_90
                                    value_87 = None
                                value_91 = local_t2p_l3906_1172a91ae2_0.get()
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91.get()
                                value_93 = (value_92._fields[4].get() if value_92._addressed & (1 << 4) else value_92._fields[4])
                                value_94 = value_93 + 1.0
                                if value_86 is not None:
                                    raise value_86
                                value_87._cell(4).value = value_94
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_95 = _roots.keep(None)
                                try:
                                    value_97 = local_t2p_l3906_1172a91ae2_0.get()
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = local_t2p_l3909_e2848e50b3_8.get()
                                    _roots.operands[-1].append(value_99)
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    _roots.operands[-1].append(value_100)
                                    value_101 = (value_100._fields[6].get() if value_100._addressed & (1 << 6) else value_100._fields[6])
                                    _roots.operands[-1].append(value_101)
                                    if value_101 is None:
                                        raise PortableFault(1, None)
                                    value_102 = value_101.get()
                                    _roots.operands[-1].append(value_102)
                                    value_103 = local_t2p_l3910_2e4c3c1aa8_62
                                    value_104 = _roots.keep(value_103)
                                    if math.isnan(value_104):
                                        value_104 = 0
                                    elif math.isinf(value_104):
                                        value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                    else:
                                        value_104 = int(value_104)
                                    value_105 = int(value_104) & ((1 << 64) - 1)
                                    if value_105 < 0 or value_105 >= len(value_102.cells):
                                        raise PortableFault(1, None)
                                    value_106 = value_102.cells[value_105].get()
                                    value_107 = _Cell(value_106)
                                    _roots.operands[-1].append(value_107)
                                    value_108 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_98, value_107)
                                    _roots.operands[-1].append(value_108)
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.get()
                                    _roots.operands[-1].append(value_109)
                                    value_96 = value_109
                                except PortableFault as value_110:
                                    value_95 = value_110
                                    value_96 = None
                                value_111 = _roots.keep(-(1.0))
                                if value_95 is not None:
                                    raise value_95
                                value_96._cell(5).value = value_111
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_112 = local_t2p_l3910_2e4c3c1aa8_62
                                value_113 = value_112 + 1.0
                                local_t2p_l3910_2e4c3c1aa8_62 = value_113
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_114 = _Vector([], 0)
                        local_t2p_l3911_20bfdce5d1_114 = _roots.bind(_Cell(value_114))
                    finally:
                        _roots.heap.poll()
                    value_116 = _roots.keep(local_t2p_l3911_20bfdce5d1_114)
                    value_117 = _roots.keep(value_116)
                local_t2p_l3912_86faad46af_117 = _roots.bind(_Cell(value_117))
            with _roots.heap.statement_context:
                value_119 = local_t2p_l3908_6be419af5f_2.get()
                value_120 = value_119 != ""
                if value_120:
                    with _roots.heap.statement_context:
                        value_121 = local_t2p_l3906_1172a91ae2_0.get()
                        _roots.operands[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _roots.operands[-1].append(value_122)
                        value_123 = local_t2p_l3908_6be419af5f_2.get()
                        value_124 = _Cell(value_123)
                        _roots.operands[-1].append(value_124)
                        value_125 = fn_t2p_rt_dom_tree_ts_jsDomCreateText_1229__09f5de320f(state, value_122, value_124)
                        local_t2p_l3913_4074147eed_125 = value_125
                    with _roots.heap.statement_context:
                        value_127 = _roots.keep(None)
                        try:
                            value_129 = local_t2p_l3906_1172a91ae2_0.get()
                            _roots.operands[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _roots.operands[-1].append(value_130)
                            value_131 = local_t2p_l3913_4074147eed_125
                            value_132 = _Cell(value_131)
                            _roots.operands[-1].append(value_132)
                            value_133 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_130, value_132)
                            _roots.operands[-1].append(value_133)
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133.get()
                            _roots.operands[-1].append(value_134)
                            value_128 = value_134
                        except PortableFault as value_135:
                            value_127 = value_135
                            value_128 = None
                        value_136 = local_t2p_l3907_0850f2baa0_1.get()
                        if value_127 is not None:
                            raise value_127
                        value_128._cell(5).value = value_136
                    with _roots.heap.statement_context:
                        value_137 = local_t2p_l3912_86faad46af_117.get()
                        _roots.operands[-1].append(value_137)
                        if value_137 is None:
                            raise PortableFault(1, None)
                        value_138 = value_137.get()
                        _roots.operands[-1].append(value_138)
                        value_139 = local_t2p_l3913_4074147eed_125
                        value_140 = _roots.keep(value_138.capacity)
                        try:
                            value_138.cells.append(_Cell(value_139))
                            value_141 = _roots.keep(len(value_138.cells))
                            value_138.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                            if value_138.capacity != value_140:
                                value_138.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
            try:
                value_142 = None
                try:
                    value_144 = local_t2p_l3909_e2848e50b3_8.get()
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144.get()
                    value_143 = value_145
                except PortableFault as value_146:
                    value_142 = value_146
                    value_143 = None
                value_147 = local_t2p_l3912_86faad46af_117.get()
                if value_142 is not None:
                    raise value_142
                value_143._cell(6).value = value_147
            finally:
                _roots.heap.poll()
            try:
                value_148 = None
                try:
                    value_150 = local_t2p_l3906_1172a91ae2_0.get()
                    if value_150 is None:
                        raise PortableFault(1, None)
                    value_151 = value_150.get()
                    value_149 = value_151
                except PortableFault as value_152:
                    value_148 = value_152
                    value_149 = None
                value_153 = local_t2p_l3906_1172a91ae2_0.get()
                if value_153 is None:
                    raise PortableFault(1, None)
                value_154 = value_153.get()
                value_155 = (value_154._fields[4].get() if value_154._addressed & (1 << 4) else value_154._fields[4])
                value_156 = value_155 + 1.0
                if value_148 is not None:
                    raise value_148
                value_149._cell(4).value = value_156
            finally:
                _roots.heap.poll()
            try:
                value_157 = None
                try:
                    value_159 = local_t2p_l3906_1172a91ae2_0.get()
                    if value_159 is None:
                        raise PortableFault(1, None)
                    value_160 = value_159.get()
                    value_158 = value_160
                except PortableFault as value_161:
                    value_157 = value_161
                    value_158 = None
                value_162 = local_t2p_l3906_1172a91ae2_0.get()
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                value_164 = (value_163._fields[3].get() if value_163._addressed & (1 << 3) else value_163._fields[3])
                value_165 = value_164 + 1.0
                if value_157 is not None:
                    raise value_157
                value_158._cell(3).value = value_165
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_245_90da31a512 = False
def fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_245_90da31a512(state, local_t2p_l3914_bae625b1bc_0, local_t2p_l3915_bdf819814d_1, local_t2p_l3916_7db7851cf3_2) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_245_90da31a512"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_245_90da31a512, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_245_90da31a512:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_245_90da31a512 = True
    with state._heap.frame(state, (local_t2p_l3914_bae625b1bc_0, local_t2p_l3915_bdf819814d_1, local_t2p_l3916_7db7851cf3_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l3914_bae625b1bc_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l3915_bdf819814d_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l3917_4b74573181_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l3917_4b74573181_8.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = value_12 == "#text"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l3917_4b74573181_8.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                    value_18 = value_17 == "#comment"
                    value_14 = value_18
                if value_14:
                    try:
                        value_19 = None
                        try:
                            value_21 = local_t2p_l3917_4b74573181_8.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_20 = value_22
                        except PortableFault as value_23:
                            value_19 = value_23
                            value_20 = None
                        value_24 = local_t2p_l3916_7db7851cf3_2.get()
                        if value_19 is not None:
                            raise value_19
                        value_20._cell(4).value = value_24
                    finally:
                        _roots.heap.poll()
                    try:
                        value_25 = None
                        try:
                            value_27 = local_t2p_l3914_bae625b1bc_0.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_26 = value_28
                        except PortableFault as value_29:
                            value_25 = value_29
                            value_26 = None
                        value_30 = local_t2p_l3914_bae625b1bc_0.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                        value_33 = value_32 + 1.0
                        if value_25 is not None:
                            raise value_25
                        value_26._cell(4).value = value_33
                    finally:
                        _roots.heap.poll()
                    try:
                        value_34 = None
                        try:
                            value_36 = local_t2p_l3914_bae625b1bc_0.get()
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_35 = value_37
                        except PortableFault as value_38:
                            value_34 = value_38
                            value_35 = None
                        value_39 = local_t2p_l3914_bae625b1bc_0.get()
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                        value_42 = value_41 + 1.0
                        if value_34 is not None:
                            raise value_34
                        value_35._cell(3).value = value_42
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_tree_ts_position_2696____b1e6ba22c1(state, local_t2p_l3918_19034430cf_0, local_t2p_l3919_3be00460d1_1) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_position_2696____b1e6ba22c1"
    with state._heap.frame(state, (local_t2p_l3918_19034430cf_0, local_t2p_l3919_3be00460d1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3920_6a8fe6e781_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l3920_6a8fe6e781_2
                            value_5 = local_t2p_l3918_19034430cf_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            _roots.heap.poll()
                        if not value_11:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l3918_19034430cf_0.get()
                                _roots.operands[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = local_t2p_l3920_6a8fe6e781_2
                                value_15 = _roots.keep(value_14)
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
                                value_18 = local_t2p_l3919_3be00460d1_1.get()
                                value_19 = value_17 == value_18
                                if value_19:
                                    try:
                                        value_20 = local_t2p_l3920_6a8fe6e781_2
                                        return value_20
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
                                value_21 = local_t2p_l3920_6a8fe6e781_2
                                value_22 = value_21 + 1.0
                                local_t2p_l3920_6a8fe6e781_2 = value_22
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_23 = -(1.0)
                return value_23
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_tree_ts_detach_2831____d21d720948 = False
def fn_t2p_rt_dom_tree_ts_detach_2831____d21d720948(state, local_t2p_l3921_6d73e42237_0, local_t2p_l3922_792b88b390_1) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_detach_2831____d21d720948"
    global _linked_fn_t2p_rt_dom_tree_ts_detach_2831____d21d720948, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_detach_2831____d21d720948:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_detach_2831____d21d720948 = True
    with state._heap.frame(state, (local_t2p_l3921_6d73e42237_0, local_t2p_l3922_792b88b390_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l3921_6d73e42237_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l3922_792b88b390_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l3923_2cd0086d05_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l3923_2cd0086d05_7.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = value_11 < 0.0
                if value_12:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l3921_6d73e42237_0.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l3922_792b88b390_1.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_17 = value_15.invoke(value_16)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l3923_2cd0086d05_7.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                value_21 = value_20 < 0.0
                if value_21:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l3921_6d73e42237_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l3923_2cd0086d05_7.get()
                _roots.operands[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _roots.operands[-1].append(value_25)
                value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_23, value_27)
                _roots.operands[-1].append(value_28)
                local_t2p_l3924_56a3c0dc2f_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l3925_0268c070cf_30 = _roots.bind(_Cell(value_30))
                    finally:
                        _roots.heap.poll()
                    value_32 = _roots.keep(local_t2p_l3925_0268c070cf_30)
                    value_33 = _roots.keep(value_32)
                local_t2p_l3926_00f29244ab_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3927_6869456310_34 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_36 = local_t2p_l3927_6869456310_34
                            value_37 = local_t2p_l3924_56a3c0dc2f_28.get()
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            value_41 = len(value_40.cells)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            value_43 = float(value_42)
                            value_44 = value_36 < value_43
                            value_45 = value_44
                        finally:
                            _roots.heap.poll()
                        if not value_45:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_46 = local_t2p_l3924_56a3c0dc2f_28.get()
                                _roots.operands[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _roots.operands[-1].append(value_47)
                                value_48 = (value_47._fields[6].get() if value_47._addressed & (1 << 6) else value_47._fields[6])
                                _roots.operands[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _roots.operands[-1].append(value_49)
                                value_50 = local_t2p_l3927_6869456310_34
                                value_51 = _roots.keep(value_50)
                                if math.isnan(value_51):
                                    value_51 = 0
                                elif math.isinf(value_51):
                                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                else:
                                    value_51 = int(value_51)
                                value_52 = int(value_51) & ((1 << 64) - 1)
                                if value_52 < 0 or value_52 >= len(value_49.cells):
                                    raise PortableFault(1, None)
                                value_53 = value_49.cells[value_52].get()
                                value_54 = local_t2p_l3922_792b88b390_1.get()
                                value_55 = value_53 != value_54
                                if value_55:
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l3926_00f29244ab_33.get()
                                        _roots.operands[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _roots.operands[-1].append(value_57)
                                        value_58 = local_t2p_l3924_56a3c0dc2f_28.get()
                                        _roots.operands[-1].append(value_58)
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        _roots.operands[-1].append(value_59)
                                        value_60 = (value_59._fields[6].get() if value_59._addressed & (1 << 6) else value_59._fields[6])
                                        _roots.operands[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _roots.operands[-1].append(value_61)
                                        value_62 = local_t2p_l3927_6869456310_34
                                        value_63 = _roots.keep(value_62)
                                        if math.isnan(value_63):
                                            value_63 = 0
                                        elif math.isinf(value_63):
                                            value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                        else:
                                            value_63 = int(value_63)
                                        value_64 = int(value_63) & ((1 << 64) - 1)
                                        if value_64 < 0 or value_64 >= len(value_61.cells):
                                            raise PortableFault(1, None)
                                        value_65 = value_61.cells[value_64].get()
                                        value_66 = _roots.keep(value_57.capacity)
                                        try:
                                            value_57.cells.append(_Cell(value_65))
                                            value_67 = _roots.keep(len(value_57.cells))
                                            value_57.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
                                            if value_57.capacity != value_66:
                                                value_57.owner = object()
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
                                value_68 = local_t2p_l3927_6869456310_34
                                value_69 = value_68 + 1.0
                                local_t2p_l3927_6869456310_34 = value_69
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_70 = None
                try:
                    value_72 = local_t2p_l3921_6d73e42237_0.get()
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72.get()
                    value_71 = value_73
                except PortableFault as value_74:
                    value_70 = value_74
                    value_71 = None
                value_75 = local_t2p_l3921_6d73e42237_0.get()
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                value_77 = (value_76._fields[4].get() if value_76._addressed & (1 << 4) else value_76._fields[4])
                value_78 = value_77 + 1.0
                if value_70 is not None:
                    raise value_70
                value_71._cell(4).value = value_78
            finally:
                _roots.heap.poll()
            try:
                value_79 = None
                try:
                    value_81 = local_t2p_l3924_56a3c0dc2f_28.get()
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81.get()
                    value_80 = value_82
                except PortableFault as value_83:
                    value_79 = value_83
                    value_80 = None
                value_84 = local_t2p_l3926_00f29244ab_33.get()
                if value_79 is not None:
                    raise value_79
                value_80._cell(6).value = value_84
            finally:
                _roots.heap.poll()
            try:
                value_85 = None
                try:
                    value_87 = local_t2p_l3923_2cd0086d05_7.get()
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    value_86 = value_88
                except PortableFault as value_89:
                    value_85 = value_89
                    value_86 = None
                value_90 = -(1.0)
                if value_85 is not None:
                    raise value_85
                value_86._cell(5).value = value_90
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_tree_ts_ancestor_3249____bf0ca86afa = False
def fn_t2p_rt_dom_tree_ts_ancestor_3249____bf0ca86afa(state, local_t2p_l3928_f2c62d2414_0, local_t2p_l3929_6d9f9ca0a4_1, local_t2p_l3930_34f29d16fc_2) -> bool:
    "Generated function: fn_t2p_rt_dom_tree_ts_ancestor_3249____bf0ca86afa"
    global _linked_fn_t2p_rt_dom_tree_ts_ancestor_3249____bf0ca86afa, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_ancestor_3249____bf0ca86afa:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_ancestor_3249____bf0ca86afa = True
    with state._heap.frame(state, (local_t2p_l3928_f2c62d2414_0, local_t2p_l3929_6d9f9ca0a4_1, local_t2p_l3930_34f29d16fc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_4 = local_t2p_l3930_34f29d16fc_2.get()
                        value_5 = value_4 >= 0.0
                        value_6 = value_5
                    finally:
                        _roots.heap.poll()
                    if not value_6:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_7 = local_t2p_l3930_34f29d16fc_2.get()
                                value_8 = local_t2p_l3929_6d9f9ca0a4_1.get()
                                value_9 = value_7 == value_8
                                if value_9:
                                    try:
                                        return True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_10 = local_t2p_l3928_f2c62d2414_0.get()
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _roots.operands[-1].append(value_11)
                                value_12 = local_t2p_l3930_34f29d16fc_2.get()
                                value_13 = _Cell(value_12)
                                _roots.operands[-1].append(value_13)
                                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_11, value_13)
                                _roots.operands[-1].append(value_14)
                                local_t2p_l3931_2e3a9d03d5_14 = _roots.bind(_Cell(value_14))
                            with _roots.heap.statement_context:
                                value_16 = local_t2p_l3931_2e3a9d03d5_14.get()
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                                value_19 = value_18 >= 0.0
                                if value_19:
                                    try:
                                        value_20 = local_t2p_l3931_2e3a9d03d5_14.get()
                                        if value_20 is None:
                                            raise PortableFault(1, None)
                                        value_21 = value_20.get()
                                        value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                                        local_t2p_l3930_34f29d16fc_2.value = value_22
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    try:
                                        value_23 = -(1.0)
                                        local_t2p_l3932_31638d19f0_23 = value_23
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        def value_25():
                                            nonlocal local_t2p_l3932_31638d19f0_23
                                            try:
                                                local_t2p_l3933_d7cd87e460_25 = 0.0
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_27 = local_t2p_l3933_d7cd87e460_25
                                                        value_28 = local_t2p_l3928_f2c62d2414_0.get()
                                                        if value_28 is None:
                                                            raise PortableFault(1, None)
                                                        value_29 = value_28.get()
                                                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                                        if value_30 is None:
                                                            raise PortableFault(1, None)
                                                        value_31 = value_30.get()
                                                        value_32 = len(value_31.cells)
                                                        value_33 = int(value_32) & ((1 << 64) - 1)
                                                        value_34 = float(value_33)
                                                        value_35 = value_27 < value_34
                                                        value_36 = value_35
                                                    finally:
                                                        _roots.heap.poll()
                                                    if not value_36:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_37 = local_t2p_l3928_f2c62d2414_0.get()
                                                            _roots.operands[-1].append(value_37)
                                                            if value_37 is None:
                                                                raise PortableFault(1, None)
                                                            value_38 = value_37.get()
                                                            _roots.operands[-1].append(value_38)
                                                            value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                                            _roots.operands[-1].append(value_39)
                                                            if value_39 is None:
                                                                raise PortableFault(1, None)
                                                            value_40 = value_39.get()
                                                            _roots.operands[-1].append(value_40)
                                                            value_41 = local_t2p_l3933_d7cd87e460_25
                                                            value_42 = _roots.keep(value_41)
                                                            if math.isnan(value_42):
                                                                value_42 = 0
                                                            elif math.isinf(value_42):
                                                                value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                                            else:
                                                                value_42 = int(value_42)
                                                            value_43 = int(value_42) & ((1 << 64) - 1)
                                                            if value_43 < 0 or value_43 >= len(value_40.cells):
                                                                raise PortableFault(1, None)
                                                            value_44 = value_40.cells[value_43].get()
                                                            _roots.operands[-1].append(value_44)
                                                            if value_44 is None:
                                                                raise PortableFault(1, None)
                                                            value_45 = value_44.get()
                                                            _roots.operands[-1].append(value_45)
                                                            value_46 = (value_45._fields[9].get() if value_45._addressed & (1 << 9) else value_45._fields[9])
                                                            value_47 = local_t2p_l3930_34f29d16fc_2.get()
                                                            value_48 = value_46 == value_47
                                                            if value_48:
                                                                try:
                                                                    value_49 = local_t2p_l3933_d7cd87e460_25
                                                                    local_t2p_l3932_31638d19f0_23 = value_49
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
                                                            value_50 = local_t2p_l3933_d7cd87e460_25
                                                            value_51 = value_50 + 1.0
                                                            local_t2p_l3933_d7cd87e460_25 = value_51
                                                        finally:
                                                            _roots.heap.poll()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_25()
                                    try:
                                        value_52 = local_t2p_l3932_31638d19f0_23
                                        local_t2p_l3930_34f29d16fc_2.value = value_52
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
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_379_0f90c7025b = False
def fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_379_0f90c7025b(state, local_t2p_l3934_bd57e07bac_0, local_t2p_l3935_7af8072874_1, local_t2p_l3936_d6ed3ddf58_2, local_t2p_l3937_fe74bdac1e_3) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_379_0f90c7025b"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_379_0f90c7025b, unit_73e301235121, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_379_0f90c7025b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_379_0f90c7025b = True
    with state._heap.frame(state, (local_t2p_l3934_bd57e07bac_0, local_t2p_l3935_7af8072874_1, local_t2p_l3936_d6ed3ddf58_2, local_t2p_l3937_fe74bdac1e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l3934_bd57e07bac_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l3935_7af8072874_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l3938_9577e71c25_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l3934_bd57e07bac_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l3936_d6ed3ddf58_2.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_12, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l3939_2bcc3ee631_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l3938_9577e71c25_9.get()
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = value_19 == "#document"
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("t2p: Document child cardinality and adoption need a separate insertion protocol")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                        _roots.operands[-1].append(value_22)
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l3938_9577e71c25_9.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                value_26 = value_25 == ""
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l3938_9577e71c25_9.get()
                    _roots.operands[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                    value_31 = value_30 != "#document-fragment"
                    value_27 = value_31
                if value_27:
                    try:
                        return "HierarchyRequestError"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l3934_bd57e07bac_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l3936_d6ed3ddf58_2.get()
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l3935_7af8072874_1.get()
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = fn_t2p_rt_dom_tree_ts_ancestor_3249____bf0ca86afa(state, value_33, value_35, value_37)
                if value_38:
                    try:
                        return "HierarchyRequestError"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = local_t2p_l3937_fe74bdac1e_3.get()
                value_40 = value_39 >= 0.0
                value_41 = value_40
                if value_40:
                    value_42 = local_t2p_l3938_9577e71c25_9.get()
                    _roots.operands[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _roots.operands[-1].append(value_43)
                    value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
                    _roots.operands[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = local_t2p_l3937_fe74bdac1e_3.get()
                    value_47 = _Cell(value_46)
                    _roots.operands[-1].append(value_47)
                    value_48 = fn_t2p_rt_dom_tree_ts_position_2696____b1e6ba22c1(state, value_45, value_47)
                    value_49 = value_48 < 0.0
                    value_41 = value_49
                if value_41:
                    try:
                        return "NotFoundError"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = local_t2p_l3939_2bcc3ee631_15.get()
                _roots.operands[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _roots.operands[-1].append(value_51)
                value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                value_53 = value_52 == ""
                value_54 = value_53
                if value_53:
                    value_55 = local_t2p_l3939_2bcc3ee631_15.get()
                    _roots.operands[-1].append(value_55)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _roots.operands[-1].append(value_56)
                    value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                    value_58 = value_57 != "#text"
                    value_54 = value_58
                value_59 = value_54
                if value_54:
                    value_60 = local_t2p_l3939_2bcc3ee631_15.get()
                    _roots.operands[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _roots.operands[-1].append(value_61)
                    value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                    value_63 = value_62 != "#comment"
                    value_59 = value_63
                value_64 = value_59
                if value_59:
                    value_65 = local_t2p_l3939_2bcc3ee631_15.get()
                    _roots.operands[-1].append(value_65)
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    _roots.operands[-1].append(value_66)
                    value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                    value_68 = value_67 != "#document-fragment"
                    value_64 = value_68
                if value_64:
                    try:
                        return "HierarchyRequestError"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_69 = local_t2p_l3937_fe74bdac1e_3.get()
                local_t2p_l3940_4743ed4159_69 = value_69
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_71 = local_t2p_l3940_4743ed4159_69
                value_72 = local_t2p_l3936_d6ed3ddf58_2.get()
                value_73 = value_71 == value_72
                if value_73:
                    with _roots.heap.statement_context:
                        value_74 = local_t2p_l3938_9577e71c25_9.get()
                        _roots.operands[-1].append(value_74)
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74.get()
                        _roots.operands[-1].append(value_75)
                        value_76 = (value_75._fields[6].get() if value_75._addressed & (1 << 6) else value_75._fields[6])
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _roots.operands[-1].append(value_77)
                        value_78 = local_t2p_l3936_d6ed3ddf58_2.get()
                        value_79 = _Cell(value_78)
                        _roots.operands[-1].append(value_79)
                        value_80 = fn_t2p_rt_dom_tree_ts_position_2696____b1e6ba22c1(state, value_77, value_79)
                        local_t2p_l3941_9c61daa0e8_80 = value_80
                    with _roots.heap.statement_context:
                        value_82 = local_t2p_l3941_9c61daa0e8_80
                        value_83 = value_82 + 1.0
                        value_84 = local_t2p_l3938_9577e71c25_9.get()
                        _roots.operands[-1].append(value_84)
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84.get()
                        _roots.operands[-1].append(value_85)
                        value_86 = (value_85._fields[6].get() if value_85._addressed & (1 << 6) else value_85._fields[6])
                        _roots.operands[-1].append(value_86)
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86.get()
                        _roots.operands[-1].append(value_87)
                        value_88 = _roots.keep(len(value_87.cells))
                        value_89 = int(value_88) & ((1 << 64) - 1)
                        value_90 = float(value_89)
                        value_91 = value_83 < value_90
                        if value_91:
                            value_93 = local_t2p_l3938_9577e71c25_9.get()
                            _roots.operands[-1].append(value_93)
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            _roots.operands[-1].append(value_94)
                            value_95 = (value_94._fields[6].get() if value_94._addressed & (1 << 6) else value_94._fields[6])
                            _roots.operands[-1].append(value_95)
                            if value_95 is None:
                                raise PortableFault(1, None)
                            value_96 = value_95.get()
                            _roots.operands[-1].append(value_96)
                            value_97 = local_t2p_l3941_9c61daa0e8_80
                            value_98 = value_97 + 1.0
                            value_99 = _roots.keep(value_98)
                            if math.isnan(value_99):
                                value_99 = 0
                            elif math.isinf(value_99):
                                value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                            else:
                                value_99 = int(value_99)
                            value_100 = int(value_99) & ((1 << 64) - 1)
                            if value_100 < 0 or value_100 >= len(value_96.cells):
                                raise PortableFault(1, None)
                            value_101 = value_96.cells[value_100].get()
                            value_92 = value_101
                        else:
                            value_102 = _roots.keep(-(1.0))
                            value_92 = value_102
                        local_t2p_l3940_4743ed4159_69 = value_92
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_103 = _Vector([], 0)
                        local_t2p_l3942_a073ea74bb_103 = _roots.bind(_Cell(value_103))
                    finally:
                        _roots.heap.poll()
                    value_105 = _roots.keep(local_t2p_l3942_a073ea74bb_103)
                    value_106 = _roots.keep(value_105)
                local_t2p_l3943_9436ea6243_106 = _roots.bind(_Cell(value_106))
            with _roots.heap.statement_context:
                value_108 = local_t2p_l3939_2bcc3ee631_15.get()
                _roots.operands[-1].append(value_108)
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108.get()
                _roots.operands[-1].append(value_109)
                value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                value_111 = value_110 == "#document-fragment"
                if value_111:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l3944_24e588108a_111 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_113 = local_t2p_l3944_24e588108a_111
                                    value_114 = local_t2p_l3939_2bcc3ee631_15.get()
                                    if value_114 is None:
                                        raise PortableFault(1, None)
                                    value_115 = value_114.get()
                                    value_116 = (value_115._fields[6].get() if value_115._addressed & (1 << 6) else value_115._fields[6])
                                    if value_116 is None:
                                        raise PortableFault(1, None)
                                    value_117 = value_116.get()
                                    value_118 = len(value_117.cells)
                                    value_119 = int(value_118) & ((1 << 64) - 1)
                                    value_120 = float(value_119)
                                    value_121 = value_113 < value_120
                                    value_122 = value_121
                                finally:
                                    _roots.heap.poll()
                                if not value_122:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_123 = local_t2p_l3943_9436ea6243_106.get()
                                        _roots.operands[-1].append(value_123)
                                        if value_123 is None:
                                            raise PortableFault(1, None)
                                        value_124 = value_123.get()
                                        _roots.operands[-1].append(value_124)
                                        value_125 = local_t2p_l3939_2bcc3ee631_15.get()
                                        _roots.operands[-1].append(value_125)
                                        if value_125 is None:
                                            raise PortableFault(1, None)
                                        value_126 = value_125.get()
                                        _roots.operands[-1].append(value_126)
                                        value_127 = (value_126._fields[6].get() if value_126._addressed & (1 << 6) else value_126._fields[6])
                                        _roots.operands[-1].append(value_127)
                                        if value_127 is None:
                                            raise PortableFault(1, None)
                                        value_128 = value_127.get()
                                        _roots.operands[-1].append(value_128)
                                        value_129 = local_t2p_l3944_24e588108a_111
                                        value_130 = _roots.keep(value_129)
                                        if math.isnan(value_130):
                                            value_130 = 0
                                        elif math.isinf(value_130):
                                            value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                        else:
                                            value_130 = int(value_130)
                                        value_131 = int(value_130) & ((1 << 64) - 1)
                                        if value_131 < 0 or value_131 >= len(value_128.cells):
                                            raise PortableFault(1, None)
                                        value_132 = value_128.cells[value_131].get()
                                        value_133 = _roots.keep(value_124.capacity)
                                        try:
                                            value_124.cells.append(_Cell(value_132))
                                            value_134 = _roots.keep(len(value_124.cells))
                                            value_124.capacity = value_133 if value_134 <= value_133 else max(value_134, max(1, value_133 * 2))
                                            if value_124.capacity != value_133:
                                                value_124.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_135 = local_t2p_l3944_24e588108a_111
                                        value_136 = value_135 + 1.0
                                        local_t2p_l3944_24e588108a_111 = value_136
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    with _roots.heap.statement_context:
                        value_137 = local_t2p_l3943_9436ea6243_106.get()
                        _roots.operands[-1].append(value_137)
                        if value_137 is None:
                            raise PortableFault(1, None)
                        value_138 = value_137.get()
                        _roots.operands[-1].append(value_138)
                        value_139 = local_t2p_l3936_d6ed3ddf58_2.get()
                        value_140 = _roots.keep(value_138.capacity)
                        try:
                            value_138.cells.append(_Cell(value_139))
                            value_141 = _roots.keep(len(value_138.cells))
                            value_138.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                            if value_138.capacity != value_140:
                                value_138.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3945_ac5a2f3ef6_141 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_143 = local_t2p_l3945_ac5a2f3ef6_141
                            value_144 = local_t2p_l3943_9436ea6243_106.get()
                            if value_144 is None:
                                raise PortableFault(1, None)
                            value_145 = value_144.get()
                            value_146 = len(value_145.cells)
                            value_147 = int(value_146) & ((1 << 64) - 1)
                            value_148 = float(value_147)
                            value_149 = value_143 < value_148
                            value_150 = value_149
                        finally:
                            _roots.heap.poll()
                        if not value_150:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_151 = local_t2p_l3934_bd57e07bac_0.get()
                                _roots.operands[-1].append(value_151)
                                value_152 = _Cell(value_151)
                                _roots.operands[-1].append(value_152)
                                value_153 = local_t2p_l3943_9436ea6243_106.get()
                                _roots.operands[-1].append(value_153)
                                if value_153 is None:
                                    raise PortableFault(1, None)
                                value_154 = value_153.get()
                                _roots.operands[-1].append(value_154)
                                value_155 = local_t2p_l3945_ac5a2f3ef6_141
                                value_156 = _roots.keep(value_155)
                                if math.isnan(value_156):
                                    value_156 = 0
                                elif math.isinf(value_156):
                                    value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                                else:
                                    value_156 = int(value_156)
                                value_157 = int(value_156) & ((1 << 64) - 1)
                                if value_157 < 0 or value_157 >= len(value_154.cells):
                                    raise PortableFault(1, None)
                                value_158 = value_154.cells[value_157].get()
                                value_159 = _Cell(value_158)
                                _roots.operands[-1].append(value_159)
                                value_160 = fn_t2p_rt_dom_tree_ts_detach_2831____d21d720948(state, value_152, value_159)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_161 = local_t2p_l3945_ac5a2f3ef6_141
                                value_162 = value_161 + 1.0
                                local_t2p_l3945_ac5a2f3ef6_141 = value_162
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_163 = _Vector([], 0)
                        local_t2p_l3946_93fa35773b_163 = _roots.bind(_Cell(value_163))
                    finally:
                        _roots.heap.poll()
                    value_165 = _roots.keep(local_t2p_l3946_93fa35773b_163)
                    value_166 = _roots.keep(value_165)
                local_t2p_l3947_3bdba7f0fb_166 = _roots.bind(_Cell(value_166))
            try:
                local_t2p_l3948_6ebfd61db1_167 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3949_d2d2cf3860_168 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_170 = local_t2p_l3949_d2d2cf3860_168
                            value_171 = local_t2p_l3938_9577e71c25_9.get()
                            if value_171 is None:
                                raise PortableFault(1, None)
                            value_172 = value_171.get()
                            value_173 = (value_172._fields[6].get() if value_172._addressed & (1 << 6) else value_172._fields[6])
                            if value_173 is None:
                                raise PortableFault(1, None)
                            value_174 = value_173.get()
                            value_175 = len(value_174.cells)
                            value_176 = int(value_175) & ((1 << 64) - 1)
                            value_177 = float(value_176)
                            value_178 = value_170 < value_177
                            value_179 = value_178
                        finally:
                            _roots.heap.poll()
                        if not value_179:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_180 = local_t2p_l3938_9577e71c25_9.get()
                                _roots.operands[-1].append(value_180)
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180.get()
                                _roots.operands[-1].append(value_181)
                                value_182 = (value_181._fields[6].get() if value_181._addressed & (1 << 6) else value_181._fields[6])
                                _roots.operands[-1].append(value_182)
                                if value_182 is None:
                                    raise PortableFault(1, None)
                                value_183 = value_182.get()
                                _roots.operands[-1].append(value_183)
                                value_184 = local_t2p_l3949_d2d2cf3860_168
                                value_185 = _roots.keep(value_184)
                                if math.isnan(value_185):
                                    value_185 = 0
                                elif math.isinf(value_185):
                                    value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                                else:
                                    value_185 = int(value_185)
                                value_186 = int(value_185) & ((1 << 64) - 1)
                                if value_186 < 0 or value_186 >= len(value_183.cells):
                                    raise PortableFault(1, None)
                                value_187 = value_183.cells[value_186].get()
                                value_188 = local_t2p_l3940_4743ed4159_69
                                value_189 = value_187 == value_188
                                if value_189:
                                    with _roots.heap.statement_context:
                                        def value_190():
                                            nonlocal local_t2p_l3940_4743ed4159_69, local_t2p_l3948_6ebfd61db1_167, local_t2p_l3949_d2d2cf3860_168
                                            try:
                                                local_t2p_l3950_97c0fce270_190 = 0.0
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_192 = local_t2p_l3950_97c0fce270_190
                                                        value_193 = local_t2p_l3943_9436ea6243_106.get()
                                                        if value_193 is None:
                                                            raise PortableFault(1, None)
                                                        value_194 = value_193.get()
                                                        value_195 = len(value_194.cells)
                                                        value_196 = int(value_195) & ((1 << 64) - 1)
                                                        value_197 = float(value_196)
                                                        value_198 = value_192 < value_197
                                                        value_199 = value_198
                                                    finally:
                                                        _roots.heap.poll()
                                                    if not value_199:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_200 = local_t2p_l3947_3bdba7f0fb_166.get()
                                                            _roots.operands[-1].append(value_200)
                                                            if value_200 is None:
                                                                raise PortableFault(1, None)
                                                            value_201 = value_200.get()
                                                            _roots.operands[-1].append(value_201)
                                                            value_202 = local_t2p_l3943_9436ea6243_106.get()
                                                            _roots.operands[-1].append(value_202)
                                                            if value_202 is None:
                                                                raise PortableFault(1, None)
                                                            value_203 = value_202.get()
                                                            _roots.operands[-1].append(value_203)
                                                            value_204 = local_t2p_l3950_97c0fce270_190
                                                            value_205 = _roots.keep(value_204)
                                                            if math.isnan(value_205):
                                                                value_205 = 0
                                                            elif math.isinf(value_205):
                                                                value_205 = ((1 << 64) - 1) if value_205 > 0 else 0
                                                            else:
                                                                value_205 = int(value_205)
                                                            value_206 = int(value_205) & ((1 << 64) - 1)
                                                            if value_206 < 0 or value_206 >= len(value_203.cells):
                                                                raise PortableFault(1, None)
                                                            value_207 = value_203.cells[value_206].get()
                                                            value_208 = _roots.keep(value_201.capacity)
                                                            try:
                                                                value_201.cells.append(_Cell(value_207))
                                                                value_209 = _roots.keep(len(value_201.cells))
                                                                value_201.capacity = value_208 if value_209 <= value_208 else max(value_209, max(1, value_208 * 2))
                                                                if value_201.capacity != value_208:
                                                                    value_201.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_210 = local_t2p_l3950_97c0fce270_190
                                                            value_211 = value_210 + 1.0
                                                            local_t2p_l3950_97c0fce270_190 = value_211
                                                        finally:
                                                            _roots.heap.poll()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_190()
                                    try:
                                        local_t2p_l3948_6ebfd61db1_167 = True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_212 = local_t2p_l3947_3bdba7f0fb_166.get()
                                _roots.operands[-1].append(value_212)
                                if value_212 is None:
                                    raise PortableFault(1, None)
                                value_213 = value_212.get()
                                _roots.operands[-1].append(value_213)
                                value_214 = local_t2p_l3938_9577e71c25_9.get()
                                _roots.operands[-1].append(value_214)
                                if value_214 is None:
                                    raise PortableFault(1, None)
                                value_215 = value_214.get()
                                _roots.operands[-1].append(value_215)
                                value_216 = (value_215._fields[6].get() if value_215._addressed & (1 << 6) else value_215._fields[6])
                                _roots.operands[-1].append(value_216)
                                if value_216 is None:
                                    raise PortableFault(1, None)
                                value_217 = value_216.get()
                                _roots.operands[-1].append(value_217)
                                value_218 = local_t2p_l3949_d2d2cf3860_168
                                value_219 = _roots.keep(value_218)
                                if math.isnan(value_219):
                                    value_219 = 0
                                elif math.isinf(value_219):
                                    value_219 = ((1 << 64) - 1) if value_219 > 0 else 0
                                else:
                                    value_219 = int(value_219)
                                value_220 = int(value_219) & ((1 << 64) - 1)
                                if value_220 < 0 or value_220 >= len(value_217.cells):
                                    raise PortableFault(1, None)
                                value_221 = value_217.cells[value_220].get()
                                value_222 = _roots.keep(value_213.capacity)
                                try:
                                    value_213.cells.append(_Cell(value_221))
                                    value_223 = _roots.keep(len(value_213.cells))
                                    value_213.capacity = value_222 if value_223 <= value_222 else max(value_223, max(1, value_222 * 2))
                                    if value_213.capacity != value_222:
                                        value_213.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_224 = local_t2p_l3949_d2d2cf3860_168
                                value_225 = value_224 + 1.0
                                local_t2p_l3949_d2d2cf3860_168 = value_225
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_226 = local_t2p_l3948_6ebfd61db1_167
                value_227 = _roots.keep(not (value_226))
                if value_227:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l3951_5c02dfc732_227 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_229 = local_t2p_l3951_5c02dfc732_227
                                    value_230 = local_t2p_l3943_9436ea6243_106.get()
                                    if value_230 is None:
                                        raise PortableFault(1, None)
                                    value_231 = value_230.get()
                                    value_232 = len(value_231.cells)
                                    value_233 = int(value_232) & ((1 << 64) - 1)
                                    value_234 = float(value_233)
                                    value_235 = value_229 < value_234
                                    value_236 = value_235
                                finally:
                                    _roots.heap.poll()
                                if not value_236:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_237 = local_t2p_l3947_3bdba7f0fb_166.get()
                                        _roots.operands[-1].append(value_237)
                                        if value_237 is None:
                                            raise PortableFault(1, None)
                                        value_238 = value_237.get()
                                        _roots.operands[-1].append(value_238)
                                        value_239 = local_t2p_l3943_9436ea6243_106.get()
                                        _roots.operands[-1].append(value_239)
                                        if value_239 is None:
                                            raise PortableFault(1, None)
                                        value_240 = value_239.get()
                                        _roots.operands[-1].append(value_240)
                                        value_241 = local_t2p_l3951_5c02dfc732_227
                                        value_242 = _roots.keep(value_241)
                                        if math.isnan(value_242):
                                            value_242 = 0
                                        elif math.isinf(value_242):
                                            value_242 = ((1 << 64) - 1) if value_242 > 0 else 0
                                        else:
                                            value_242 = int(value_242)
                                        value_243 = int(value_242) & ((1 << 64) - 1)
                                        if value_243 < 0 or value_243 >= len(value_240.cells):
                                            raise PortableFault(1, None)
                                        value_244 = value_240.cells[value_243].get()
                                        value_245 = _roots.keep(value_238.capacity)
                                        try:
                                            value_238.cells.append(_Cell(value_244))
                                            value_246 = _roots.keep(len(value_238.cells))
                                            value_238.capacity = value_245 if value_246 <= value_245 else max(value_246, max(1, value_245 * 2))
                                            if value_238.capacity != value_245:
                                                value_238.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_247 = local_t2p_l3951_5c02dfc732_227
                                        value_248 = value_247 + 1.0
                                        local_t2p_l3951_5c02dfc732_227 = value_248
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_249 = None
                try:
                    value_251 = local_t2p_l3938_9577e71c25_9.get()
                    if value_251 is None:
                        raise PortableFault(1, None)
                    value_252 = value_251.get()
                    value_250 = value_252
                except PortableFault as value_253:
                    value_249 = value_253
                    value_250 = None
                value_254 = local_t2p_l3947_3bdba7f0fb_166.get()
                if value_249 is not None:
                    raise value_249
                value_250._cell(6).value = value_254
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3952_1bfecdb59d_254 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_256 = local_t2p_l3952_1bfecdb59d_254
                            value_257 = local_t2p_l3943_9436ea6243_106.get()
                            if value_257 is None:
                                raise PortableFault(1, None)
                            value_258 = value_257.get()
                            value_259 = len(value_258.cells)
                            value_260 = int(value_259) & ((1 << 64) - 1)
                            value_261 = float(value_260)
                            value_262 = value_256 < value_261
                            value_263 = value_262
                        finally:
                            _roots.heap.poll()
                        if not value_263:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_264 = _roots.keep(None)
                                try:
                                    value_266 = local_t2p_l3934_bd57e07bac_0.get()
                                    _roots.operands[-1].append(value_266)
                                    value_267 = _Cell(value_266)
                                    _roots.operands[-1].append(value_267)
                                    value_268 = local_t2p_l3943_9436ea6243_106.get()
                                    _roots.operands[-1].append(value_268)
                                    if value_268 is None:
                                        raise PortableFault(1, None)
                                    value_269 = value_268.get()
                                    _roots.operands[-1].append(value_269)
                                    value_270 = local_t2p_l3952_1bfecdb59d_254
                                    value_271 = _roots.keep(value_270)
                                    if math.isnan(value_271):
                                        value_271 = 0
                                    elif math.isinf(value_271):
                                        value_271 = ((1 << 64) - 1) if value_271 > 0 else 0
                                    else:
                                        value_271 = int(value_271)
                                    value_272 = int(value_271) & ((1 << 64) - 1)
                                    if value_272 < 0 or value_272 >= len(value_269.cells):
                                        raise PortableFault(1, None)
                                    value_273 = value_269.cells[value_272].get()
                                    value_274 = _Cell(value_273)
                                    _roots.operands[-1].append(value_274)
                                    value_275 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_267, value_274)
                                    _roots.operands[-1].append(value_275)
                                    if value_275 is None:
                                        raise PortableFault(1, None)
                                    value_276 = value_275.get()
                                    _roots.operands[-1].append(value_276)
                                    value_265 = value_276
                                except PortableFault as value_277:
                                    value_264 = value_277
                                    value_265 = None
                                value_278 = local_t2p_l3935_7af8072874_1.get()
                                if value_264 is not None:
                                    raise value_264
                                value_265._cell(5).value = value_278
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_279 = local_t2p_l3952_1bfecdb59d_254
                                value_280 = value_279 + 1.0
                                local_t2p_l3952_1bfecdb59d_254 = value_280
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_281 = None
                try:
                    value_283 = local_t2p_l3934_bd57e07bac_0.get()
                    if value_283 is None:
                        raise PortableFault(1, None)
                    value_284 = value_283.get()
                    value_282 = value_284
                except PortableFault as value_285:
                    value_281 = value_285
                    value_282 = None
                value_286 = local_t2p_l3934_bd57e07bac_0.get()
                if value_286 is None:
                    raise PortableFault(1, None)
                value_287 = value_286.get()
                value_288 = (value_287._fields[4].get() if value_287._addressed & (1 << 4) else value_287._fields[4])
                value_289 = value_288 + 1.0
                if value_281 is not None:
                    raise value_281
                value_282._cell(4).value = value_289
            finally:
                _roots.heap.poll()
            try:
                value_290 = None
                try:
                    value_292 = local_t2p_l3934_bd57e07bac_0.get()
                    if value_292 is None:
                        raise PortableFault(1, None)
                    value_293 = value_292.get()
                    value_291 = value_293
                except PortableFault as value_294:
                    value_290 = value_294
                    value_291 = None
                value_295 = local_t2p_l3934_bd57e07bac_0.get()
                if value_295 is None:
                    raise PortableFault(1, None)
                value_296 = value_295.get()
                value_297 = (value_296._fields[3].get() if value_296._addressed & (1 << 3) else value_296._fields[3])
                value_298 = value_297 + 1.0
                if value_290 is not None:
                    raise value_290
                value_291._cell(3).value = value_298
            finally:
                _roots.heap.poll()
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_5449_a40b5dd5eb = False
def fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_5449_a40b5dd5eb(state, local_t2p_l3953_56a970fccb_0, local_t2p_l3954_edf888695b_1, local_t2p_l3955_8a8e7a6926_2) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_5449_a40b5dd5eb"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_5449_a40b5dd5eb, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_5449_a40b5dd5eb:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_5449_a40b5dd5eb = True
    with state._heap.frame(state, (local_t2p_l3953_56a970fccb_0, local_t2p_l3954_edf888695b_1, local_t2p_l3955_8a8e7a6926_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l3953_56a970fccb_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l3954_edf888695b_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l3956_267d56f0a1_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l3953_56a970fccb_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l3955_8a8e7a6926_2.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_11, value_13)
                _roots.operands[-1].append(value_14)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l3956_267d56f0a1_8.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l3955_8a8e7a6926_2.get()
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = fn_t2p_rt_dom_tree_ts_position_2696____b1e6ba22c1(state, value_18, value_20)
                value_22 = value_21 < 0.0
                if value_22:
                    try:
                        return "NotFoundError"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l3953_56a970fccb_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l3955_8a8e7a6926_2.get()
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = fn_t2p_rt_dom_tree_ts_detach_2831____d21d720948(state, value_24, value_26)
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l3953_56a970fccb_0.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_29 = value_31
                except PortableFault as value_32:
                    value_28 = value_32
                    value_29 = None
                value_33 = local_t2p_l3953_56a970fccb_0.get()
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
                value_36 = value_35 + 1.0
                if value_28 is not None:
                    raise value_28
                value_29._cell(4).value = value_36
            finally:
                _roots.heap.poll()
            try:
                value_37 = None
                try:
                    value_39 = local_t2p_l3953_56a970fccb_0.get()
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    value_38 = value_40
                except PortableFault as value_41:
                    value_37 = value_41
                    value_38 = None
                value_42 = local_t2p_l3953_56a970fccb_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                value_45 = value_44 + 1.0
                if value_37 is not None:
                    raise value_37
                value_38._cell(3).value = value_45
            finally:
                _roots.heap.poll()
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
