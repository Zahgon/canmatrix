# -*- coding: utf-8 -*-
import typing

RawValue = typing.Union[int, float]
PhysicalValue = typing.Any  # more than typing.Union[int, decimal.Decimal, float]
OptionalRawValue = typing.Optional[RawValue]
OptionalPhysicalValue = typing.Optional[PhysicalValue]
