"""数据模型模块"""

from .config import TIAConfig, ControlParameter, AlarmConfig, OutputConfig
from .datatype import DataType, ParameterType, ControlMode, AlarmLevel

__all__ = [
    "TIAConfig",
    "ControlParameter",
    "AlarmConfig",
    "OutputConfig",
    "DataType",
    "ParameterType",
    "ControlMode",
    "AlarmLevel",
]
