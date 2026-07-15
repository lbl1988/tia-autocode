# TIA V21自动组态 - 快速参考指南

## 📦 项目文件清单

### 源代码文件 (src/)

```
src/
├── __init__.py                      # 包导出
├── __main__.py                      # 命令行接口入口
├── core/
│   ├── __init__.py
│   ├── configurator.py              # TIAConfigurator类 - 主配置器
│   ├── parser.py                    # ConfigParser类 - 配置解析
│   └── validator.py                 # ConfigValidator类 - 配置验证
├── models/
│   ├── __init__.py
│   ├── datatype.py                  # 数据类型和枚举定义
│   └── config.py                    # TIAConfig等数据模类
├── generators/
│   ├── __init__.py
│   ├── code_generator.py            # 通用代码生成器
│   ├── stl_generator.py             # STL代码生成器
│   └── xml_generator.py             # XML导出生成器
└── utils/
    ├── __init__.py
    ├── logger.py                    # 日志工具
    └── validators.py                # 验证和检查工具
```

### 测试文件 (tests/)

```
tests/
└── test_models.py                   # 单元测试
```

### 配置示例 (config/)

```
config/
├── temperature_control.yaml         # 温度控制系统配置
├── pid_control.yaml                 # PID控制系统配置
└── template.yaml                    # 通用配置模板
```

### 示例代码 (examples/)

```
examples/
└── quickstart.py                    # 快速开始示例
```

### 文档文件

```
├── README.md                        # 项目主文档
├── USER_GUIDE.md                    # 详细使用指南
├── DEVELOPMENT.md                   # 开发指南
├── CHANGELOG.md                     # 更新日志
├── PROJECT_SUMMARY.md               # 项目完成总结
└── QUICK_REFERENCE.md               # 本文件
```

### 配置文件

```
├── pyproject.toml                   # Python项目配置
├── setup.py                         # 安装脚本
├── requirements.txt                 # 依赖列表
├── .gitignore                       # Git忽略配置
└── LICENSE                          # MIT许可证
```

---

## 🎯 主要API速查

### 创建配置器

```python
from src.core import TIAConfigurator

configurator = TIAConfigurator()
```

### 创建新配置

```python
configurator.create_config(
    project_name="项目名称",
    version="1.0.0",
    author="作者",
    description="描述"
)
```

### 加载配置文件

```python
configurator.load_config("config/temperature_control.yaml")
```

### 验证配置

```python
if configurator.validate():
    print("配置有效")
else:
    print("配置无效")
```

### 生成STL代码

```python
configurator.generate_stl_code("output.stl")
```

### 生成文档

```python
configurator.generate_documentation("output.md")
```

### 生成XML导出

```python
configurator.generate_xml_export("output.xml")
```

### 导出配置

```python
configurator.export_config("config.yaml")
```

### 获取配置摘要

```python
summary = configurator.get_config_summary()
```

---

## 📊 数据模型速查

### TIAConfig 主配置类

```python
config = TIAConfig(
    project_name="项目",
    version="1.0.0",
    author="作者",
    control_mode=ControlMode.AUTO,
    loop_time=0.1,
    enable_redundancy=False,
    enable_diagnostics=True,
    mcp_path="C:\\Users\\v1522\\MCP",
    mcp_license_key="TIA-32V1-3WBI-40MV"
)
```

**主要属性:**
- `project_name` - 项目名称
- `version` - 版本号
- `control_mode` - 控制模式
- `loop_time` - 扫描周期（秒）
- `enable_redundancy` - 启用冗余
- `enable_diagnostics` - 启用诊断
- `mcp_path` - MCP安装路径
- `mcp_license_key` - MCP许可证密钥

**主要方法:**
- `add_parameter(param)` - 添加参数
- `add_alarm(alarm)` - 添加告警
- `add_output(output)` - 添加输出
- `get_parameter(name)` - 获取参数
- `validate()` - 验证配置
- `to_dict()` - 转换为字典

### ControlParameter 参数模型

```python
from src.models import ControlParameter, DataType, ParameterType

param = ControlParameter(
    name="setpoint",
    data_type=DataType.REAL,
    param_type=ParameterType.INPUT,
    description="描述",
    min_value=0.0,
    max_value=100.0,
    unit="°C",
    default_value=25.0
)
```

### AlarmConfig 告警模型

```python
from src.models import AlarmConfig, AlarmLevel

alarm = AlarmConfig(
    alarm_id=1,
    alarm_name="告警名称",
    condition="条件表达式",
    level=AlarmLevel.ERROR,
    message="告警消息",
    enable=True
)
```

### OutputConfig 输出模型

```python
from src.models import OutputConfig

output = OutputConfig(
    output_id=1,
    output_name="输出名",
    data_type=DataType.REAL,
    value_expr="表达式",
    enabled=True
)
```

---

## 🔧 数据类型和枚举

### DataType (数据类型)

```python
DataType.BOOL      # 布尔
DataType.INT       # 整数
DataType.DINT      # 双整数
DataType.REAL      # 浮点数
DataType.STRING    # 字符串
DataType.TIME      # 时间
```

### ParameterType (参数类型)

```python
ParameterType.INPUT          # 输入参数
ParameterType.OUTPUT         # 输出参数
ParameterType.INPUT_OUTPUT   # 输入输出参数
ParameterType.TEMP           # 临时变量
ParameterType.STATIC         # 静态变量
```

### ControlMode (控制模式)

```python
ControlMode.AUTO      # 自动模式
ControlMode.MANUAL    # 手动模式
ControlMode.HYBRID    # 混合模式
```

### AlarmLevel (告警级别)

```python
AlarmLevel.INFO       # 信息
AlarmLevel.WARNING    # 警告
AlarmLevel.ERROR      # 错误
AlarmLevel.CRITICAL   # 严重
```

---

## � MCP配置快速参考

### 在YAML配置中设置MCP

```yaml
project_name: "项目名称"
mcp_path: "C:\\Users\\v1522\\MCP"
mcp_license_key: "TIA-32V1-3WBI-40MV"
control_mode: "AUTO"
loop_time: 0.1
```

### 在Python代码中设置MCP

```python
from src.models import TIAConfig

config = TIAConfig(project_name="My Project")
config.mcp_path = "C:\\Users\\v1522\\MCP"
config.mcp_license_key = "TIA-32V1-3WBI-40MV"
```

### 获取配置摘要（包含MCP信息）

```python
summary = configurator.get_config_summary()
# 输出:
# {
#   "project_name": "My Project",
#   "mcp_path": "C:\\Users\\v1522\\MCP",
#   "mcp_license_key": "TIA-32****40MV",  # 已掩码
#   ...
# }
```

---

## �💻 命令行工具使用

### load - 加载配置

```bash
python -m src load -c config/temperature_control.yaml -o output.stl --doc output.md --xml output.xml
```

**选项:**
- `-c, --config`: 配置文件路径 (必需)
- `-o, --output`: STL输出文件
- `--doc`: 文档输出文件
- `--xml`: XML输出文件
- `--export`: 导出配置文件

### validate - 验证配置

```bash
python -m src validate -c config/temperature_control.yaml
```

### info - 显示配置信息

```bash
python -m src info -c config/temperature_control.yaml
```

此命令将显示配置摘要，包括MCP路径和（掩码后的）许可证密钥。

### example - 运行示例

```bash
python -m src example
```

### 全局选项

```bash
python -m src --log DEBUG command ...
```

日志级别: DEBUG, INFO, WARNING, ERROR

---

## 📖 配置文件格式

### YAML配置结构

```yaml
project_name: "项目名称"
version: "1.0.0"
author: "作者"
description: "描述"

control_mode: "AUTO"              # AUTO, MANUAL, HYBRID
loop_time: 0.1
enable_redundancy: false
enable_diagnostics: true

parameters:
  - name: "param_name"
    data_type: "REAL"             # BOOL, INT, DINT, REAL, STRING, TIME
    param_type: "INPUT"           # INPUT, OUTPUT, INPUT_OUTPUT, TEMP, STATIC
    description: "描述"
    default_value: 0.0
    min_value: 0.0
    max_value: 100.0
    unit: "单位"
    retention: false

alarms:
  - alarm_id: 1
    alarm_name: "告警名"
    condition: "条件表达式"
    level: "ERROR"                # INFO, WARNING, ERROR, CRITICAL
    message: "告警消息"
    enable: true
    action: "动作"

outputs:
  - output_id: 1
    output_name: "输出名"
    data_type: "REAL"
    value_expr: "表达式"
    enabled: true

custom_properties:
  key: value
  ...
```

---

## 🚀 常见使用场景

### 场景1: 快速创建配置

```python
from src.core import TIAConfigurator
from src.models import *

cfg = TIAConfigurator()
cfg.create_config("MySystem")

# 添加简单参数
cfg.config.add_parameter(ControlParameter(
    name="param1", data_type=DataType.REAL, param_type=ParameterType.INPUT
))

# 生成代码
cfg.generate_stl_code("output.stl")
```

### 场景2: 从文件加载和修改

```python
cfg.load_config("config.yaml")
cfg.config.loop_time = 0.05
cfg.generate_stl_code("new_output.stl")
```

### 场景3: 完整系统配置

```python
cfg = TIAConfigurator()
cfg.load_config("config/template.yaml")

# 修改项目信息
cfg.config.project_name = "我的项目"

# 添加参数
for name in ["param1", "param2"]:
    cfg.config.add_parameter(...)

# 添加告警
for i in range(3):
    cfg.config.add_alarm(...)

# 验证并生成所有输出
if cfg.validate():
    cfg.generate_stl_code("output.stl")
    cfg.generate_documentation("doc.md")
    cfg.generate_xml_export("export.xml")
```

---

## ⚡ 高效工作流

### 步骤1: 设置环境
```bash
pip install -r requirements.txt
```

### 步骤2: 准备配置
```bash
# 复制模板
cp config/template.yaml config/my_project.yaml
# 编辑配置文件
```

### 步骤3: 验证配置
```bash
python -m src validate -c config/my_project.yaml
```

### 步骤4: 生成代码
```bash
python -m src load -c config/my_project.yaml \
    -o output.stl \
    --doc output.md \
    --xml output.xml
```

### 步骤5: 检查输出
```bash
# 查看生成的代码
cat output.stl

# 查看文档
cat output.md
```

---

## 🔍 故障排除

### 问题: 配置验证失败

**解决方案:**
1. 检查错误日志信息
2. 验证参数名称是否重复
3. 检查告警ID是否冲突
4. 确保范围设置正确 (min <= max)

### 问题: 文件生成失败

**解决方案:**
1. 检查输出目录是否存在
2. 确保目录有写权限
3. 验证文件名是否有效

### 问题: 导入TIA Portal失败

**解决方案:**
1. 检查STL语法是否正确
2. 使用英文参数名
3. 确保数据类型兼容

---

## 📚 文档导航

| 需求 | 文件 |
|------|------|
| 快速开始 | README.md |
| 详细使用 | USER_GUIDE.md |
| API参考 | 代码注释 |
| 开发指南 | DEVELOPMENT.md |
| 项目总结 | PROJECT_SUMMARY.md |
| 本参考指南 | QUICK_REFERENCE.md |

---

## 📞 获取帮助

- 🐛 报告问题: GitHub Issues
- 💡 提出建议: GitHub Discussions
- 📧 联系开发者: Email
- 📖 查看文档: docs/目录

---

**快速参考版本**: 1.0  
**最后更新**: 2024年  
**适用版本**: TIA V21 Autocode v1.0.0+
