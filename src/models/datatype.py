"""数据类型定义"""

from enum import Enum
from typing import Optional, Dict, Any


class DataType(str, Enum):
    """数据类型枚举"""
    BOOL = "BOOL"
    INT = "INT"
    DINT = "DINT"
    REAL = "REAL"
    STRING = "STRING"
    TIME = "TIME"


class ParameterType(str, Enum):
    """参数类型枚举"""
    INPUT = "INPUT"
    OUTPUT = "OUTPUT"
    INPUT_OUTPUT = "INPUT_OUTPUT"
    TEMP = "TEMP"
    STATIC = "STATIC"


class ControlMode(str, Enum):
    """控制模式"""
    MANUAL = "MANUAL"
    AUTO = "AUTO"
    HYBRID = "HYBRID"


class AlarmLevel(str, Enum):
    """告警级别"""
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"
