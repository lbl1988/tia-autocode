"""验证工具"""

import re
from typing import Tuple, Optional


def validate_parameter_name(name: str) -> Tuple[bool, Optional[str]]:
    """验证参数名称"""
    if not name:
        return False, "参数名称不能为空"
    
    if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', name):
        return False, "参数名称必须以字母或下划线开头，只包含字母、数字和下划线"
    
    if len(name) > 128:
        return False, "参数名称不能超过128个字符"
    
    return True, None


def validate_parameter_range(
    min_value: Optional[float],
    max_value: Optional[float],
    default_value: Optional[float] = None
) -> Tuple[bool, Optional[str]]:
    """验证参数范围"""
    if min_value is not None and max_value is not None:
        if min_value > max_value:
            return False, "最小值不能大于最大值"
    
    if default_value is not None:
        if min_value is not None and default_value < min_value:
            return False, f"默认值不能小于最小值({min_value})"
        if max_value is not None and default_value > max_value:
            return False, f"默认值不能大于最大值({max_value})"
    
    return True, None


def validate_expression(expr: str) -> Tuple[bool, Optional[str]]:
    """验证表达式"""
    if not expr:
        return False, "表达式不能为空"
    
    # 检查是否包含危险操作
    dangerous_keywords = ['import', 'exec', 'eval', '__', 'system']
    for keyword in dangerous_keywords:
        if keyword in expr.lower():
            return False, f"表达式包含不安全的操作: {keyword}"
    
    return True, None
