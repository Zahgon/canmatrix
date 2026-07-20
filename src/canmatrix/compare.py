# -*- coding: utf-8 -*-

import logging
import sys
import typing
from builtins import *

import attr

import canmatrix

logger = logging.getLogger(__name__)
ConfigDict = typing.Optional[typing.Mapping[str, typing.Union[str, bool]]]
WithAttribute = typing.TypeVar("WithAttribute", canmatrix.CanMatrix, canmatrix.Ecu, canmatrix.Frame, canmatrix.Signal)


@attr.s
class CompareResult:
    result = attr.ib(default=None)  # type: typing.Optional[str]    # any of equal, added, deleted, changed
    type = attr.ib(default=None)  # type: typing.Optional[str]      # db, ecu, frame, signal, signalGroup or attribute
    ref = attr.ib(default=None)  # type: typing.Any                 # reference to related object
    changes = attr.ib(default=None)  # type: typing.Optional[typing.List]
    _children = attr.ib(factory=list)  # type: typing.List[CompareResult]  # nested CompareResults

    def add_child(self, child):
        pass

    @property
    def children(self):  # type: () -> typing.List[CompareResult]
        pass


def propagate_changes(res):  # type: (CompareResult) -> int
    pass


def compare_db(db1, db2, ignore=None):
    pass


def compare_value_table(vt1, vt2):
    pass


def compare_signal_group(sg1, sg2):
    pass


def compare_define_list(d1list, d2list):
    pass


def compare_attributes(ele1, ele2, ignore=None):
    pass


def compare_ecu(ecu1, ecu2, ignore=None):
    pass


def compare_frame(f1, f2, ignore=None):
    pass


def compare_signal(s1, s2, ignore=None):
    pass


def dump_result(res, depth=0):
    pass
