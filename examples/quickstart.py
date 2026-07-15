"""快速开始示例"""

import sys
from pathlib import Path

# 添加src到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core import TIAConfigurator
from src.models import (
    TIAConfig, ControlParameter, AlarmConfig, OutputConfig,
    DataType, ParameterType, ControlMode, AlarmLevel
)


def example_basic():
    """基本示例"""
    print("=== TIA V21自动组态 - 基本示例 ===\n")
    
    # 创建新配置
    configurator = TIAConfigurator()
    configurator.create_config(
        project_name="温度控制系统",
        version="1.0.0",
        author="示例作者",
        description="一个简单的温度控制系统"
    )
    
    # 添加参数
    configurator.config.add_parameter(ControlParameter(
        name="setpoint",
        data_type=DataType.REAL,
        param_type=ParameterType.INPUT,
        description="目标温度",
        min_value=0.0,
        max_value=100.0,
        unit="°C",
        default_value=25.0
    ))
    
    configurator.config.add_parameter(ControlParameter(
        name="kp",
        data_type=DataType.REAL,
        param_type=ParameterType.INPUT,
        description="比例增益",
        default_value=1.0,
        unit=""
    ))
    
    configurator.config.add_parameter(ControlParameter(
        name="feedback",
        data_type=DataType.REAL,
        param_type=ParameterType.INPUT,
        description="温度反馈",
        min_value=0.0,
        max_value=100.0,
        unit="°C"
    ))
    
    # 添加输出
    configurator.config.add_output(OutputConfig(
        output_id=1,
        output_name="heat_output",
        data_type=DataType.REAL,
        value_expr="kp * (setpoint - feedback)",
        enabled=True
    ))
    
    # 添加告警
    configurator.config.add_alarm(AlarmConfig(
        alarm_id=1,
        alarm_name="过温度告警",
        condition="feedback > 95",
        level=AlarmLevel.ERROR,
        message="温度超过95°C，需要检查系统！",
        enable=True
    ))
    
    # 验证配置
    print("验证配置...")
    if configurator.validate():
        print("✓ 配置验证成功！\n")
    else:
        print("✗ 配置验证失败！\n")
        return
    
    # 显示配置摘要
    print("配置摘要:")
    summary = configurator.get_config_summary()
    for key, value in summary.items():
        print(f"  {key}: {value}")
    print()
    
    # 生成文档
    print("生成配置文档...")
    configurator.generate_documentation("examples/output/temperature_system_doc.md")
    print("✓ 文档已生成: examples/output/temperature_system_doc.md\n")
    
    # 生成STL代码
    print("生成STL代码...")
    configurator.generate_stl_code("examples/output/temperature_system.stl")
    print("✓ STL代码已生成: examples/output/temperature_system.stl\n")
    
    # 生成XML导出
    print("生成XML导出...")
    configurator.generate_xml_export("examples/output/temperature_system.xml")
    print("✓ XML导出已生成: examples/output/temperature_system.xml\n")
    
    # 导出配置
    print("导出配置为YAML...")
    configurator.export_config("examples/output/temperature_system_config.yaml")
    print("✓ 配置已导出: examples/output/temperature_system_config.yaml\n")


def example_advanced():
    """高级示例 - 复杂系统"""
    print("=== TIA V21自动组态 - 高级示例 ===")
    
    configurator = TIAConfigurator()
    configurator.create_config(
        project_name="PID控制系统",
        version="2.0.0",
        author="高级开发者",
        description="包含PID控制和诊断的高级系统"
    )
    
    # 配置系统参数
    config = configurator.config
    config.control_mode = ControlMode.HYBRID
    config.loop_time = 0.05
    config.enable_redundancy = True
    config.enable_diagnostics = True
    
    # 添加PID参数
    for param_name, param_desc, default in [
        ("kp", "比例系数", 1.0),
        ("ki", "积分系数", 0.5),
        ("kd", "微分系数", 0.1),
    ]:
        config.add_parameter(ControlParameter(
            name=param_name,
            data_type=DataType.REAL,
            param_type=ParameterType.INPUT,
            description=param_desc,
            default_value=default
        ))
    
    # 添加多个告警
    alarms_data = [
        (1, "系统故障", "error_flag == TRUE", AlarmLevel.CRITICAL, "系统检测到严重错误"),
        (2, "传感器故障", "sensor_error == TRUE", AlarmLevel.ERROR, "传感器读数异常"),
        (3, "输出超限", "output > max_limit", AlarmLevel.WARNING, "输出值超过最大限制"),
    ]
    
    for alarm_id, name, condition, level, message in alarms_data:
        config.add_alarm(AlarmConfig(
            alarm_id=alarm_id,
            alarm_name=name,
            condition=condition,
            level=level,
            message=message
        ))
    
    # 验证并生成
    if configurator.validate():
        print("✓ 高级配置验证成功\n")
        configurator.generate_documentation("examples/output/pid_system_doc.md")
        configurator.generate_stl_code("examples/output/pid_system.stl")
        print("✓ 高级系统代码已生成\n")


if __name__ == "__main__":
    # 创建输出目录
    Path("examples/output").mkdir(parents=True, exist_ok=True)
    
    # 运行示例
    example_basic()
    example_advanced()
    
    print("=" * 50)
    print("所有示例执行完成！")
    print("请查看 examples/output 目录下的生成文件。")
