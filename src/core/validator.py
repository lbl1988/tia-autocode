"""配置验证器"""

import logging
from typing import List, Tuple
from ..models import TIAConfig


logger = logging.getLogger(__name__)


class ConfigValidator:
    """配置验证器"""
    
    def validate(self, config: TIAConfig) -> bool:
        """验证配置"""
        errors = self.get_validation_errors(config)
        
        if errors:
            for error in errors:
                logger.error(f"验证错误: {error}")
            return False
        
        return True
    
    def get_validation_errors(self, config: TIAConfig) -> List[str]:
        """获取所有验证错误"""
        errors = []
        
        # 基本字段验证
        if not config.project_name:
            errors.append("项目名称不能为空")
        
        if config.loop_time <= 0:
            errors.append("扫描周期必须大于0")
        
        # 参数验证
        param_names = set()
        for i, param in enumerate(config.parameters):
            param_errors = self._validate_parameter(param, i)
            errors.extend(param_errors)
            
            if param.name in param_names:
                errors.append(f"参数名称重复: {param.name}")
            param_names.add(param.name)
        
        # 告警验证
        alarm_ids = set()
        for i, alarm in enumerate(config.alarms):
            alarm_errors = self._validate_alarm(alarm, i)
            errors.extend(alarm_errors)
            
            if alarm.alarm_id in alarm_ids:
                errors.append(f"告警ID重复: {alarm.alarm_id}")
            alarm_ids.add(alarm.alarm_id)
        
        # 输出验证
        output_ids = set()
        for i, output in enumerate(config.outputs):
            output_errors = self._validate_output(output, i)
            errors.extend(output_errors)
            
            if output.output_id in output_ids:
                errors.append(f"输出ID重复: {output.output_id}")
            output_ids.add(output.output_id)
        
        return errors
    
    @staticmethod
    def _validate_parameter(param, index: int) -> List[str]:
        """验证参数"""
        errors = []
        
        if not param.name:
            errors.append(f"参数{index}的名称不能为空")
        
        if param.min_value is not None and param.max_value is not None:
            if param.min_value > param.max_value:
                errors.append(f"参数{param.name}的最小值大于最大值")
        
        return errors
    
    @staticmethod
    def _validate_alarm(alarm, index: int) -> List[str]:
        """验证告警"""
        errors = []
        
        if not alarm.alarm_name:
            errors.append(f"告警{index}的名称不能为空")
        
        if not alarm.condition:
            errors.append(f"告警{alarm.alarm_name}的条件不能为空")
        
        if alarm.alarm_id < 0:
            errors.append(f"告警{alarm.alarm_name}的ID不能为负数")
        
        return errors
    
    @staticmethod
    def _validate_output(output, index: int) -> List[str]:
        """验证输出"""
        errors = []
        
        if not output.output_name:
            errors.append(f"输出{index}的名称不能为空")
        
        if not output.value_expr:
            errors.append(f"输出{output.output_name}的表达式不能为空")
        
        if output.output_id < 0:
            errors.append(f"输出{output.output_name}的ID不能为负数")
        
        return errors
