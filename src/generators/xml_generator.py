"""XML代码生成器"""

import xml.etree.ElementTree as ET
from xml.dom import minidom
from ..models import TIAConfig


class XMLGenerator:
    """生成XML导出"""
    
    def generate(self, config: TIAConfig) -> str:
        """生成XML"""
        root = self._build_xml_tree(config)
        return self._prettify_xml(root)
    
    def _build_xml_tree(self, config: TIAConfig) -> ET.Element:
        """构建XML树"""
        root = ET.Element("TIAConfiguration")
        
        # 项目信息
        project_elem = ET.SubElement(root, "ProjectInfo")
        ET.SubElement(project_elem, "ProjectName").text = config.project_name
        ET.SubElement(project_elem, "Version").text = config.version
        ET.SubElement(project_elem, "Author").text = config.author
        ET.SubElement(project_elem, "Description").text = config.description
        
        # 系统配置
        system_elem = ET.SubElement(root, "SystemConfiguration")
        ET.SubElement(system_elem, "ControlMode").text = config.control_mode.value
        ET.SubElement(system_elem, "LoopTime").text = str(config.loop_time)
        ET.SubElement(system_elem, "EnableRedundancy").text = str(config.enable_redundancy)
        ET.SubElement(system_elem, "EnableDiagnostics").text = str(config.enable_diagnostics)
        ET.SubElement(system_elem, "MCPPath").text = config.mcp_path
        ET.SubElement(system_elem, "MCPLicenseKey").text = config.mcp_license_key
        
        # 控制参数
        if config.parameters:
            params_elem = ET.SubElement(root, "Parameters")
            for param in config.parameters:
                param_elem = ET.SubElement(params_elem, "Parameter")
                ET.SubElement(param_elem, "Name").text = param.name
                ET.SubElement(param_elem, "DataType").text = param.data_type.value
                ET.SubElement(param_elem, "ParameterType").text = param.param_type.value
                ET.SubElement(param_elem, "Description").text = param.description
                ET.SubElement(param_elem, "Unit").text = param.unit
                if param.default_value is not None:
                    ET.SubElement(param_elem, "DefaultValue").text = str(param.default_value)
                if param.min_value is not None:
                    ET.SubElement(param_elem, "MinValue").text = str(param.min_value)
                if param.max_value is not None:
                    ET.SubElement(param_elem, "MaxValue").text = str(param.max_value)
                ET.SubElement(param_elem, "Retention").text = str(param.retention)
        
        # 告警配置
        if config.alarms:
            alarms_elem = ET.SubElement(root, "Alarms")
            for alarm in config.alarms:
                alarm_elem = ET.SubElement(alarms_elem, "Alarm")
                ET.SubElement(alarm_elem, "AlarmID").text = str(alarm.alarm_id)
                ET.SubElement(alarm_elem, "AlarmName").text = alarm.alarm_name
                ET.SubElement(alarm_elem, "Condition").text = alarm.condition
                ET.SubElement(alarm_elem, "Level").text = alarm.level.value
                ET.SubElement(alarm_elem, "Message").text = alarm.message
                ET.SubElement(alarm_elem, "Enable").text = str(alarm.enable)
                if alarm.action:
                    ET.SubElement(alarm_elem, "Action").text = alarm.action
        
        # 输出配置
        if config.outputs:
            outputs_elem = ET.SubElement(root, "Outputs")
            for output in config.outputs:
                output_elem = ET.SubElement(outputs_elem, "Output")
                ET.SubElement(output_elem, "OutputID").text = str(output.output_id)
                ET.SubElement(output_elem, "OutputName").text = output.output_name
                ET.SubElement(output_elem, "DataType").text = output.data_type.value
                ET.SubElement(output_elem, "ValueExpression").text = output.value_expr
                ET.SubElement(output_elem, "Enabled").text = str(output.enabled)
        
        return root
    
    @staticmethod
    def _prettify_xml(elem: ET.Element) -> str:
        """格式化XML输出"""
        rough_string = ET.tostring(elem, encoding='utf-8')
        reparsed = minidom.parseString(rough_string)
        return reparsed.toprettyxml(indent="  ", encoding=None)
