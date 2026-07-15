"""配置解析器"""

import yaml
import json
from pathlib import Path
from typing import Dict, Any
from ..models import (
    TIAConfig, ControlParameter, AlarmConfig, OutputConfig,
    DataType, ParameterType, ControlMode, AlarmLevel
)


class ConfigParser:
    """配置文件解析器"""
    
    def parse_file(self, file_path: str) -> TIAConfig:
        """从文件解析配置"""
        path = Path(file_path)
        
        if path.suffix.lower() == '.yaml' or path.suffix.lower() == '.yml':
            return self._parse_yaml(file_path)
        elif path.suffix.lower() == '.json':
            return self._parse_json(file_path)
        else:
            raise ValueError(f"不支持的文件格式: {path.suffix}")
    
    def _parse_yaml(self, file_path: str) -> TIAConfig:
        """解析YAML配置"""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
        return self._build_config(data)
    
    def _parse_json(self, file_path: str) -> TIAConfig:
        """解析JSON配置"""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return self._build_config(data)
    
    def _build_config(self, data: Dict[str, Any]) -> TIAConfig:
        """从字典构建配置对象"""
        config = TIAConfig(
            project_name=data.get('project_name', 'Untitled'),
            version=data.get('version', '1.0'),
            author=data.get('author', ''),
            description=data.get('description', ''),
            control_mode=ControlMode(data.get('control_mode', 'AUTO')),
            loop_time=data.get('loop_time', 0.1),
            enable_redundancy=data.get('enable_redundancy', False),
            enable_diagnostics=data.get('enable_diagnostics', True),
            mcp_path=data.get('mcp_path', ''),
            mcp_license_key=data.get('mcp_license_key', ''),
        )
        
        # 解析参数
        for param_data in data.get('parameters', []):
            param = self._parse_parameter(param_data)
            config.add_parameter(param)
        
        # 解析告警
        for alarm_data in data.get('alarms', []):
            alarm = self._parse_alarm(alarm_data)
            config.add_alarm(alarm)
        
        # 解析输出
        for output_data in data.get('outputs', []):
            output = self._parse_output(output_data)
            config.add_output(output)
        
        # 设置自定义属性
        config.custom_properties = data.get('custom_properties', {})
        
        return config
    
    @staticmethod
    def _parse_parameter(data: Dict[str, Any]) -> ControlParameter:
        """解析参数"""
        return ControlParameter(
            name=data.get('name', ''),
            data_type=DataType(data.get('data_type', 'REAL')),
            param_type=ParameterType(data.get('param_type', 'INPUT')),
            default_value=data.get('default_value'),
            description=data.get('description', ''),
            min_value=data.get('min_value'),
            max_value=data.get('max_value'),
            unit=data.get('unit', ''),
            retention=data.get('retention', False),
        )
    
    @staticmethod
    def _parse_alarm(data: Dict[str, Any]) -> AlarmConfig:
        """解析告警"""
        return AlarmConfig(
            alarm_id=data.get('alarm_id', 0),
            alarm_name=data.get('alarm_name', ''),
            condition=data.get('condition', ''),
            level=AlarmLevel(data.get('level', 'WARNING')),
            message=data.get('message', ''),
            enable=data.get('enable', True),
            action=data.get('action', ''),
        )
    
    @staticmethod
    def _parse_output(data: Dict[str, Any]) -> OutputConfig:
        """解析输出"""
        return OutputConfig(
            output_id=data.get('output_id', 0),
            output_name=data.get('output_name', ''),
            data_type=DataType(data.get('data_type', 'REAL')),
            value_expr=data.get('value_expr', ''),
            enabled=data.get('enabled', True),
        )
