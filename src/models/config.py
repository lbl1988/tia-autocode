"""配置数据模型"""

from typing import Optional, List, Dict, Any
from dataclasses import dataclass, field
from .datatype import DataType, ParameterType, ControlMode, AlarmLevel


@dataclass
class ControlParameter:
    """控制参数"""
    name: str
    data_type: DataType
    param_type: ParameterType
    default_value: Optional[Any] = None
    description: str = ""
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    unit: str = ""
    retention: bool = False
    
    def validate(self) -> bool:
        """验证参数有效性"""
        if not self.name:
            raise ValueError("参数名不能为空")
        if self.min_value is not None and self.max_value is not None:
            if self.min_value > self.max_value:
                raise ValueError(f"最小值({self.min_value})不能大于最大值({self.max_value})")
        return True


@dataclass
class AlarmConfig:
    """告警配置"""
    alarm_id: int
    alarm_name: str
    condition: str
    level: AlarmLevel
    message: str
    enable: bool = True
    action: str = ""
    
    def validate(self) -> bool:
        """验证告警配置"""
        if not self.alarm_name:
            raise ValueError("告警名称不能为空")
        if not self.condition:
            raise ValueError("告警条件不能为空")
        return True


@dataclass
class OutputConfig:
    """输出配置"""
    output_id: int
    output_name: str
    data_type: DataType
    value_expr: str
    enabled: bool = True
    
    def validate(self) -> bool:
        """验证输出配置"""
        if not self.output_name:
            raise ValueError("输出名称不能为空")
        if not self.value_expr:
            raise ValueError("输出表达式不能为空")
        return True


@dataclass
class TIAConfig:
    """TIA V21完整配置"""
    project_name: str
    version: str = "1.0"
    author: str = ""
    description: str = ""
    
    # 控制参数
    parameters: List[ControlParameter] = field(default_factory=list)
    
    # 告警配置
    alarms: List[AlarmConfig] = field(default_factory=list)
    
    # 输出配置
    outputs: List[OutputConfig] = field(default_factory=list)
    
    # 控制模式
    control_mode: ControlMode = ControlMode.AUTO
    
    # 高级配置
    loop_time: float = 0.1  # 扫描周期，单位秒
    enable_redundancy: bool = False
    enable_diagnostics: bool = True
    mcp_path: str = ""
    mcp_license_key: str = ""
    
    # 自定义属性
    custom_properties: Dict[str, Any] = field(default_factory=dict)
    
    def validate(self) -> bool:
        """验证整个配置"""
        if not self.project_name:
            raise ValueError("项目名称不能为空")
        
        # 验证所有参数
        for param in self.parameters:
            param.validate()
        
        # 验证所有告警
        for alarm in self.alarms:
            alarm.validate()
        
        # 验证所有输出
        for output in self.outputs:
            output.validate()
        
        return True
    
    def add_parameter(self, param: ControlParameter) -> None:
        """添加参数"""
        param.validate()
        self.parameters.append(param)
    
    def add_alarm(self, alarm: AlarmConfig) -> None:
        """添加告警"""
        alarm.validate()
        self.alarms.append(alarm)
    
    def add_output(self, output: OutputConfig) -> None:
        """添加输出"""
        output.validate()
        self.outputs.append(output)
    
    def get_parameter(self, name: str) -> Optional[ControlParameter]:
        """获取参数"""
        for param in self.parameters:
            if param.name == name:
                return param
        return None
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            "project_name": self.project_name,
            "version": self.version,
            "author": self.author,
            "description": self.description,
            "control_mode": self.control_mode.value,
            "loop_time": self.loop_time,
            "enable_redundancy": self.enable_redundancy,
            "enable_diagnostics": self.enable_diagnostics,
            "mcp_path": self.mcp_path,
            "mcp_license_key": self.mcp_license_key,
            "parameters": [self._param_to_dict(p) for p in self.parameters],
            "alarms": [self._alarm_to_dict(a) for a in self.alarms],
            "outputs": [self._output_to_dict(o) for o in self.outputs],
            "custom_properties": self.custom_properties,
        }
    
    @staticmethod
    def _param_to_dict(param: ControlParameter) -> Dict[str, Any]:
        """参数转字典"""
        return {
            "name": param.name,
            "data_type": param.data_type.value,
            "param_type": param.param_type.value,
            "default_value": param.default_value,
            "description": param.description,
            "min_value": param.min_value,
            "max_value": param.max_value,
            "unit": param.unit,
            "retention": param.retention,
        }
    
    @staticmethod
    def _alarm_to_dict(alarm: AlarmConfig) -> Dict[str, Any]:
        """告警转字典"""
        return {
            "alarm_id": alarm.alarm_id,
            "alarm_name": alarm.alarm_name,
            "condition": alarm.condition,
            "level": alarm.level.value,
            "message": alarm.message,
            "enable": alarm.enable,
            "action": alarm.action,
        }
    
    @staticmethod
    def _output_to_dict(output: OutputConfig) -> Dict[str, Any]:
        """输出转字典"""
        return {
            "output_id": output.output_id,
            "output_name": output.output_name,
            "data_type": output.data_type.value,
            "value_expr": output.value_expr,
            "enabled": output.enabled,
        }
