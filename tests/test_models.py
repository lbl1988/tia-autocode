"""单元测试"""

import unittest
import sys
from pathlib import Path

# 添加src到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.models import (
    TIAConfig, ControlParameter, AlarmConfig, OutputConfig,
    DataType, ParameterType, ControlMode, AlarmLevel
)
from src.core import TIAConfigurator


class TestControlParameter(unittest.TestCase):
    """测试控制参数"""
    
    def test_valid_parameter(self):
        """测试有效参数"""
        param = ControlParameter(
            name="test_param",
            data_type=DataType.REAL,
            param_type=ParameterType.INPUT
        )
        self.assertTrue(param.validate())
    
    def test_invalid_parameter_name(self):
        """测试无效参数名"""
        param = ControlParameter(
            name="",
            data_type=DataType.REAL,
            param_type=ParameterType.INPUT
        )
        with self.assertRaises(ValueError):
            param.validate()
    
    def test_parameter_range(self):
        """测试参数范围"""
        param = ControlParameter(
            name="test",
            data_type=DataType.REAL,
            param_type=ParameterType.INPUT,
            min_value=10.0,
            max_value=5.0  # 无效：最小值大于最大值
        )
        with self.assertRaises(ValueError):
            param.validate()


class TestAlarmConfig(unittest.TestCase):
    """测试告警配置"""
    
    def test_valid_alarm(self):
        """测试有效告警"""
        alarm = AlarmConfig(
            alarm_id=1,
            alarm_name="test_alarm",
            condition="x > 100",
            level=AlarmLevel.WARNING,
            message="Test alarm"
        )
        self.assertTrue(alarm.validate())
    
    def test_invalid_alarm_name(self):
        """测试无效告警名"""
        alarm = AlarmConfig(
            alarm_id=1,
            alarm_name="",
            condition="x > 100",
            level=AlarmLevel.WARNING,
            message="Test alarm"
        )
        with self.assertRaises(ValueError):
            alarm.validate()


class TestTIAConfig(unittest.TestCase):
    """测试TIA配置"""
    
    def setUp(self):
        """测试前准备"""
        self.config = TIAConfig(project_name="Test Project")
    
    def test_create_config(self):
        """测试创建配置"""
        self.assertEqual(self.config.project_name, "Test Project")
        self.assertEqual(len(self.config.parameters), 0)
    
    def test_add_parameter(self):
        """测试添加参数"""
        param = ControlParameter(
            name="param1",
            data_type=DataType.REAL,
            param_type=ParameterType.INPUT
        )
        self.config.add_parameter(param)
        self.assertEqual(len(self.config.parameters), 1)
    
    def test_get_parameter(self):
        """测试获取参数"""
        param = ControlParameter(
            name="param1",
            data_type=DataType.REAL,
            param_type=ParameterType.INPUT
        )
        self.config.add_parameter(param)
        retrieved = self.config.get_parameter("param1")
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.name, "param1")
    
    def test_to_dict(self):
        """测试转字典"""
        param = ControlParameter(
            name="param1",
            data_type=DataType.REAL,
            param_type=ParameterType.INPUT
        )
        self.config.add_parameter(param)
        
        config_dict = self.config.to_dict()
        self.assertIn("project_name", config_dict)
        self.assertIn("parameters", config_dict)
        self.assertEqual(len(config_dict["parameters"]), 1)

    def test_mcp_fields(self):
        """测试MCP路径和许可证密钥字段"""
        self.config.mcp_path = "C:\\Users\\v1522\\MCP"
        self.config.mcp_license_key = "TIA-32V1-3WBI-40MV"
        config_dict = self.config.to_dict()
        self.assertEqual(config_dict["mcp_path"], "C:\\Users\\v1522\\MCP")
        self.assertEqual(config_dict["mcp_license_key"], "TIA-32V1-3WBI-40MV")


class TestConfigurator(unittest.TestCase):
    """测试配置器"""
    
    def setUp(self):
        """测试前准备"""
        self.configurator = TIAConfigurator()
    
    def test_create_config(self):
        """测试创建配置"""
        result = self.configurator.create_config("Test")
        self.assertTrue(result)
        self.assertIsNotNone(self.configurator.config)
    
    def test_validate_empty_config(self):
        """测试验证空配置"""
        self.configurator.create_config("Test")
        # 空配置应该通过基本验证
        self.assertTrue(self.configurator.validate())
    
    def test_get_summary(self):
        """测试获取摘要"""
        self.configurator.create_config("Test")
        summary = self.configurator.get_config_summary()
        self.assertIsNotNone(summary)
        self.assertEqual(summary["project_name"], "Test")


if __name__ == "__main__":
    unittest.main()
