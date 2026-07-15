"""TIA V21主配置器"""

import logging
from typing import Optional, Dict, Any
from pathlib import Path
from ..models import TIAConfig
from .parser import ConfigParser
from .validator import ConfigValidator
from ..generators import CodeGenerator, STLGenerator, XMLGenerator


logger = logging.getLogger(__name__)


class TIAConfigurator:
    """TIA V21自动配置主类"""
    
    def __init__(self):
        """初始化配置器"""
        self.config: Optional[TIAConfig] = None
        self.parser = ConfigParser()
        self.validator = ConfigValidator()
        self.code_generator = CodeGenerator()
        self.stl_generator = STLGenerator()
        self.xml_generator = XMLGenerator()
    
    def load_config(self, config_file: str) -> bool:
        """加载配置文件"""
        try:
            logger.info(f"加载配置文件: {config_file}")
            self.config = self.parser.parse_file(config_file)
            logger.info("配置文件加载成功")
            return True
        except Exception as e:
            logger.error(f"加载配置文件失败: {str(e)}")
            return False
    
    def create_config(self, project_name: str, **kwargs) -> bool:
        """创建新配置"""
        try:
            logger.info(f"创建新配置: {project_name}")
            self.config = TIAConfig(project_name=project_name, **kwargs)
            logger.info("新配置创建成功")
            return True
        except Exception as e:
            logger.error(f"创建配置失败: {str(e)}")
            return False
    
    def validate(self) -> bool:
        """验证当前配置"""
        if self.config is None:
            logger.error("未加载配置")
            return False
        
        try:
            logger.info("验证配置...")
            is_valid = self.validator.validate(self.config)
            if is_valid:
                logger.info("配置验证成功")
            else:
                logger.error("配置验证失败")
            return is_valid
        except Exception as e:
            logger.error(f"验证失败: {str(e)}")
            return False
    
    def generate_stl_code(self, output_file: str) -> bool:
        """生成STL代码"""
        if self.config is None:
            logger.error("未加载配置")
            return False
        
        try:
            logger.info(f"生成STL代码到: {output_file}")
            code = self.stl_generator.generate(self.config)
            
            Path(output_file).parent.mkdir(parents=True, exist_ok=True)
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(code)
            
            logger.info(f"STL代码生成成功，文件大小: {len(code)} 字节")
            return True
        except Exception as e:
            logger.error(f"生成STL代码失败: {str(e)}")
            return False
    
    def generate_xml_export(self, output_file: str) -> bool:
        """生成XML导出"""
        if self.config is None:
            logger.error("未加载配置")
            return False
        
        try:
            logger.info(f"生成XML导出到: {output_file}")
            xml = self.xml_generator.generate(self.config)
            
            Path(output_file).parent.mkdir(parents=True, exist_ok=True)
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(xml)
            
            logger.info(f"XML导出生成成功")
            return True
        except Exception as e:
            logger.error(f"生成XML导出失败: {str(e)}")
            return False
    
    def generate_documentation(self, output_file: str) -> bool:
        """生成配置文档"""
        if self.config is None:
            logger.error("未加载配置")
            return False
        
        try:
            logger.info(f"生成配置文档到: {output_file}")
            doc = self.code_generator.generate_documentation(self.config)
            
            Path(output_file).parent.mkdir(parents=True, exist_ok=True)
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(doc)
            
            logger.info("配置文档生成成功")
            return True
        except Exception as e:
            logger.error(f"生成文档失败: {str(e)}")
            return False
    
    def export_config(self, output_file: str) -> bool:
        """导出配置为YAML"""
        if self.config is None:
            logger.error("未加载配置")
            return False
        
        try:
            logger.info(f"导出配置到: {output_file}")
            import yaml
            config_dict = self.config.to_dict()
            
            Path(output_file).parent.mkdir(parents=True, exist_ok=True)
            with open(output_file, 'w', encoding='utf-8') as f:
                yaml.dump(config_dict, f, default_flow_style=False, allow_unicode=True)
            
            logger.info("配置导出成功")
            return True
        except Exception as e:
            logger.error(f"导出配置失败: {str(e)}")
            return False
    
    def _mask_license_key(self, key: str) -> str:
        """掩码许可证密钥以保护敏感信息"""
        if not key:
            return "未设置"
        if len(key) <= 8:
            return "*" * len(key)
        return f"{key[:4]}{'*' * (len(key) - 8)}{key[-4:]}"

    def get_config_summary(self) -> Optional[Dict[str, Any]]:
        """获取配置摘要"""
        if self.config is None:
            return None
        
        return {
            "project_name": self.config.project_name,
            "version": self.config.version,
            "parameters_count": len(self.config.parameters),
            "alarms_count": len(self.config.alarms),
            "outputs_count": len(self.config.outputs),
            "control_mode": self.config.control_mode.value,
            "loop_time": self.config.loop_time,
            "mcp_path": self.config.mcp_path or "未设置",
            "mcp_license_key": self._mask_license_key(self.config.mcp_license_key),
        }
