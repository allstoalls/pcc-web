# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_document_owner_ts_JsBrows_fae190f17b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363436663633373536643635366537343566366637373665363537323566373437335f73346137333432373236663737373336353732343436663633373536643635366537343466373736653635373235663331333833343339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14]
        self._addressed = 0

    @property
    def _slot_window_44ff7b02c8(self):
        return self._cell(0)

    @property
    def _slot_dom_7e6e9877ff(self):
        return self._cell(1)

    @property
    def _slot_document_43cc23fa52(self):
        return self._cell(2)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(3)

    @property
    def _slot_errors_be4bd56772(self):
        return self._cell(4)

    @property
    def _slot_ports_87afb3f7f3(self):
        return self._cell(5)

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(6)

    @property
    def _slot_images_21b2eed1e3(self):
        return self._cell(7)

    @property
    def _slot_inputs_32381523e6(self):
        return self._cell(8)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(9)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(10)

    @property
    def _slot_animations_50771dcd8d(self):
        return self._cell(11)

    @property
    def _slot_css_36e64f19f5(self):
        return self._cell(12)

    @property
    def _slot_tasks_085154084c(self):
        return self._cell(13)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(14)

_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_a4e47b0e65 = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_a4e47b0e65(state, local_t2p_l6781_354a4ac9a3_0, local_t2p_l6782_4b3eb3d749_1, local_t2p_l6783_b335603ffc_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_a4e47b0e65"
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_a4e47b0e65, unit_391e4fe6e26f, unit_42b3f9be1e8e, unit_4f1e510ba41f, unit_5194114b9483, unit_557cc4ea44b0, unit_58fc1b143dd3, unit_59be8ace6a66, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_6ffdcae5cc9e, unit_71a37082c37b, unit_8bbb157562b1, unit_bc7c2d5d6e50, unit_c5355aa02fa6, unit_d79bc5f7d0bd, unit_e40210403328, unit_e524ba1e0b93, unit_e90ebee151f7, unit_e956c8cc423e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_a4e47b0e65:
        from pcc_web.runtime.units.runtime_source import browser_navigator_b6ff96c6d0 as unit_391e4fe6e26f
        from pcc_web.runtime.units.runtime_source import browser_style_8e3493ecee as unit_42b3f9be1e8e
        from pcc_web.runtime.units.runtime_source import browser_html_attributes_9a43781266 as unit_4f1e510ba41f
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        from pcc_web.runtime.units.runtime_source import browser_animation_591d728256 as unit_59be8ace6a66
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_window_71fa5c7de4 as unit_6ffdcae5cc9e
        from pcc_web.runtime.units.runtime_source import browser_performance_86573b2a17 as unit_71a37082c37b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import browser_abort_3d53a5b540 as unit_bc7c2d5d6e50
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        from pcc_web.runtime.units.runtime_source import browser_errors_3f7897e0b9 as unit_e524ba1e0b93
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        from pcc_web.runtime.units.runtime_source import browser_handlers_00d7e8a2c6 as unit_e956c8cc423e
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_a4e47b0e65 = True
    with state._heap.frame(state, (local_t2p_l6781_354a4ac9a3_0, local_t2p_l6782_4b3eb3d749_1, local_t2p_l6783_b335603ffc_2,)) as _roots:
        try:
            try:
                local_t2p_l6784_8d8cc91eef_3 = _roots.bind(_Cell(None, False))
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l6785_c8540cd477_4 = _roots.bind(_Cell(None, False))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_6 = local_t2p_l6782_4b3eb3d749_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l6783_b335603ffc_2.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(local_t2p_l6784_8d8cc91eef_3)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _roots.keep(local_t2p_l6785_c8540cd477_4)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_document_owner_ts_t2p_sta_0275814abe(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = value_15.clone() if value_15 is not None else None
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture2.get()
                        value_21 = _Cell(value_20)
                        return value_14(value_17, value_19, value_21)
                    return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_0275814abe, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_0275814abe), (state, capture0, capture1, capture2,))
                value_22 = _roots.keep(value_14(value_9, value_11, value_13))
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_fa4cf24912(state, value_7, value_23)
                _roots.operands[-1].append(value_24)
                local_t2p_l6786_37456cbd10_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                value_26 = local_t2p_l6781_354a4ac9a3_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l6786_37456cbd10_24.get()
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_c674e49ed7(state, value_28, value_33)
                _roots.operands[-1].append(value_34)
                local_t2p_l6784_8d8cc91eef_3.value = value_34
            with _roots.heap.statement_context:
                value_35 = local_t2p_l6784_8d8cc91eef_3.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_e524ba1e0b93.fn_t2p_rt_browser_errors_ts_jsBrowserErrors_f77172558a(state, value_36)
                _roots.operands[-1].append(value_37)
                local_t2p_l6787_aa661f5638_37 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                value_39 = local_t2p_l6786_37456cbd10_24.get()
                _roots.operands[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _roots.operands[-1].append(value_40)
                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                _roots.operands[-1].append(value_41)
                value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                value_43 = value_42 == 6
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l6786_37456cbd10_24.get()
                    _roots.operands[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _roots.operands[-1].append(value_46)
                    value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                    _roots.operands[-1].append(value_47)
                    if value_47.tag != 6:
                        raise PortableFault(1, None)
                    value_48 = value_47._read(0)
                    _roots.operands[-1].append(value_48)
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    _roots.operands[-1].append(value_49)
                    value_50 = (value_49._fields[5].get() if value_49._addressed & (1 << 5) else value_49._fields[5])
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_798546d244897c(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = value_51.tag
                    value_53 = value_52 == 33
                    value_44 = value_53
                if value_44:
                    with _roots.heap.scope_context:
                        try:
                            value_54 = local_t2p_l6786_37456cbd10_24.get()
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54.get()
                            value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                            if value_56.tag != 6:
                                raise PortableFault(1, None)
                            value_57 = value_56._read(0)
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57.get()
                            value_59 = (value_58._fields[5].get() if value_58._addressed & (1 << 5) else value_58._fields[5])
                            value_60 = _storage._copy_798546d244897c(value_59, False)
                            local_t2p_l6788_8d1a899eb0_60 = _roots.bind(_Cell(value_60))
                        finally:
                            _roots.heap.poll()
                        try:
                            value_62 = None
                            try:
                                value_64 = local_t2p_l6786_37456cbd10_24.get()
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                                if value_66.tag != 6:
                                    raise PortableFault(1, None)
                                value_67 = value_66._read(0)
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                value_63 = value_68
                            except PortableFault as value_69:
                                value_62 = value_69
                                value_63 = None
                            value_70 = local_t2p_l6788_8d1a899eb0_60.get()
                            if value_70.tag != 33:
                                raise PortableFault(1, None)
                            value_71 = value_70.cells[0].get()
                            value_72 = _Cell(value_71)
                            value_73 = local_t2p_l6787_aa661f5638_37.get()
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                            value_76 = _storage._copy_477cc2338fb90c(value_75, False)
                            value_77 = _Cell(value_76)
                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(33, [value_72, value_77])
                            if value_62 is not None:
                                raise value_62
                            value_63._cell(5).value = _storage._store_798546d244897c(value_63._cell(5).value, value_78)
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_79 = local_t2p_l6784_8d8cc91eef_3.get()
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(0.0)
                _roots.operands[-1].append(value_81)
                value_82 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_80, value_81)
                _roots.operands[-1].append(value_82)
                local_t2p_l6789_c6459b6493_82 = _roots.bind(_Cell(value_82))
            with _roots.heap.statement_context:
                value_84 = local_t2p_l6784_8d8cc91eef_3.get()
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l6786_37456cbd10_24.get()
                _roots.operands[-1].append(value_86)
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86.get()
                _roots.operands[-1].append(value_87)
                value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                _roots.operands[-1].append(value_88)
                value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_d66f9c72f0(state, value_85, value_90)
            with _roots.heap.statement_context:
                value_92 = local_t2p_l6786_37456cbd10_24.get()
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = local_t2p_l6789_c6459b6493_82.get()
                _roots.operands[-1].append(value_94)
                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_3c1dcee8f9(state, value_93, value_96)
            with _roots.heap.statement_context:
                value_98 = local_t2p_l6784_8d8cc91eef_3.get()
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = local_t2p_l6786_37456cbd10_24.get()
                _roots.operands[-1].append(value_100)
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _roots.operands[-1].append(value_101)
                value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                _roots.operands[-1].append(value_102)
                value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = local_t2p_l6782_4b3eb3d749_1.get()
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = local_t2p_l6786_37456cbd10_24.get()
                _roots.operands[-1].append(value_107)
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _roots.operands[-1].append(value_108)
                value_109 = (value_108._fields[3].get() if value_108._addressed & (1 << 3) else value_108._fields[3])
                _roots.operands[-1].append(value_109)
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, value_99, value_104, value_106, value_110)
                _roots.operands[-1].append(value_111)
                local_t2p_l6790_b871c60107_111 = _roots.bind(_Cell(value_111))
            with _roots.heap.statement_context:
                value_113 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_113)
                value_114 = _Cell(value_113)
                _roots.operands[-1].append(value_114)
                value_115 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab(state, value_114)
                _roots.operands[-1].append(value_115)
                local_t2p_l6785_c8540cd477_4.value = value_115
            with _roots.heap.statement_context:
                value_116 = local_t2p_l6784_8d8cc91eef_3.get()
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_e359641629(state, value_117)
                _roots.operands[-1].append(value_118)
                local_t2p_l6791_26c51cb836_118 = _roots.bind(_Cell(value_118))
            with _roots.heap.statement_context:
                value_120 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = unit_e956c8cc423e.fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c(state, value_121)
                _roots.operands[-1].append(value_122)
                local_t2p_l6792_0ed0ad922a_122 = _roots.bind(_Cell(value_122))
            with _roots.heap.statement_context:
                value_124 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_124)
                value_125 = _Cell(value_124)
                _roots.operands[-1].append(value_125)
                value_126 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_e1aba513ff(state, value_125)
                _roots.operands[-1].append(value_126)
                local_t2p_l6793_1c0e22e31b_126 = _roots.bind(_Cell(value_126))
            with _roots.heap.statement_context:
                value_128 = local_t2p_l6784_8d8cc91eef_3.get()
                _roots.operands[-1].append(value_128)
                value_129 = _Cell(value_128)
                _roots.operands[-1].append(value_129)
                value_130 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_6f0c7af988(state, value_129)
            with _roots.heap.statement_context:
                value_131 = local_t2p_l6784_8d8cc91eef_3.get()
                _roots.operands[-1].append(value_131)
                value_132 = _Cell(value_131)
                _roots.operands[-1].append(value_132)
                value_133 = unit_4f1e510ba41f.fn_t2p_rt_browser_html_attributes_ts_jsBrow_e6acf59f7f(state, value_132)
            with _roots.heap.statement_context:
                value_134 = local_t2p_l6781_354a4ac9a3_0.get()
                _roots.operands[-1].append(value_134)
                value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                _roots.operands[-1].append(value_135)
                value_136 = _Cell(value_135)
                _roots.operands[-1].append(value_136)
                value_137 = _Cell("images")
                _roots.operands[-1].append(value_137)
                value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_136, value_137)
                _roots.operands[-1].append(value_138)
                local_t2p_l6794_9d541281ad_138 = _roots.bind(_Cell(value_138))
            with _roots.heap.statement_context:
                value_140 = local_t2p_l6794_9d541281ad_138.get()
                _roots.operands[-1].append(value_140)
                value_141 = _storage._read_tag_37f69ecb266d05(value_140, _roots.operands[-1])
                value_142 = value_141 != 0
                if value_142:
                    with _roots.heap.statement_context:
                        value_143 = local_t2p_l6785_c8540cd477_4.get()
                        _roots.operands[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _roots.operands[-1].append(value_144)
                        value_145 = local_t2p_l6794_9d541281ad_138.get()
                        _roots.operands[-1].append(value_145)
                        value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                        _roots.operands[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _roots.operands[-1].append(value_147)
                        value_148 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651(state, value_144, value_147)
                else:
                    pass
            with _roots.heap.statement_context:
                value_149 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_149)
                value_150 = _Cell(value_149)
                _roots.operands[-1].append(value_150)
                value_151 = unit_bc7c2d5d6e50.fn_t2p_rt_browser_abort_ts_jsBrowserAbort_2_f617b8fcd5(state, value_150)
                _roots.operands[-1].append(value_151)
                local_t2p_l6795_df4334e230_151 = _roots.bind(_Cell(value_151))
            with _roots.heap.statement_context:
                value_153 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_153)
                value_154 = _Cell(value_153)
                _roots.operands[-1].append(value_154)
                value_155 = unit_71a37082c37b.fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c(state, value_154)
                _roots.operands[-1].append(value_155)
                local_t2p_l6796_547191277e_155 = _roots.bind(_Cell(value_155))
            with _roots.heap.statement_context:
                value_157 = local_t2p_l6796_547191277e_155.get()
                _roots.operands[-1].append(value_157)
                value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                _roots.operands[-1].append(value_158)
                value_159 = _Cell(value_158)
                _roots.operands[-1].append(value_159)
                value_160 = _Cell("now")
                _roots.operands[-1].append(value_160)
                value_161 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_159, value_160)
                _roots.operands[-1].append(value_161)
                local_t2p_l6797_f5531b80ba_161 = _roots.bind(_Cell(value_161))
            with _roots.heap.statement_context:
                value_163 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_163)
                value_164 = _Cell(value_163)
                _roots.operands[-1].append(value_164)
                value_165 = unit_59be8ace6a66.fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0(state, value_164)
                _roots.operands[-1].append(value_165)
                local_t2p_l6798_1d89beda96_165 = _roots.bind(_Cell(value_165))
            with _roots.heap.statement_context:
                value_167 = _roots.keep(None)
                try:
                    value_169 = local_t2p_l6798_1d89beda96_165.get()
                    _roots.operands[-1].append(value_169)
                    if value_169 is None:
                        raise PortableFault(1, None)
                    value_170 = value_169.get()
                    _roots.operands[-1].append(value_170)
                    value_168 = value_170
                except PortableFault as value_171:
                    value_167 = value_171
                    value_168 = None
                value_172 = local_t2p_l6796_547191277e_155.get()
                _roots.operands[-1].append(value_172)
                value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                _roots.operands[-1].append(value_173)
                value_174 = _Cell(value_173)
                _roots.operands[-1].append(value_174)
                value_175 = local_t2p_l6797_f5531b80ba_161.get()
                _roots.operands[-1].append(value_175)
                value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                _roots.operands[-1].append(value_176)
                value_177 = _Cell(value_176)
                _roots.operands[-1].append(value_177)
                def value_178(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_document_owner_ts_t2p_sta_ca4a7e33f3(state, capture0, capture1)
                    def clone():
                        value_179 = capture0.get()
                        value_180 = _storage._copy_37f69ecb266d05(value_179, True)
                        value_181 = _Cell(value_180)
                        value_182 = capture1.get()
                        value_183 = _storage._copy_37f69ecb266d05(value_182, True)
                        value_184 = _Cell(value_183)
                        return value_178(value_181, value_184)
                    return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_ca4a7e33f3, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_ca4a7e33f3), (state, capture0, capture1,))
                value_185 = _roots.keep(value_178(value_174, value_177))
                if value_167 is not None:
                    raise value_167
                value_168._cell(6).value = value_185
            with _roots.heap.statement_context:
                value_186 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_186)
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = unit_391e4fe6e26f.fn_t2p_rt_browser_navigator_ts_jsBrowserNav_c41202ad48(state, value_187)
                _roots.operands[-1].append(value_188)
            with _roots.heap.statement_context:
                value_189 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_189)
                value_190 = _Cell(value_189)
                _roots.operands[-1].append(value_190)
                value_191 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_1aab58d365(state, value_190)
                _roots.operands[-1].append(value_191)
                local_t2p_l6799_fe4a9e0b5e_191 = _roots.bind(_Cell(value_191))
            with _roots.heap.statement_context:
                value_193 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_193)
                value_194 = _Cell(value_193)
                _roots.operands[-1].append(value_194)
                value_195 = unit_42b3f9be1e8e.fn_t2p_rt_browser_style_ts_jsBrowserStyles__ac661508ab(state, value_194)
                _roots.operands[-1].append(value_195)
                local_t2p_l6800_c396e44ceb_195 = _roots.bind(_Cell(value_195))
            with _roots.heap.statement_context:
                value_197 = local_t2p_l6786_37456cbd10_24.get()
                _roots.operands[-1].append(value_197)
                value_198 = _Cell(value_197)
                _roots.operands[-1].append(value_198)
                value_199 = local_t2p_l6790_b871c60107_111.get()
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(value_199)
                _roots.operands[-1].append(value_200)
                value_201 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_8cac8710b1(state, value_198, value_200)
                _roots.operands[-1].append(value_201)
                local_t2p_l6801_ba615b8c0e_201 = _roots.bind(_Cell(value_201))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_203 = _Vector([], 0)
                        local_t2p_l6802_53e280e717_203 = _roots.bind(_Cell(value_203))
                    finally:
                        _roots.heap.poll()
                    value_205 = _roots.keep(local_t2p_l6802_53e280e717_203)
                    value_206 = _roots.keep(value_205)
                local_t2p_l6803_f693a8db24_206 = _roots.bind(_Cell(value_206))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_208 = _Vector([], 0)
                        local_t2p_l6804_82fd8cc327_208 = _roots.bind(_Cell(value_208))
                    finally:
                        _roots.heap.poll()
                    value_210 = _roots.keep(local_t2p_l6804_82fd8cc327_208)
                    value_211 = _roots.keep(value_210)
                local_t2p_l6805_a99046025e_211 = _roots.bind(_Cell(value_211))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_213 = local_t2p_l6786_37456cbd10_24.get()
                        _roots.operands[-1].append(value_213)
                        value_214 = local_t2p_l6784_8d8cc91eef_3.get()
                        _roots.operands[-1].append(value_214)
                        value_215 = local_t2p_l6789_c6459b6493_82.get()
                        _roots.operands[-1].append(value_215)
                        value_216 = _storage._copy_37f69ecb266d05(value_215, False)
                        _roots.operands[-1].append(value_216)
                        value_217 = local_t2p_l6790_b871c60107_111.get()
                        _roots.operands[-1].append(value_217)
                        value_218 = local_t2p_l6787_aa661f5638_37.get()
                        _roots.operands[-1].append(value_218)
                        value_219 = local_t2p_l6799_fe4a9e0b5e_191.get()
                        _roots.operands[-1].append(value_219)
                        value_220 = local_t2p_l6803_f693a8db24_206.get()
                        _roots.operands[-1].append(value_220)
                        value_221 = local_t2p_l6785_c8540cd477_4.get()
                        _roots.operands[-1].append(value_221)
                        value_222 = local_t2p_l6791_26c51cb836_118.get()
                        _roots.operands[-1].append(value_222)
                        value_223 = local_t2p_l6792_0ed0ad922a_122.get()
                        _roots.operands[-1].append(value_223)
                        value_224 = local_t2p_l6793_1c0e22e31b_126.get()
                        _roots.operands[-1].append(value_224)
                        value_225 = local_t2p_l6798_1d89beda96_165.get()
                        _roots.operands[-1].append(value_225)
                        value_226 = local_t2p_l6805_a99046025e_211.get()
                        _roots.operands[-1].append(value_226)
                        value_227 = local_t2p_l6801_ba615b8c0e_201.get()
                        _roots.operands[-1].append(value_227)
                        value_228 = _roots.keep(local_t2p_l6784_8d8cc91eef_3)
                        value_229 = _Cell(value_228)
                        _roots.operands[-1].append(value_229)
                        value_230 = _roots.keep(local_t2p_l6785_c8540cd477_4)
                        value_231 = _Cell(value_230)
                        _roots.operands[-1].append(value_231)
                        value_232 = local_t2p_l6790_b871c60107_111.get()
                        _roots.operands[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _roots.operands[-1].append(value_233)
                        value_234 = local_t2p_l6791_26c51cb836_118.get()
                        _roots.operands[-1].append(value_234)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        value_236 = local_t2p_l6792_0ed0ad922a_122.get()
                        _roots.operands[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _roots.operands[-1].append(value_237)
                        value_238 = local_t2p_l6793_1c0e22e31b_126.get()
                        _roots.operands[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _roots.operands[-1].append(value_239)
                        value_240 = local_t2p_l6795_df4334e230_151.get()
                        _roots.operands[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _roots.operands[-1].append(value_241)
                        value_242 = local_t2p_l6798_1d89beda96_165.get()
                        _roots.operands[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _roots.operands[-1].append(value_243)
                        value_244 = local_t2p_l6799_fe4a9e0b5e_191.get()
                        _roots.operands[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        value_246 = local_t2p_l6800_c396e44ceb_195.get()
                        _roots.operands[-1].append(value_246)
                        value_247 = _Cell(value_246)
                        _roots.operands[-1].append(value_247)
                        value_248 = local_t2p_l6801_ba615b8c0e_201.get()
                        _roots.operands[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _roots.operands[-1].append(value_249)
                        value_250 = local_t2p_l6803_f693a8db24_206.get()
                        _roots.operands[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _roots.operands[-1].append(value_251)
                        value_252 = local_t2p_l6805_a99046025e_211.get()
                        _roots.operands[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _roots.operands[-1].append(value_253)
                        def value_254(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12):
                            def invoke():
                                return fn_t2p_rt_browser_document_owner_ts_t2p_sta_f8cde8ee70(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12)
                            def clone():
                                value_255 = capture0.get()
                                value_256 = _Cell(value_255)
                                value_257 = capture1.get()
                                value_258 = _Cell(value_257)
                                value_259 = capture2.get()
                                value_260 = _Cell(value_259)
                                value_261 = capture3.get()
                                value_262 = _Cell(value_261)
                                value_263 = capture4.get()
                                value_264 = _Cell(value_263)
                                value_265 = capture5.get()
                                value_266 = _Cell(value_265)
                                value_267 = capture6.get()
                                value_268 = _Cell(value_267)
                                value_269 = capture7.get()
                                value_270 = _Cell(value_269)
                                value_271 = capture8.get()
                                value_272 = _Cell(value_271)
                                value_273 = capture9.get()
                                value_274 = _Cell(value_273)
                                value_275 = capture10.get()
                                value_276 = _Cell(value_275)
                                value_277 = capture11.get()
                                value_278 = _Cell(value_277)
                                value_279 = capture12.get()
                                value_280 = _Cell(value_279)
                                return value_254(value_256, value_258, value_260, value_262, value_264, value_266, value_268, value_270, value_272, value_274, value_276, value_278, value_280)
                            return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_f8cde8ee70, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_f8cde8ee70), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12,))
                        value_281 = _roots.keep(value_254(value_229, value_231, value_233, value_235, value_237, value_239, value_241, value_243, value_245, value_247, value_249, value_251, value_253))
                        value_282 = _roots.keep(Type_t2p_rt_browser_document_owner_ts_JsBrows_fae190f17b(value_213, value_214, value_216, value_217, value_218, value_219, value_220, value_221, value_222, value_223, value_224, value_225, value_226, value_227, value_281))
                        local_t2p_l6806_ca46072295_282 = _roots.bind(_Cell(value_282))
                    value_284 = _roots.keep(local_t2p_l6806_ca46072295_282)
                    value_285 = _roots.keep(value_284)
                _roots.operands[0].append(value_285)
                return value_285
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_dfebaaa130 = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_dfebaaa130(state, local_t2p_l6807_a4d7f47e20_0, local_t2p_l6808_87d40909a6_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_dfebaaa130"
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_dfebaaa130, unit_4e0e3de72375, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_dfebaaa130:
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_dfebaaa130 = True
    with state._heap.frame(state, (local_t2p_l6807_a4d7f47e20_0, local_t2p_l6808_87d40909a6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6807_a4d7f47e20_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = _roots.keep(len(value_6.cells))
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = value_9 != 0.0
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("t2p: browser media environment is already installed")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
                        _roots.operands[-1].append(value_12)
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l6807_a4d7f47e20_0.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l6808_87d40909a6_1.get()
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e(state, value_16, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l6809_a453298f2a_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l6807_a4d7f47e20_0.get()
                _roots.operands[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _roots.operands[-1].append(value_22)
                value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l6809_a453298f2a_19.get()
                _roots.operands[-1].append(value_25)
                value_26 = _roots.keep(value_24.capacity)
                try:
                    value_24.cells.append(_Cell(value_25))
                    value_27 = _roots.keep(len(value_24.cells))
                    value_24.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_24.capacity != value_26:
                        value_24.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_28 = local_t2p_l6809_a453298f2a_19.get()
                _roots.operands[0].append(value_28)
                return value_28
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0275814abe = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0275814abe(state, local_t2p_l6810_c1a854c1f2_0, local_t2p_l6811_64d30caa9b_1, local_t2p_l6812_49004186e3_2, local_t2p_l6813_7708a5b4cc_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0275814abe"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0275814abe, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0275814abe:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0275814abe = True
    with state._heap.frame(state, (local_t2p_l6810_c1a854c1f2_0, local_t2p_l6811_64d30caa9b_1, local_t2p_l6812_49004186e3_2, local_t2p_l6813_7708a5b4cc_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6813_7708a5b4cc_3.get()
                value_6 = value_5 == "Image"
                if value_6:
                    try:
                        value_7 = local_t2p_l6812_49004186e3_2.get()
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[0].append(value_11)
                        return value_11
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6814_120dcfa35e_11 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l6814_120dcfa35e_11
                            value_14 = local_t2p_l6811_64d30caa9b_1.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_13 < value_21
                            value_23 = value_22
                        finally:
                            _roots.heap.poll()
                        if not value_23:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l6811_64d30caa9b_1.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = local_t2p_l6814_120dcfa35e_11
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
                                value_33 = local_t2p_l6813_7708a5b4cc_3.get()
                                value_34 = value_32 == value_33
                                if value_34:
                                    with _roots.heap.statement_context:
                                        value_35 = local_t2p_l6811_64d30caa9b_1.get()
                                        _roots.operands[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _roots.operands[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _roots.operands[-1].append(value_37)
                                        value_38 = local_t2p_l6813_7708a5b4cc_3.get()
                                        value_39 = _Cell(value_38)
                                        _roots.operands[-1].append(value_39)
                                        value_40 = _Cell(False)
                                        _roots.operands[-1].append(value_40)
                                        value_41 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_37, value_39, value_40)
                                        _roots.operands[-1].append(value_41)
                                        _roots.operands[0].append(value_41)
                                        return value_41
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_42 = local_t2p_l6814_120dcfa35e_11
                                value_43 = value_42 + 1.0
                                local_t2p_l6814_120dcfa35e_11 = value_43
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_44 = local_t2p_l6810_c1a854c1f2_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l6813_7708a5b4cc_3.get()
                if value_44 is None:
                    raise PortableFault(1, None)
                value_46 = value_44.invoke(value_45)
                _roots.operands[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ca4a7e33f3 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_ca4a7e33f3(state, local_t2p_l6815_0b981bce99_0, local_t2p_l6816_7529567886_1) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_ca4a7e33f3"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ca4a7e33f3, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ca4a7e33f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ca4a7e33f3 = True
    with state._heap.frame(state, (local_t2p_l6815_0b981bce99_0, local_t2p_l6816_7529567886_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6816_7529567886_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6815_0b981bce99_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l6817_2fe45827bb_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l6817_2fe45827bb_9)
                    value_12 = _roots.keep(value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_5, value_8, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l6818_243a5d8203_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l6818_243a5d8203_14.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 == 3
                if value_18:
                    try:
                        value_19 = local_t2p_l6818_243a5d8203_14.get()
                        if value_19.tag != 3:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        value_21 = value_20 * 1000.0
                        local_t2p_l6819_bb07bc6744_21 = value_21
                    finally:
                        _roots.heap.poll()
                    try:
                        value_23 = local_t2p_l6819_bb07bc6744_21
                        value_24 = local_t2p_l6819_bb07bc6744_21
                        if 1.0 == 0.0:
                            value_25 = float('nan')
                        else:
                            try:
                                value_25 = math.fmod(value_24, 1.0)
                            except ValueError:
                                value_25 = float('nan')
                        value_26 = value_23 - value_25
                        if 1000.0 == 0.0:
                            value_27 = float('nan') if value_26 == 0.0 or math.isnan(value_26) else math.copysign(float('inf'), value_26 * math.copysign(1.0, 1000.0))
                        else:
                            value_27 = value_26 / 1000.0
                        return value_27
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = _Cell("t2p: original document clock did not return a number")
                _roots.operands[-1].append(value_28)
                value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_28)
                _roots.operands[-1].append(value_29)
            try:
                return 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f8cde8ee70 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_f8cde8ee70(state, local_t2p_l6820_6a3d3c128f_0, local_t2p_l6821_1eaa99e19c_1, local_t2p_l6822_aa0f9aacb9_2, local_t2p_l6823_91562e375a_3, local_t2p_l6824_ca104b7fde_4, local_t2p_l6825_d96861518c_5, local_t2p_l6826_c23bd00ae7_6, local_t2p_l6827_f977132f52_7, local_t2p_l6828_596c9e205f_8, local_t2p_l6829_005a089469_9, local_t2p_l6830_211b71c97b_10, local_t2p_l6831_ce62b7d49a_11, local_t2p_l6832_5570d807cd_12) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_f8cde8ee70"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f8cde8ee70, unit_1724ceb56ad6, unit_42b3f9be1e8e, unit_4e0e3de72375, unit_5194114b9483, unit_51fda80c043a, unit_58fc1b143dd3, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_bc7c2d5d6e50, unit_c5355aa02fa6, unit_e90ebee151f7, unit_e956c8cc423e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f8cde8ee70:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_style_8e3493ecee as unit_42b3f9be1e8e
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_abort_3d53a5b540 as unit_bc7c2d5d6e50
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        from pcc_web.runtime.units.runtime_source import browser_handlers_00d7e8a2c6 as unit_e956c8cc423e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f8cde8ee70 = True
    with state._heap.frame(state, (local_t2p_l6820_6a3d3c128f_0, local_t2p_l6821_1eaa99e19c_1, local_t2p_l6822_aa0f9aacb9_2, local_t2p_l6823_91562e375a_3, local_t2p_l6824_ca104b7fde_4, local_t2p_l6825_d96861518c_5, local_t2p_l6826_c23bd00ae7_6, local_t2p_l6827_f977132f52_7, local_t2p_l6828_596c9e205f_8, local_t2p_l6829_005a089469_9, local_t2p_l6830_211b71c97b_10, local_t2p_l6831_ce62b7d49a_11, local_t2p_l6832_5570d807cd_12,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_14 = local_t2p_l6830_211b71c97b_10.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_85563a8c36(state, value_15)
            with _roots.heap.statement_context:
                value_17 = _roots.keep(None)
                try:
                    value_19 = local_t2p_l6820_6a3d3c128f_0.get()
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _roots.operands[-1].append(value_21)
                    value_18 = value_21
                except PortableFault as value_22:
                    value_17 = value_22
                    value_18 = None
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_23)
                if value_17 is not None:
                    raise value_17
                value_18._cell(6).value = _storage._store_37f69ecb266d05(value_18._cell(6).value, value_23)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6833_e4e0868792_23 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l6833_e4e0868792_23
                            value_26 = local_t2p_l6832_5570d807cd_12.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            _roots.heap.poll()
                        if not value_32:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_33 = _roots.keep(None)
                                try:
                                    value_35 = local_t2p_l6832_5570d807cd_12.get()
                                    _roots.operands[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = local_t2p_l6833_e4e0868792_23
                                    value_38 = _roots.keep(value_37)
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
                                    _roots.operands[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _roots.operands[-1].append(value_41)
                                    value_34 = value_41
                                except PortableFault as value_42:
                                    value_33 = value_42
                                    value_34 = None
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = _Vector([], 0)
                                        local_t2p_l6834_27c2f6f4a2_43 = _roots.bind(_Cell(value_43))
                                    finally:
                                        _roots.heap.poll()
                                    value_45 = _roots.keep(local_t2p_l6834_27c2f6f4a2_43)
                                    value_46 = _roots.keep(value_45)
                                if value_33 is not None:
                                    raise value_33
                                value_34._cell(3).value = value_46
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_47 = local_t2p_l6833_e4e0868792_23
                                value_48 = value_47 + 1.0
                                local_t2p_l6833_e4e0868792_23 = value_48
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_49 = local_t2p_l6827_f977132f52_7.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsBrow_343abe02d4(state, value_50)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l6825_d96861518c_5.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_93baf9b1f6(state, value_53)
            with _roots.heap.statement_context:
                value_55 = local_t2p_l6824_ca104b7fde_4.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_e956c8cc423e.fn_t2p_rt_browser_handlers_ts_jsBrowserHand_03507f5611(state, value_56)
            with _roots.heap.statement_context:
                value_58 = local_t2p_l6823_91562e375a_3.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_5d06246a37(state, value_59)
            with _roots.heap.statement_context:
                value_61 = local_t2p_l6821_1eaa99e19c_1.get()
                _roots.operands[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7(state, value_63)
            with _roots.heap.statement_context:
                value_65 = local_t2p_l6828_596c9e205f_8.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPortsRe_95f13c6373(state, value_66)
            with _roots.heap.statement_context:
                value_68 = local_t2p_l6829_005a089469_9.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = unit_42b3f9be1e8e.fn_t2p_rt_browser_style_ts_jsBrowserStylesR_eff859355f(state, value_69)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6835_b282450e60_70 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_72 = local_t2p_l6835_b282450e60_70
                            value_73 = local_t2p_l6831_ce62b7d49a_11.get()
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            value_75 = len(value_74.cells)
                            value_76 = int(value_75) & ((1 << 64) - 1)
                            value_77 = float(value_76)
                            value_78 = value_72 < value_77
                            value_79 = value_78
                        finally:
                            _roots.heap.poll()
                        if not value_79:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_80 = local_t2p_l6831_ce62b7d49a_11.get()
                                _roots.operands[-1].append(value_80)
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80.get()
                                _roots.operands[-1].append(value_81)
                                value_82 = local_t2p_l6835_b282450e60_70
                                value_83 = _roots.keep(value_82)
                                if math.isnan(value_83):
                                    value_83 = 0
                                elif math.isinf(value_83):
                                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                                else:
                                    value_83 = int(value_83)
                                value_84 = int(value_83) & ((1 << 64) - 1)
                                if value_84 < 0 or value_84 >= len(value_81.cells):
                                    raise PortableFault(1, None)
                                value_85 = value_81.cells[value_84].get()
                                _roots.operands[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _roots.operands[-1].append(value_86)
                                value_87 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMediaRe_bdb79ba1fb(state, value_86)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_88 = local_t2p_l6835_b282450e60_70
                                value_89 = value_88 + 1.0
                                local_t2p_l6835_b282450e60_70 = value_89
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_90 = local_t2p_l6826_c23bd00ae7_6.get()
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = unit_bc7c2d5d6e50.fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_b986a924d0(state, value_91)
            with _roots.heap.statement_context:
                value_93 = local_t2p_l6822_aa0f9aacb9_2.get()
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad(state, value_94)
            return None
        except _Return as returned:
            return returned.value
