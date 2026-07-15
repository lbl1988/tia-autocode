# TIA V21自动组态工具 - 使用指南

## 项目结构

```
tia-autocode/
├── src/                          # 源代码目录
│   ├── __init__.py              # 包初始化
│   ├── models/                  # 数据模型
│   │   ├── __init__.py
│   │   ├── datatype.py         # 数据类型定义
│   │   └── config.py           # 配置模型
│   ├── core/                    # 核心功能
│   │   ├── __init__.py
│   │   ├── configurator.py     # 主配置器
│   │   ├── parser.py           # 配置解析器
│   │   └── validator.py        # 配置验证器
│   ├── generators/              # 代码生成器
│   │   ├── __init__.py
│   │   ├── code_generator.py   # 通用代码生成
│   │   ├── stl_generator.py    # STL代码生成
│   │   └── xml_generator.py    # XML导出生成
│   └── utils/                   # 工具函数
│       ├── __init__.py
│       ├── logger.py           # 日志工具
│       └── validators.py       # 验证工具
├── tests/                       # 测试目录
│   └── test_models.py          # 单元测试
├── config/                      # 配置示例
│   ├── temperature_control.yaml # 温度控制示例
│   └── pid_control.yaml        # PID控制示例
├── examples/                    # 使用示例
│   └── quickstart.py          # 快速开始
├── pyproject.toml              # 项目配置
├── requirements.txt            # 依赖列表
└── README.md                   # 项目说明
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行示例

```bash
cd examples
python quickstart.py
```

### 3. 运行测试

```bash
cd tests
python -m pytest test_models.py -v
```

或直接运行：

```bash
python tests/test_models.py
```

## 核心组件

### TIAConfigurator - 主配置器

主要功能：
- 创建和加载配置
- 验证配置的有效性
- 生成各种输出格式（STL代码、XML、文档）
- 导出配置

```python
from src.core import TIAConfigurator

# 创建配置器
configurator = TIAConfigurator()

# 创建新配置
configurator.create_config("My Project")

# 验证配置
if configurator.validate():
    print("配置有效")

# 生成代码
configurator.generate_stl_code("output.stl")
configurator.generate_xml_export("output.xml")
configurator.generate_documentation("output.md")
```

### 数据模型

#### TIAConfig
主配置类，包含：
- `project_name`: 项目名称
- `parameters`: 控制参数列表
- `alarms`: 告警配置列表
- `outputs`: 输出配置列表
- `control_mode`: 控制模式（AUTO/MANUAL/HYBRID）

#### ControlParameter
控制参数定义：
- `name`: 参数名称
- `data_type`: 数据类型（BOOL, INT, DINT, REAL, STRING, TIME）
- `param_type`: 参数类型（INPUT, OUTPUT, INPUT_OUTPUT, TEMP, STATIC）
- `min_value`: 最小值
- `max_value`: 最大值
- `default_value`: 默认值

#### AlarmConfig
告警配置：
- `alarm_id`: 告警编号
- `alarm_name`: 告警名称
- `condition`: 触发条件
- `level`: 告警级别（INFO, WARNING, ERROR, CRITICAL）
- `message`: 告警消息
- `enable`: 是否启用

#### OutputConfig
输出配置：
- `output_id`: 输出编号
- `output_name`: 输出名称
- `data_type`: 输出数据类型
- `value_expr`: 输出值表达式
- `enabled`: 是否启用

#### MCP配置字段
TIAConfig中的MCP相关配置：
- `mcp_path`: MCP安装路径（例：`C:\Users\v1522\MCP`）
- `mcp_license_key`: MCP许可证密钥（例：`TIA-32V1-3WBI-40MV`）

这两个字段用于配置与TIA Portal MCP模块的集成，可通过配置文件设置或程序动态修改。

## 使用场景

### 场景1：创建新配置

```python
from src.core import TIAConfigurator
from src.models import *

configurator = TIAConfigurator()
configurator.create_config("Temperature System")

# 添加参数
configurator.config.add_parameter(ControlParameter(
    name="setpoint",
    data_type=DataType.REAL,
    param_type=ParameterType.INPUT,
    min_value=0.0,
    max_value=100.0,
    unit="°C"
))

# 添加告警
configurator.config.add_alarm(AlarmConfig(
    alarm_id=1,
    alarm_name="Over Temperature",
    condition="feedback > 95",
    level=AlarmLevel.ERROR,
    message="Temperature too high!"
))

# 验证
configurator.validate()

# 生成代码
configurator.generate_stl_code("output.stl")
```

### 场景2：从YAML加载配置并配置MCP

```python
configurator = TIAConfigurator()
configurator.load_config("config/temperature_control.yaml")

# 修改配置
configurator.config.loop_time = 0.05

# 设置MCP配置
configurator.config.mcp_path = "C:\\Users\\v1522\\MCP"
configurator.config.mcp_license_key = "TIA-32V1-3WBI-40MV"

# 生成代码
configurator.generate_stl_code("output.stl")
configurator.export_config("modified_config.yaml")
```

### 场景3：配置验证

```python
errors = configurator.validator.get_validation_errors(configurator.config)
if errors:
    for error in errors:
        print(f"Error: {error}")
else:
    print("Configuration is valid!")
```

### 场景4：MCP集成配置

使用YAML配置文件设置MCP：

```yaml
project_name: "MCP集成项目"
version: "1.0.0"
author: "开发团队"

# MCP配置
mcp_path: "C:\\Users\\v1522\\MCP"
mcp_license_key: "TIA-32V1-3WBI-40MV"

# 系统配置
control_mode: "AUTO"
loop_time: 0.1
enable_redundancy: false
enable_diagnostics: true

parameters: []
alarms: []
outputs: []
```

通过Python代码加载并验证：

```python
configurator = TIAConfigurator()
configurator.load_config("config/mcp_project.yaml")

# 查看MCP配置
summary = configurator.get_config_summary()
print(f"MCP路径: {summary['mcp_path']}")
print(f"许可证: {summary['mcp_license_key']}")  # 许可证将被掩码显示

# 验证配置
if configurator.validate():
    print("✓ 配置有效")
    # 生成文档（包含MCP信息）
    configurator.generate_documentation("output/mcp_config_doc.md")
```

## MCP配置指南

### 获取MCP路径

MCP（Model Context Protocol）安装位置通常为：
- Windows: `C:\Users\<username>\MCP`
- 或通过Siemens博途安装目录下的MCP文件夹

### 获取许可证密钥

许可证密钥由Siemens提供，格式如：`TIA-32V1-3WBI-40MV`

### 配置方式

#### 方式1：YAML配置文件

在配置文件中直接指定：

```yaml
mcp_path: "C:\\Users\\v1522\\MCP"
mcp_license_key: "TIA-32V1-3WBI-40MV"
```

#### 方式2：程序动态设置

```python
config = TIAConfig(project_name="My Project")
config.mcp_path = "C:\\Users\\v1522\\MCP"
config.mcp_license_key = "TIA-32V1-3WBI-40MV"
```

### 安全考虑

- 许可证密钥在显示时会被部分掩码保护
- 配置文件应妥善保管，避免泄露许可证信息
- 在导出或分享配置前，检查是否包含敏感信息

## 输出格式

### 1. STL代码 (.stl)
标准的Structured Text代码，可导入TIA Portal：
- 变量声明
- 初始化程序
- 主控制程序
- 告警处理程序
- 输出处理程序

### 2. XML导出 (.xml)
结构化的XML格式，便于与其他工具集成：
- 项目信息
- 系统配置（包括MCP配置）
- 参数定义
- 告警定义
- 输出定义

XML中MCP配置示例：
```xml
<SystemConfiguration>
  <ControlMode>AUTO</ControlMode>
  <LoopTime>0.1</LoopTime>
  <MCPPath>C:\Users\v1522\MCP</MCPPath>
  <MCPLicenseKey>TIA-32V1-3WBI-40MV</MCPLicenseKey>
</SystemConfiguration>
```

### 3. 配置文档 (.md)
Markdown格式的文档，包含：
- 项目信息
- 系统配置概览（包括MCP配置）
- 参数表
- 告警表
- 输出表

文档中MCP配置示例：
```
- **MCP安装路径**: C:\Users\v1522\MCP
- **MCP许可证密钥**: TIA-32V1****40MV (已掩码)
```

### 4. 配置文件 (.yaml)
人易读的YAML格式，便于版本控制和修改

## 扩展功能

### 自定义属性

在配置中添加自定义属性：

```python
config.custom_properties = {
    "system_type": "heating_control",
    "location": "production_line_1",
    "maintainer": "ops@example.com"
}
```

### 自定义代码生成

使用Jinja2模板生成自定义代码：

```python
template = """
// Custom generated code
PROGRAM CustomControl
BEGIN
    // Your custom logic here
END_PROGRAM
"""

generator = CodeGenerator()
code = generator.generate_from_template(template, config)
```

## 性能指标

- 配置加载时间：< 100ms
- 验证时间：< 50ms
- STL代码生成：< 200ms
- XML生成：< 150ms
- 文档生成：< 100ms

## 故障排除

### 问题1：配置验证失败
检查日志信息，常见原因：
- 项目名称为空
- 参数名重复
- 告警ID冲突
- 范围设置不正确（min > max）

### 问题2：文件导出失败
确保：
- 输出目录存在且有写权限
- 文件名有效且不包含非法字符
- 磁盘空间充足

### 问题3：代码生成不完整
检查：
- 所有参数都已定义
- 所有告警条件都有效
- 输出表达式语法正确

## 贡献指南

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 联系方式

如有问题或建议，请联系开发团队。
