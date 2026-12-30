# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6 = False
def fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, local_t2p_l134_a802cd0be7_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6 = True
    try:
        value_2 = local_t2p_l134_a802cd0be7_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l135_096085a258_6 = value_6
        value_8 = local_t2p_l134_a802cd0be7_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
        value_11 = local_t2p_l135_096085a258_6
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
        value_14 = value_10 != value_13
        if value_14:
            value_15 = local_t2p_l135_096085a258_6
            value_16 = local_t2p_l134_a802cd0be7_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            value_19 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_15, value_18, True)
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
            local_t2p_l136_ae846fa7aa_21 = value_21
            value_23 = None
            try:
                value_25 = local_t2p_l134_a802cd0be7_0
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_24 = value_26
            except PortableFault as value_27:
                value_23 = value_27
                value_24 = None
            value_28 = _Vector([], 0)
            local_t2p_l137_81d478ef98_28 = _Cell(value_28)
            value_30 = local_t2p_l137_81d478ef98_28
            value_31 = value_30
            if value_23 is not None:
                raise value_23
            value_24._cell(3).value = value_31
            local_t2p_l138_ca7e7b6362_31 = 0.0
            while True:
                value_33 = local_t2p_l138_ca7e7b6362_31
                value_34 = local_t2p_l136_ae846fa7aa_21
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = len(value_35.cells)
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = float(value_37)
                value_39 = value_33 < value_38
                value_40 = value_39
                if not value_40:
                    break
                try:
                    value_41 = local_t2p_l135_096085a258_6
                    value_42 = local_t2p_l136_ae846fa7aa_21
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = local_t2p_l138_ca7e7b6362_31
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
                    value_47 = value_43.cells[value_46]
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    value_48 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_41, value_47, True)
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
                    value_51 = value_50 != ""
                    if value_51:
                        value_52 = local_t2p_l134_a802cd0be7_0
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52._value if not value_52._state else value_52.get()
                        value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_56 = local_t2p_l136_ae846fa7aa_21
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56._value if not value_56._state else value_56.get()
                        value_58 = local_t2p_l138_ca7e7b6362_31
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
                        value_61 = value_57.cells[value_60]
                        value_61 = value_61._value if not value_61._state else value_61.get()
                        value_62 = value_55.capacity
                        try:
                            value_55.cells.append(_Cell(value_61))
                            value_63 = len(value_55.cells)
                            value_55.capacity = value_62 if value_63 <= value_62 else max(value_63, max(1, value_62 * 2))
                            if value_55.capacity != value_62:
                                value_55.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_64 = local_t2p_l138_ca7e7b6362_31
                    value_65 = value_64 + 1.0
                    local_t2p_l138_ca7e7b6362_31 = value_65
                except _Continue:
                    continue
                except _Break:
                    break
            value_66 = None
            try:
                value_68 = local_t2p_l134_a802cd0be7_0
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68._value if not value_68._state else value_68.get()
                value_67 = value_69
            except PortableFault as value_70:
                value_66 = value_70
                value_67 = None
            value_71 = local_t2p_l135_096085a258_6
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
            value_73 = (value_72._fields[5].get() if value_72._addressed & (1 << 5) else value_72._fields[5])
            if value_66 is not None:
                raise value_66
            value_67._cell(2).value = value_73
        else:
            pass
        value_74 = local_t2p_l134_a802cd0be7_0
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = (value_75._fields[3].get() if value_75._addressed & (1 << 3) else value_75._fields[3])
        return value_76
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906 = False
def fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906(state, local_t2p_l147_f90dc91665_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906"
    if not _by_value:
        local_t2p_l147_f90dc91665_0 = local_t2p_l147_f90dc91665_0._value if not local_t2p_l147_f90dc91665_0._state else local_t2p_l147_f90dc91665_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906, unit_0aef2788fb05, unit_0b24df48531e, unit_1b146fe98089, unit_3fe2d36104ed, unit_557cc4ea44b0, unit_63336971e538, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c4871a41a0ae, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_f as unit_0b24df48531e
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906 = True
    try:
        value_2 = _WeakMap(state._heap)
        local_t2p_l148_6d4368a803_2 = value_2
        value_4 = _WeakMap(state._heap)
        local_t2p_l149_a3697c3e83_4 = value_4
        value_6 = local_t2p_l147_f90dc91665_0
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_6, "HTMLCollection", True, True)
        local_t2p_l150_e87f8ce08f_7 = value_7
        value_9 = local_t2p_l149_a3697c3e83_4
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c), (state, capture0,))
        value_14 = value_11(value_10)
        local_t2p_l151_9fc4f6207a_14 = value_14
        value_16 = local_t2p_l147_f90dc91665_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l148_6d4368a803_2
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l149_a3697c3e83_4
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l150_e87f8ce08f_7
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _Cell(value_27)
                value_29 = capture2._value if not capture2._state else capture2.get()
                value_30 = _Cell(value_29)
                value_31 = capture3._value if not capture3._state else capture3.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                return value_24(value_26, value_28, value_30, value_33)
            return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a), (state, capture0, capture1, capture2, capture3,))
        value_34 = value_24(value_17, value_19, value_21, value_23)
        local_t2p_l152_3241db987f_34 = value_34
        value_36 = _Cell("Element")
        value_37 = _Cell("Document")
        value_38 = _Cell("DocumentFragment")
        value_39 = _Vector([value_36, value_37, value_38], 3)
        local_t2p_l153_32630c5be0_39 = _Cell(value_39)
        value_41 = local_t2p_l153_32630c5be0_39
        value_42 = value_41
        local_t2p_l154_d6377fcd0c_42 = value_42
        value_44 = [_Cell(item) for item in ("children", "childElementCount", "firstElementChild", "lastElementChild",)]
        value_45 = _Vector(value_44, 4)
        local_t2p_l155_a896252f35_45 = _Cell(value_45)
        value_47 = local_t2p_l155_a896252f35_45
        value_48 = value_47
        local_t2p_l156_cfe87aebb9_48 = value_48
        local_t2p_l157_50fb04dc1b_49 = 0.0
        while True:
            value_51 = local_t2p_l157_50fb04dc1b_49
            value_52 = local_t2p_l154_d6377fcd0c_42
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = len(value_53.cells)
            value_55 = int(value_54) & ((1 << 64) - 1)
            value_56 = float(value_55)
            value_57 = value_51 < value_56
            value_58 = value_57
            if not value_58:
                break
            try:
                value_59 = local_t2p_l154_d6377fcd0c_42
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = local_t2p_l157_50fb04dc1b_49
                value_62 = value_61
                if math.isnan(value_62):
                    value_62 = 0
                elif math.isinf(value_62):
                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                else:
                    value_62 = int(value_62)
                value_63 = int(value_62) & ((1 << 64) - 1)
                if value_63 < 0 or value_63 >= len(value_60.cells):
                    raise PortableFault(1, None)
                value_64 = value_60.cells[value_63]
                value_64 = value_64._value if not value_64._state else value_64.get()
                local_t2p_l158_d72a5b5a82_64 = value_64
                value_66 = local_t2p_l147_f90dc91665_0
                value_67 = local_t2p_l158_d72a5b5a82_64
                value_68 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_66, value_67, True, True)
                local_t2p_l159_6525af1b89_68 = value_68
                local_t2p_l160_dba3228c45_69 = 0.0
                while True:
                    value_71 = local_t2p_l160_dba3228c45_69
                    value_72 = local_t2p_l156_cfe87aebb9_48
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72._value if not value_72._state else value_72.get()
                    value_74 = len(value_73.cells)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    value_76 = float(value_75)
                    value_77 = value_71 < value_76
                    value_78 = value_77
                    if not value_78:
                        break
                    try:
                        value_79 = local_t2p_l156_cfe87aebb9_48
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_81 = local_t2p_l160_dba3228c45_69
                        value_82 = value_81
                        if math.isnan(value_82):
                            value_82 = 0
                        elif math.isinf(value_82):
                            value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                        else:
                            value_82 = int(value_82)
                        value_83 = int(value_82) & ((1 << 64) - 1)
                        if value_83 < 0 or value_83 >= len(value_80.cells):
                            raise PortableFault(1, None)
                        value_84 = value_80.cells[value_83]
                        value_84 = value_84._value if not value_84._state else value_84.get()
                        local_t2p_l161_56399994a4_84 = value_84
                        value_86 = local_t2p_l159_6525af1b89_68
                        value_87 = local_t2p_l158_d72a5b5a82_64
                        value_88 = value_87 + ".prototype"
                        value_89 = local_t2p_l161_56399994a4_84
                        value_90 = local_t2p_l151_9fc4f6207a_14
                        value_91 = _Cell(value_90)
                        value_92 = local_t2p_l152_3241db987f_34
                        value_93 = _Cell(value_92)
                        value_94 = local_t2p_l158_d72a5b5a82_64
                        value_95 = _Cell(value_94)
                        value_96 = local_t2p_l161_56399994a4_84
                        value_97 = _Cell(value_96)
                        def value_98(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_99 = capture0._value if not capture0._state else capture0.get()
                                value_100 = value_99.clone() if value_99 is not None else None
                                value_101 = _Cell(value_100)
                                value_102 = capture1._value if not capture1._state else capture1.get()
                                value_103 = value_102.clone() if value_102 is not None else None
                                value_104 = _Cell(value_103)
                                value_105 = capture2._value if not capture2._state else capture2.get()
                                value_106 = _Cell(value_105)
                                value_107 = capture3._value if not capture3._state else capture3.get()
                                value_108 = _Cell(value_107)
                                return value_98(value_101, value_104, value_106, value_108)
                            return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e), (state, capture0, capture1, capture2, capture3,))
                        value_109 = value_98(value_91, value_93, value_95, value_97)
                        value_110 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_86, value_88, value_89, "get", value_109, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_111 = local_t2p_l160_dba3228c45_69
                        value_112 = value_111 + 1.0
                        local_t2p_l160_dba3228c45_69 = value_112
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_113 = local_t2p_l157_50fb04dc1b_49
                value_114 = value_113 + 1.0
                local_t2p_l157_50fb04dc1b_49 = value_114
            except _Continue:
                continue
            except _Break:
                break
        value_115 = local_t2p_l150_e87f8ce08f_7
        value_116 = local_t2p_l151_9fc4f6207a_14
        value_117 = _Cell(value_116)
        def value_118(capture0):
            def invoke(argument1, argument2):
                return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_119 = capture0._value if not capture0._state else capture0.get()
                value_120 = value_119.clone() if value_119 is not None else None
                value_121 = _Cell(value_120)
                return value_118(value_121)
            return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b), (state, capture0,))
        value_122 = value_118(value_117)
        value_123 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_115, "HTMLCollection.prototype", "length", "get", value_122, True)
        value_124 = local_t2p_l150_e87f8ce08f_7
        value_125 = local_t2p_l151_9fc4f6207a_14
        value_126 = _Cell(value_125)
        def value_127(capture0):
            def invoke(argument1, argument2):
                return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_128 = capture0._value if not capture0._state else capture0.get()
                value_129 = value_128.clone() if value_128 is not None else None
                value_130 = _Cell(value_129)
                return value_127(value_130)
            return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1), (state, capture0,))
        value_131 = value_127(value_126)
        value_132 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_124, "HTMLCollection.prototype", "item", "value", value_131, True)
        value_133 = local_t2p_l150_e87f8ce08f_7
        value_134 = local_t2p_l151_9fc4f6207a_14
        value_135 = _Cell(value_134)
        def value_136(capture0):
            def invoke(argument1, argument2):
                return unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_137 = capture0._value if not capture0._state else capture0.get()
                value_138 = value_137.clone() if value_137 is not None else None
                value_139 = _Cell(value_138)
                return value_136(value_139)
            return _Function(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21, invoke, clone, state._function_code(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21), (state, capture0,))
        value_140 = value_136(value_135)
        value_141 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_133, "HTMLCollection.prototype", "namedItem", "value", value_140, True)
        value_142 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
        local_t2p_l162_8080691cd2_142 = value_142
        value_144 = local_t2p_l150_e87f8ce08f_7
        value_145 = value_144.tag
        value_146 = value_145 == 7
        if value_146:
            local_t2p_l163_2b47db7f96_146 = 0.0
            while True:
                value_148 = local_t2p_l163_2b47db7f96_146
                value_149 = local_t2p_l150_e87f8ce08f_7
                if value_149.tag != 7:
                    raise PortableFault(1, None)
                value_150 = (value_149._payload[0] if type(value_149._payload) is tuple else value_149._payload[0].get())
                if value_150 is None:
                    raise PortableFault(1, None)
                value_151 = value_150._value if not value_150._state else value_150.get()
                value_152 = (value_151._fields[3].get() if value_151._addressed & (1 << 3) else value_151._fields[3])
                if value_152 is None:
                    raise PortableFault(1, None)
                value_153 = value_152._value if not value_152._state else value_152.get()
                value_154 = len(value_153.cells)
                value_155 = int(value_154) & ((1 << 64) - 1)
                value_156 = float(value_155)
                value_157 = value_148 < value_156
                value_158 = value_157
                if not value_158:
                    break
                try:
                    value_159 = local_t2p_l150_e87f8ce08f_7
                    if value_159.tag != 7:
                        raise PortableFault(1, None)
                    value_160 = (value_159._payload[0] if type(value_159._payload) is tuple else value_159._payload[0].get())
                    if value_160 is None:
                        raise PortableFault(1, None)
                    value_161 = value_160._value if not value_160._state else value_160.get()
                    value_162 = (value_161._fields[3].get() if value_161._addressed & (1 << 3) else value_161._fields[3])
                    if value_162 is None:
                        raise PortableFault(1, None)
                    value_163 = value_162._value if not value_162._state else value_162.get()
                    value_164 = local_t2p_l163_2b47db7f96_146
                    value_165 = value_164
                    if math.isnan(value_165):
                        value_165 = 0
                    elif math.isinf(value_165):
                        value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                    else:
                        value_165 = int(value_165)
                    value_166 = int(value_165) & ((1 << 64) - 1)
                    if value_166 < 0 or value_166 >= len(value_163.cells):
                        raise PortableFault(1, None)
                    value_167 = value_163.cells[value_166]
                    value_167 = value_167._value if not value_167._state else value_167.get()
                    local_t2p_l164_eedf7b2887_167 = value_167
                    value_169 = local_t2p_l164_eedf7b2887_167
                    if value_169 is None:
                        raise PortableFault(1, None)
                    value_170 = value_169._value if not value_169._state else value_169.get()
                    value_171 = (value_170._fields[0].get() if value_170._addressed & (1 << 0) else value_170._fields[0])
                    value_172 = local_t2p_l162_8080691cd2_142
                    value_173 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_171, value_172, True)
                    if value_173:
                        value_174 = None
                        try:
                            value_176 = local_t2p_l164_eedf7b2887_167
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176._value if not value_176._state else value_176.get()
                            value_175 = value_177
                        except PortableFault as value_178:
                            value_174 = value_178
                            value_175 = None
                        value_179 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
                        value_179 = value_179._value if not value_179._state else value_179.get()
                        value_180 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_179, True)
                        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_180, "values", True)
                        if value_174 is not None:
                            raise value_174
                        value_175._cell(1).value = value_181
                        value_182 = None
                        try:
                            value_184 = local_t2p_l164_eedf7b2887_167
                            if value_184 is None:
                                raise PortableFault(1, None)
                            value_185 = value_184._value if not value_184._state else value_184.get()
                            value_183 = value_185
                        except PortableFault as value_186:
                            value_182 = value_186
                            value_183 = None
                        if value_182 is not None:
                            raise value_182
                        value_183._cell(8).value = ""
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_187 = local_t2p_l163_2b47db7f96_146
                    value_188 = value_187 + 1.0
                    local_t2p_l163_2b47db7f96_146 = value_188
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951(state, local_t2p_l206_5d7f623191_0, local_t2p_l207_f203ca8f52_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951"
    if not _by_value:
        local_t2p_l206_5d7f623191_0 = local_t2p_l206_5d7f623191_0._value if not local_t2p_l206_5d7f623191_0._state else local_t2p_l206_5d7f623191_0.get()
        local_t2p_l207_f203ca8f52_1 = local_t2p_l207_f203ca8f52_1._value if not local_t2p_l207_f203ca8f52_1._state else local_t2p_l207_f203ca8f52_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_c6954235e807
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951 = True
    try:
        value_3 = local_t2p_l206_5d7f623191_0
        value_4 = local_t2p_l207_f203ca8f52_1
        value_5 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_3, value_4, True)
        local_t2p_l208_22c452a454_5 = value_5
        value_7 = local_t2p_l206_5d7f623191_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l208_22c452a454_5
        value_11 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_9, value_10, True)
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
        value_14 = value_13 != "meta"
        if value_14:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            value_16 = -(1.0)
            return value_16
        else:
            pass
        value_17 = local_t2p_l208_22c452a454_5
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6(state, local_t2p_l291_5809a249c8_0, local_t2p_l292_88a9b18506_1, local_t2p_l293_f687b2b006_2, local_t2p_l294_45012bf809_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6"
    if not _by_value:
        local_t2p_l291_5809a249c8_0 = local_t2p_l291_5809a249c8_0._value if not local_t2p_l291_5809a249c8_0._state else local_t2p_l291_5809a249c8_0.get()
        local_t2p_l292_88a9b18506_1 = local_t2p_l292_88a9b18506_1._value if not local_t2p_l292_88a9b18506_1._state else local_t2p_l292_88a9b18506_1.get()
        local_t2p_l293_f687b2b006_2 = local_t2p_l293_f687b2b006_2._value if not local_t2p_l293_f687b2b006_2._state else local_t2p_l293_f687b2b006_2.get()
        local_t2p_l294_45012bf809_3 = local_t2p_l294_45012bf809_3._value if not local_t2p_l294_45012bf809_3._state else local_t2p_l294_45012bf809_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c6954235e807, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6 = True
    try:
        value_5 = local_t2p_l291_5809a249c8_0
        value_6 = local_t2p_l293_f687b2b006_2
        value_7 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_5, value_6, True)
        local_t2p_l295_2000fa4f39_7 = value_7
        value_9 = local_t2p_l294_45012bf809_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 == 0.0
        if value_14:
            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: direct HTML attribute setter needs its missing-argument protocol", True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l294_45012bf809_3
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = 0.0
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        if value_19 < 0 or value_19 >= len(value_17.cells):
            raise PortableFault(1, None)
        value_20 = value_17.cells[value_19]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l292_88a9b18506_1
        value_22 = "Failed to set the '" + value_21
        value_23 = value_22 + "' property on 'HTMLElement': "
        value_24 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_20, value_23, True)
        local_t2p_l296_e9b6d1fa5b_24 = value_24
        value_26 = local_t2p_l291_5809a249c8_0
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
        value_29 = local_t2p_l295_2000fa4f39_7
        value_30 = local_t2p_l292_88a9b18506_1
        value_31 = local_t2p_l296_e9b6d1fa5b_24
        value_32 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_28, value_29, value_30, value_31, True)
        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d(state, local_t2p_l297_2848b409cc_0, local_t2p_l298_485020c907_1, local_t2p_l299_75376850f1_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d"
    if not _by_value:
        local_t2p_l297_2848b409cc_0 = local_t2p_l297_2848b409cc_0._value if not local_t2p_l297_2848b409cc_0._state else local_t2p_l297_2848b409cc_0.get()
        local_t2p_l298_485020c907_1 = local_t2p_l298_485020c907_1._value if not local_t2p_l298_485020c907_1._state else local_t2p_l298_485020c907_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d, unit_0aef2788fb05, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c4871a41a0ae, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d = True
    try:
        value_4 = local_t2p_l297_2848b409cc_0
        value_5 = local_t2p_l298_485020c907_1
        value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_4, value_5, "Document", True)
        value_7 = local_t2p_l297_2848b409cc_0
        value_8 = unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847(state, value_7, 0.0, True)
        local_t2p_l300_5837fcac6d_8 = value_8
        value_10 = local_t2p_l300_5837fcac6d_8
        value_11 = value_10 < 0.0
        if value_11:
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l297_2848b409cc_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        value_16 = local_t2p_l300_5837fcac6d_8
        value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962(state, value_15, value_16, True)
        local_t2p_l301_ffbfeb1fe0_17 = value_17
        value_19 = local_t2p_l301_ffbfeb1fe0_17
        value_20 = value_19.tag
        value_21 = value_20 == 4
        if value_21:
            value_23 = local_t2p_l301_ffbfeb1fe0_17
            if value_23.tag != 4:
                raise PortableFault(1, None)
            value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
            value_25 = unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_collap_d17b64a1be(state, value_24, True)
            value_22 = value_25
        else:
            value_22 = ""
        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_22, True)
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950(state, local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950"
    if not _by_value:
        local_t2p_l309_1a90556cb8_0 = local_t2p_l309_1a90556cb8_0._value if not local_t2p_l309_1a90556cb8_0._state else local_t2p_l309_1a90556cb8_0.get()
        local_t2p_l310_3975a271aa_1 = local_t2p_l310_3975a271aa_1._value if not local_t2p_l310_3975a271aa_1._state else local_t2p_l310_3975a271aa_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l311_53ad2dc0e0_3 = _Cell(value_3)
        value_5 = local_t2p_l311_53ad2dc0e0_3
        value_6 = value_5
        local_t2p_l312_ab6f8b126c_6 = value_6
        value_8 = local_t2p_l310_3975a271aa_1
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_12 = local_t2p_l309_1a90556cb8_0
            value_13 = local_t2p_l310_3975a271aa_1
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = local_t2p_l312_ab6f8b126c_6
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
            value_19 = local_t2p_l312_ab6f8b126c_6
            value_11 = value_19
        local_t2p_l313_f74b5ddcdd_19 = value_11
        value_21 = local_t2p_l313_f74b5ddcdd_19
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
        value_28 = local_t2p_l313_f74b5ddcdd_19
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14(state, local_t2p_l380_2a14d53fa9_0, local_t2p_l381_1f63369ed3_1, local_t2p_l382_eec980ca0d_2, local_t2p_l383_c3ad26a57c_3, local_t2p_l384_0b8bfe78f7_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14"
    if not _by_value:
        local_t2p_l380_2a14d53fa9_0 = local_t2p_l380_2a14d53fa9_0._value if not local_t2p_l380_2a14d53fa9_0._state else local_t2p_l380_2a14d53fa9_0.get()
        local_t2p_l381_1f63369ed3_1 = local_t2p_l381_1f63369ed3_1._value if not local_t2p_l381_1f63369ed3_1._state else local_t2p_l381_1f63369ed3_1.get()
        local_t2p_l382_eec980ca0d_2 = local_t2p_l382_eec980ca0d_2._value if not local_t2p_l382_eec980ca0d_2._state else local_t2p_l382_eec980ca0d_2.get()
        local_t2p_l383_c3ad26a57c_3 = local_t2p_l383_c3ad26a57c_3._value if not local_t2p_l383_c3ad26a57c_3._state else local_t2p_l383_c3ad26a57c_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14, unit_ac2a4879f67a, unit_b242767a311b, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_5 as unit_b242767a311b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14 = True
    try:
        value_6 = _Vector([], 0)
        local_t2p_l385_56d5c46ce1_6 = _Cell(value_6)
        value_8 = local_t2p_l385_56d5c46ce1_6
        value_9 = value_8
        local_t2p_l386_24bcf44e94_9 = value_9
        value_11 = local_t2p_l383_c3ad26a57c_3
        value_12 = value_11.tag
        value_13 = value_12 == 7
        if value_13:
            value_15 = local_t2p_l381_1f63369ed3_1
            value_16 = local_t2p_l383_c3ad26a57c_3
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = local_t2p_l386_24bcf44e94_9
            if not isinstance(value_15, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
            value_19 = value_15.entries.get(id(value_17))
            if value_19 is None:
                value_20 = value_18
            else:
                value_20 = value_19[1]
            value_21 = value_20
            value_14 = value_21
        else:
            value_22 = local_t2p_l386_24bcf44e94_9
            value_14 = value_22
        local_t2p_l387_4172b1a838_22 = value_14
        value_24 = local_t2p_l387_4172b1a838_22
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = len(value_25.cells)
        value_27 = int(value_26) & ((1 << 64) - 1)
        value_28 = float(value_27)
        value_29 = value_28 == 0.0
        if value_29:
            value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l387_4172b1a838_22
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = 0.0
        if math.isnan(value_33):
            value_33 = 0
        elif math.isinf(value_33):
            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
        else:
            value_33 = int(value_33)
        value_34 = int(value_33) & ((1 << 64) - 1)
        if value_34 < 0 or value_34 >= len(value_32.cells):
            raise PortableFault(1, None)
        value_35 = value_32.cells[value_34]
        value_35 = value_35._value if not value_35._state else value_35.get()
        local_t2p_l388_6f31287587_35 = value_35
        value_37 = local_t2p_l388_6f31287587_35
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
        local_t2p_l389_3da7494dc8_39 = value_39
        value_41 = local_t2p_l382_eec980ca0d_2
        value_42 = value_41 == "name"
        if value_42:
            value_43 = local_t2p_l389_3da7494dc8_39
            value_44 = unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b(state, value_43, True)
            value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_44, True)
            return value_45
        else:
            pass
        value_46 = local_t2p_l382_eec980ca0d_2
        value_47 = value_46 == "value"
        if value_47:
            value_48 = local_t2p_l389_3da7494dc8_39
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
            value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_50, True)
            return value_51
        else:
            pass
        value_52 = local_t2p_l382_eec980ca0d_2
        value_53 = value_52 == "localName"
        if value_53:
            value_54 = local_t2p_l389_3da7494dc8_39
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
            value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_56, True)
            return value_57
        else:
            pass
        value_58 = local_t2p_l382_eec980ca0d_2
        value_59 = value_58 == "namespaceURI"
        if value_59:
            value_60 = local_t2p_l389_3da7494dc8_39
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
            value_63 = value_62 == ""
            if value_63:
                value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_64 = value_65
            else:
                value_66 = local_t2p_l389_3da7494dc8_39
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_68, True)
                value_64 = value_69
            return value_64
        else:
            pass
        value_70 = local_t2p_l382_eec980ca0d_2
        value_71 = value_70 == "prefix"
        if value_71:
            value_72 = local_t2p_l389_3da7494dc8_39
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = (value_73._fields[3].get() if value_73._addressed & (1 << 3) else value_73._fields[3])
            value_75 = value_74 == ""
            if value_75:
                value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_76 = value_77
            else:
                value_78 = local_t2p_l389_3da7494dc8_39
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = (value_79._fields[3].get() if value_79._addressed & (1 << 3) else value_79._fields[3])
                value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_80, True)
                value_76 = value_81
            return value_76
        else:
            pass
        value_82 = local_t2p_l382_eec980ca0d_2
        value_83 = value_82 == "specified"
        if value_83:
            value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
            return value_84
        else:
            pass
        value_85 = local_t2p_l388_6f31287587_35
        if value_85 is None:
            raise PortableFault(1, None)
        value_86 = value_85._value if not value_85._state else value_85.get()
        value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
        if value_89 is None:
            raise PortableFault(1, None)
        value_90 = value_89._value if not value_89._state else value_89.get()
        value_91 = (value_90._fields[8].get() if value_90._addressed & (1 << 8) else value_90._fields[8])
        local_t2p_l390_a7b6cdc305_91 = value_91
        local_t2p_l391_0a6d4143c5_92 = 0.0
        while True:
            value_94 = local_t2p_l391_0a6d4143c5_92
            value_95 = local_t2p_l390_a7b6cdc305_91
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_97 = len(value_96.cells)
            value_98 = int(value_97) & ((1 << 64) - 1)
            value_99 = float(value_98)
            value_100 = value_94 < value_99
            value_101 = value_100
            if not value_101:
                break
            try:
                value_102 = local_t2p_l380_2a14d53fa9_0
                value_103 = local_t2p_l390_a7b6cdc305_91
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = local_t2p_l391_0a6d4143c5_92
                value_106 = value_105
                if math.isnan(value_106):
                    value_106 = 0
                elif math.isinf(value_106):
                    value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                else:
                    value_106 = int(value_106)
                value_107 = int(value_106) & ((1 << 64) - 1)
                if value_107 < 0 or value_107 >= len(value_104.cells):
                    raise PortableFault(1, None)
                value_108 = value_104.cells[value_107]
                value_108 = value_108._value if not value_108._state else value_108.get()
                value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                if not isinstance(value_102, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_102.check(state._heap, value_108, 1, "t2p: invalid weak-table handle")
                value_110 = value_102.entries.get(id(value_108))
                if value_110 is None:
                    value_111 = value_109
                else:
                    value_111 = value_110[1]
                value_112 = value_111
                value_113 = local_t2p_l383_c3ad26a57c_3
                value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_112, value_113, True)
                if value_114:
                    value_115 = local_t2p_l388_6f31287587_35
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115._value if not value_115._state else value_115.get()
                    value_117 = (value_116._fields[1].get() if value_116._addressed & (1 << 1) else value_116._fields[1])
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117._value if not value_117._state else value_117.get()
                    value_119 = (value_118._fields[1].get() if value_118._addressed & (1 << 1) else value_118._fields[1])
                    return value_119
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_120 = local_t2p_l391_0a6d4143c5_92
                value_121 = value_120 + 1.0
                local_t2p_l391_0a6d4143c5_92 = value_121
            except _Continue:
                continue
            except _Break:
                break
        value_122 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        return value_122
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623(state, local_t2p_l429_566fb868c4_0, local_t2p_l430_688a88d892_1) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot assign to a read-only HTMLCollection index", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a(state, local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3, local_t2p_l456_b9221b7e47_4, local_t2p_l457_5c93c63624_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a"
    if not _by_value:
        local_t2p_l452_bb5b1c697e_0 = local_t2p_l452_bb5b1c697e_0._value if not local_t2p_l452_bb5b1c697e_0._state else local_t2p_l452_bb5b1c697e_0.get()
        local_t2p_l453_89415d9cf4_1 = local_t2p_l453_89415d9cf4_1._value if not local_t2p_l453_89415d9cf4_1._state else local_t2p_l453_89415d9cf4_1.get()
        local_t2p_l454_5c168e2a85_2 = local_t2p_l454_5c168e2a85_2._value if not local_t2p_l454_5c168e2a85_2._state else local_t2p_l454_5c168e2a85_2.get()
        local_t2p_l455_0676711305_3 = local_t2p_l455_0676711305_3._value if not local_t2p_l455_0676711305_3._state else local_t2p_l455_0676711305_3.get()
        local_t2p_l456_b9221b7e47_4 = local_t2p_l456_b9221b7e47_4._value if not local_t2p_l456_b9221b7e47_4._state else local_t2p_l456_b9221b7e47_4.get()
        local_t2p_l457_5c93c63624_5 = local_t2p_l457_5c93c63624_5._value if not local_t2p_l457_5c93c63624_5._state else local_t2p_l457_5c93c63624_5.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a, unit_0b24df48531e, unit_466760dbac82, unit_557cc4ea44b0, unit_59335cdda90e, unit_a3d24487e414, unit_ac2a4879f67a, unit_c4871a41a0ae, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_f as unit_0b24df48531e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_6 as unit_59335cdda90e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a = True
    try:
        value_7 = local_t2p_l452_bb5b1c697e_0
        value_8 = local_t2p_l456_b9221b7e47_4
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_7, value_8, True)
        local_t2p_l458_738c2d6f83_9 = value_9
        value_11 = local_t2p_l458_738c2d6f83_9
        value_12 = local_t2p_l456_b9221b7e47_4
        value_13 = local_t2p_l457_5c93c63624_5
        value_14 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_11, value_12, value_13, True)
        local_t2p_l459_f025a8fe43_14 = value_14
        value_16 = local_t2p_l456_b9221b7e47_4
        value_17 = value_16.tag
        value_18 = value_17 != 7
        if value_18:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l453_89415d9cf4_1
        value_21 = local_t2p_l456_b9221b7e47_4
        if value_21.tag != 7:
            raise PortableFault(1, None)
        value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        if not isinstance(value_20, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_20.check(state._heap, value_22, 1, "t2p: invalid weak-table handle")
        value_24 = value_20.entries.get(id(value_22))
        if value_24 is None:
            value_25 = value_23
        else:
            value_25 = value_24[1]
        value_26 = value_25
        local_t2p_l460_9b507ad7c4_26 = value_26
        value_28 = local_t2p_l460_9b507ad7c4_26
        value_29 = value_28.tag
        value_30 = value_29 != 0
        if value_30:
            value_31 = local_t2p_l460_9b507ad7c4_26
            return value_31
        else:
            pass
        value_32 = local_t2p_l458_738c2d6f83_9
        value_33 = local_t2p_l459_f025a8fe43_14
        value_34 = -(1.0)
        value_35 = _Vector([], 0)
        local_t2p_l461_2459c399db_35 = _Cell(value_35)
        value_37 = local_t2p_l461_2459c399db_35
        value_38 = value_37
        value_39 = unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_ChildE_14dfaf1ff1(value_32, value_33, value_34, value_38)
        local_t2p_l462_8dbc4a143e_39 = _Cell(value_39)
        value_41 = local_t2p_l462_8dbc4a143e_39
        value_42 = value_41
        local_t2p_l463_04970c883d_42 = value_42
        value_44 = local_t2p_l455_0676711305_3
        value_45 = local_t2p_l458_738c2d6f83_9
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l463_04970c883d_42
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1):
            def invoke(argument2):
                return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                value_52 = capture1._value if not capture1._state else capture1.get()
                value_53 = _Cell(value_52)
                return value_49(value_51, value_53)
            return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853), (state, capture0, capture1,))
        value_54 = value_49(value_46, value_48)
        value_55 = value_54
        def value_56():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_56()
            return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623), (state, ))
        value_57 = value_56()
        value_58 = value_57
        value_59 = local_t2p_l463_04970c883d_42
        value_60 = _Cell(value_59)
        def value_61(capture0):
            def invoke(argument1):
                return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6(state, capture0, _Cell(argument1))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _Cell(value_62)
                return value_61(value_63)
            return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6), (state, capture0,))
        value_64 = value_61(value_60)
        value_65 = value_64
        value_66 = local_t2p_l458_738c2d6f83_9
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l463_04970c883d_42
        value_69 = _Cell(value_68)
        def value_70(capture0, capture1):
            def invoke(argument2):
                return unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_71 = capture0._value if not capture0._state else capture0.get()
                value_72 = _Cell(value_71)
                value_73 = capture1._value if not capture1._state else capture1.get()
                value_74 = _Cell(value_73)
                return value_70(value_72, value_74)
            return _Function(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817, invoke, clone, state._function_code(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817), (state, capture0, capture1,))
        value_75 = value_70(value_67, value_69)
        value_76 = value_75
        def value_77():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_77()
            return _Function(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7, invoke, clone, state._function_code(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7), (state, ))
        value_78 = value_77()
        value_79 = value_78
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_55, value_58, value_65, value_76, value_79,))
        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_44, value_80, True)
        value_82 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_81, True)
        local_t2p_l464_06b95a23fa_82 = value_82
        value_84 = local_t2p_l463_04970c883d_42
        value_85 = _Cell(value_84)
        value_86 = _Vector([value_85], 1)
        local_t2p_l465_674f3ec0aa_86 = _Cell(value_86)
        value_88 = local_t2p_l465_674f3ec0aa_86
        value_89 = value_88
        local_t2p_l466_b2a921a891_89 = value_89
        value_91 = local_t2p_l464_06b95a23fa_82
        value_92 = value_91.tag
        value_93 = value_92 == 7
        if value_93:
            value_94 = None
            try:
                value_96 = local_t2p_l464_06b95a23fa_82
                if value_96.tag != 7:
                    raise PortableFault(1, None)
                value_97 = (value_96._payload[0] if type(value_96._payload) is tuple else value_96._payload[0].get())
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97._value if not value_97._state else value_97.get()
                value_95 = value_98
            except PortableFault as value_99:
                value_94 = value_99
                value_95 = None
            if value_94 is not None:
                raise value_94
            value_95._cell(10).value = True
            value_100 = local_t2p_l464_06b95a23fa_82
            if value_100.tag != 7:
                raise PortableFault(1, None)
            value_101 = (value_100._payload[0] if type(value_100._payload) is tuple else value_100._payload[0].get())
            value_102 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3(state, value_101, True)
            value_103 = local_t2p_l454_5c168e2a85_2
            value_104 = local_t2p_l464_06b95a23fa_82
            if value_104.tag != 7:
                raise PortableFault(1, None)
            value_105 = (value_104._payload[0] if type(value_104._payload) is tuple else value_104._payload[0].get())
            value_106 = local_t2p_l466_b2a921a891_89
            if not isinstance(value_103, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_103.check(state._heap, value_105, 1, "t2p: invalid weak-table handle")
            value_103.set_entry(value_105, value_106)
        else:
            pass
        value_107 = local_t2p_l453_89415d9cf4_1
        value_108 = local_t2p_l456_b9221b7e47_4
        if value_108.tag != 7:
            raise PortableFault(1, None)
        value_109 = (value_108._payload[0] if type(value_108._payload) is tuple else value_108._payload[0].get())
        value_110 = local_t2p_l464_06b95a23fa_82
        if not isinstance(value_107, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_107.check(state._heap, value_109, 1, "t2p: invalid weak-table handle")
        value_107.set_entry(value_109, value_110)
        value_111 = local_t2p_l464_06b95a23fa_82
        return value_111
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
