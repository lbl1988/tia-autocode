"""通用代码生成器"""

from typing import List
from jinja2 import Template
from ..models import TIAConfig


class CodeGenerator:
    """代码生成器基类"""
    
    def generate_documentation(self, config: TIAConfig) -> str:
        """生成配置文档"""
        doc = self._generate_markdown_doc(config)
        return doc
    
    def _generate_markdown_doc(self, config: TIAConfig) -> str:
        """生成Markdown格式文档"""
        lines = []
        
        # 标题
        lines.append(f"# {config.project_name} - TIA V21配置文档")
        lines.append("")
        
        # 基本信息
        lines.append("## 基本信息")
        lines.append(f"- **版本**: {config.version}")
        lines.append(f"- **作者**: {config.author}")
        lines.append(f"- **描述**: {config.description}")
        lines.append(f"- **控制模式**: {config.control_mode.value}")
        lines.append(f"- **扫描周期**: {config.loop_time} 秒")
        lines.append(f"- **冗余模式**: {'启用' if config.enable_redundancy else '禁用'}")
        lines.append(f"- **诊断功能**: {'启用' if config.enable_diagnostics else '禁用'}")
        masked_key = "未设置"
        if config.mcp_license_key:
            if len(config.mcp_license_key) <= 8:
                masked_key = "*" * len(config.mcp_license_key)
            else:
                masked_key = f"{config.mcp_license_key[:4]}{'*' * (len(config.mcp_license_key) - 8)}{config.mcp_license_key[-4:]}"
        lines.append(f"- **MCP 安装路径**: {config.mcp_path or '未设置'}")
        lines.append(f"- **MCP 许可证密钥**: {masked_key}")
        lines.append("")
        
        # 控制参数
        if config.parameters:
            lines.append("## 控制参数")
            lines.append("")
            lines.append("| 参数名 | 数据类型 | 参数类型 | 默认值 | 单位 | 描述 |")
            lines.append("|--------|---------|---------|--------|------|------|")
            for param in config.parameters:
                min_max = ""
                if param.min_value is not None or param.max_value is not None:
                    min_max = f"[{param.min_value or '-'}, {param.max_value or '-'}]"
                lines.append(
                    f"| {param.name} | {param.data_type.value} | {param.param_type.value} | "
                    f"{param.default_value or '-'} | {param.unit} | {param.description} {min_max} |"
                )
            lines.append("")
        
        # 告警配置
        if config.alarms:
            lines.append("## 告警配置")
            lines.append("")
            lines.append("| 告警ID | 告警名称 | 级别 | 条件 | 消息 | 状态 |")
            lines.append("|--------|---------|------|------|------|------|")
            for alarm in config.alarms:
                status = "启用" if alarm.enable else "禁用"
                lines.append(
                    f"| {alarm.alarm_id} | {alarm.alarm_name} | {alarm.level.value} | "
                    f"{alarm.condition} | {alarm.message} | {status} |"
                )
            lines.append("")
        
        # 输出配置
        if config.outputs:
            lines.append("## 输出配置")
            lines.append("")
            lines.append("| 输出ID | 输出名称 | 数据类型 | 表达式 | 状态 |")
            lines.append("|--------|---------|---------|--------|------|")
            for output in config.outputs:
                status = "启用" if output.enabled else "禁用"
                lines.append(
                    f"| {output.output_id} | {output.output_name} | {output.data_type.value} | "
                    f"{output.value_expr} | {status} |"
                )
            lines.append("")
        
        return "\n".join(lines)
    
    def generate_from_template(self, template_str: str, config: TIAConfig) -> str:
        """从模板生成代码"""
        template = Template(template_str)
        
        context = {
            "config": config,
            "parameters": config.parameters,
            "alarms": config.alarms,
            "outputs": config.outputs,
        }
        
        return template.render(context)
