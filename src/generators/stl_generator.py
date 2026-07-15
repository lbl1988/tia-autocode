"""STL代码生成器"""

from ..models import TIAConfig


class STLGenerator:
    """生成STL（Structured Text）代码"""
    
    def generate(self, config: TIAConfig) -> str:
        """生成STL代码"""
        lines = []
        
        # 文件头
        lines.append(self._generate_header(config))
        lines.append("")
        
        # 数据声明
        lines.append(self._generate_declarations(config))
        lines.append("")
        
        # 初始化
        lines.append(self._generate_init(config))
        lines.append("")
        
        # 主程序
        lines.append(self._generate_main_program(config))
        lines.append("")
        
        # 告警处理
        lines.append(self._generate_alarm_handling(config))
        lines.append("")
        
        # 输出处理
        lines.append(self._generate_output_handling(config))
        
        return "\n".join(lines)
    
    def _generate_header(self, config: TIAConfig) -> str:
        """生成文件头"""
        lines = [
            "(*",
            f"  项目: {config.project_name}",
            f"  版本: {config.version}",
            f"  作者: {config.author}",
            f"  描述: {config.description}",
            f"  控制模式: {config.control_mode.value}",
            f"  扫描周期: {config.loop_time}s",
            "*)"
        ]
        return "\n".join(lines)
    
    def _generate_declarations(self, config: TIAConfig) -> str:
        """生成变量声明"""
        lines = ["VAR"]
        
        for param in config.parameters:
            init_val = f" := {param.default_value}" if param.default_value is not None else ""
            lines.append(f"    {param.name}: {param.data_type.value}{init_val}; (* {param.description} *)")
        
        lines.append("END_VAR")
        return "\n".join(lines)
    
    def _generate_init(self, config: TIAConfig) -> str:
        """生成初始化代码"""
        lines = [
            "// 初始化程序",
            "PROGRAM TIA_Init",
            "BEGIN"
        ]
        
        for param in config.parameters:
            if param.default_value is not None:
                lines.append(f"    {param.name} := {param.default_value};")
        
        lines.append("END_PROGRAM")
        return "\n".join(lines)
    
    def _generate_main_program(self, config: TIAConfig) -> str:
        """生成主程序"""
        lines = [
            "// 主控制程序",
            "PROGRAM TIA_Main",
            "BEGIN",
            "    // 扫描周期: " + str(config.loop_time) + "s",
            "    ",
            "    // 参数处理",
            "    IF gInput.bEnable THEN",
        ]
        
        for param in config.parameters:
            if "INPUT" in param.param_type.value:
                lines.append(f"        // 处理输入参数: {param.name}")
                lines.append(f"        gVar.{param.name} := gInput.{param.name};")
        
        lines.extend([
            "    END_IF;",
            "    ",
            "    // 控制逻辑",
            "    CASE gMode OF",
            "        0: // 停止模式",
            "            gVar.bRunning := FALSE;",
            "        1: // 自动模式",
            "            gVar.bRunning := TRUE;",
            "            // 自动控制逻辑",
            "        2: // 手动模式",
            "            // 手动控制逻辑",
            "    END_CASE;",
            "    ",
            "END_PROGRAM"
        ])
        
        return "\n".join(lines)
    
    def _generate_alarm_handling(self, config: TIAConfig) -> str:
        """生成告警处理代码"""
        lines = [
            "// 告警处理程序",
            "PROGRAM TIA_Alarm",
            "BEGIN"
        ]
        
        for alarm in config.alarms:
            if alarm.enable:
                lines.append(f"    // 告警{alarm.alarm_id}: {alarm.alarm_name}")
                lines.append(f"    IF {alarm.condition} THEN")
                lines.append(f"        gAlarm.alarm[{alarm.alarm_id}].bActive := TRUE;")
                lines.append(f"        gAlarm.alarm[{alarm.alarm_id}].sMessage := \"{alarm.message}\";")
                lines.append(f"        gAlarm.alarm[{alarm.alarm_id}].eLevel := {alarm.level.value};")
                if alarm.action:
                    lines.append(f"        // 告警动作: {alarm.action}")
                lines.append(f"    ELSE")
                lines.append(f"        gAlarm.alarm[{alarm.alarm_id}].bActive := FALSE;")
                lines.append(f"    END_IF;")
                lines.append("")
        
        lines.append("END_PROGRAM")
        return "\n".join(lines)
    
    def _generate_output_handling(self, config: TIAConfig) -> str:
        """生成输出处理代码"""
        lines = [
            "// 输出处理程序",
            "PROGRAM TIA_Output",
            "BEGIN"
        ]
        
        for output in config.outputs:
            if output.enabled:
                lines.append(f"    // 输出{output.output_id}: {output.output_name}")
                lines.append(f"    IF gInput.bEnable THEN")
                lines.append(f"        gOutput.{output.output_name} := {output.value_expr};")
                lines.append(f"    ELSE")
                lines.append(f"        gOutput.{output.output_name} := 0;")
                lines.append(f"    END_IF;")
                lines.append("")
        
        lines.append("END_PROGRAM")
        return "\n".join(lines)
