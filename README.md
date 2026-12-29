# TIA V21自动组态代码 - 项目说明

## Render 静态站

浏览器工作台在本机编辑功能块接口和简单比较告警，提供温度、液位和状态三个模板。支持 REAL、INT、DINT、BOOL，最多 100 个变量、20 条规则。点击保存后，同一浏览器可恢复一份草稿。

可导出 SCL 接口与告警草稿、配置 JSON、Markdown 说明和通用 XML 清单。JSON 可用本页重新导入，也能由 Python 的 ConfigParser 解析。为避免忽略未知配置，网页版只接收本页格式，完整项目、任意表达式、YAML 与原有 STL 生成仍使用下方 Python 工具。

SCL 草稿不会自动实现普通输出逻辑，不设置实际扫描周期，也不连接设备。请在博途项目副本中独立审查和编译。XML 用于交换清单，不可直接作为博途工程导入。

服务配置在仓库根目录的 [render.yaml](render.yaml)。在 [Render](https://render.com/docs/static-sites) 新建 Static Site，连接本仓库 main 分支。Root Directory 留空，Build Command 填 `node build.mjs`，Publish Directory 填 `dist`。也可以直接使用 Blueprint 创建独立站点。不要发布仓库根目录。

本地验证使用 Node.js 22 和 Python 3。测试脚本不安装前端依赖。

```sh
node build.mjs
node --test static.test.cjs
python -m http.server 8080 --directory dist
```

访问 http://localhost:8080/ 。线上只需静态托管，不需要启动服务端。

## Python 工具

**TIA V21自动组态** 是一个专为西门子博途（SIMATIC TIA Portal）设计的自动代码生成工具。它能够自动生成TIA V21参数化功能块的配置代码，支持从配置文件生成STL代码、XML导出和技术文档。

### 主要功能

✨ **核心功能**
- 📝 配置模型定义：完整的数据结构定义
- 🔍 配置验证：多层级的配置验证机制
- 💾 配置解析：支持YAML和JSON格式
- 🔄 代码生成：自动生成STL代码
- 📋 文档生成：自动生成配置文档
- 📊 XML导出：标准XML格式导出

### 支持的功能

- **控制参数管理**：完整的参数定义、验证和管理
- **告警配置**：多级告警定义和状态管理
- **输出配置**：动态输出表达式和计算
- **模式支持**：自动、手动和混合控制模式
- **冗余配置**：支持系统冗余和诊断
- **自定义属性**：灵活的扩展属性系统

## 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/lbl1988/tia-autocode.git
cd tia-autocode

# 安装依赖
pip install -r requirements.txt
```

### 运行示例

```bash
python examples/quickstart.py
```

### 运行测试

```bash
python -m pytest tests/ -v
```

## 项目结构

```
tia-autocode/
├── src/                    # 源代码
│   ├── core/              # 核心功能模块
│   ├── models/            # 数据模型
│   ├── generators/        # 代码生成器
│   └── utils/             # 工具函数
├── tests/                 # 单元测试
├── config/                # 配置示例
├── examples/              # 使用示例
├── pyproject.toml         # 项目配置
├── requirements.txt       # 依赖列表
└── README.md             # 本文件
```

## 主要模块说明

### 1. 核心模块 (src/core/)

**TIAConfigurator**: 主配置器类
- 创建和加载配置
- 验证配置有效性
- 生成各种输出格式

**ConfigParser**: 配置解析器
- 支持YAML格式
- 支持JSON格式
- 自动构建模型对象

**ConfigValidator**: 配置验证器
- 多层级验证
- 详细的错误报告
- 约束检查

### 2. 数据模型 (src/models/)

**TIAConfig**: 主配置类
- 项目信息
- 系统配置
- 参数、告警、输出列表

**ControlParameter**: 控制参数
- 数据类型定义
- 范围限制
- 默认值设置

**AlarmConfig**: 告警配置
- 触发条件
- 告警级别
- 自动动作

**OutputConfig**: 输出配置
- 输出表达式
- 数据类型
- 启用状态

### 3. 代码生成器 (src/generators/)

**CodeGenerator**: 通用代码生成器
- 生成Markdown文档
- 支持Jinja2模板

**STLGenerator**: STL代码生成器
- 生成结构化文本代码
- 支持所有TIA V21功能
- 可导入TIA Portal

**XMLGenerator**: XML导出生成器
- 标准XML格式
- 便于集成和处理

## 使用示例

### 示例1：创建简单配置

```python
from src.core import TIAConfigurator
from src.models import *

# 创建配置器
configurator = TIAConfigurator()

# 创建新配置
configurator.create_config(
    project_name="我的控制系统",
    version="1.0.0",
    author="我的名字"

# 添加参数
configurator.config.add_parameter(ControlParameter(
    name="setpoint",
    data_type=DataType.REAL,
    param_type=ParameterType.INPUT,
    description="设定值",
    min_value=0.0,
    max_value=100.0,
    unit="°C"
))

# 验证配置
if configurator.validate():
    print("✓ 配置验证成功")
    
    # 生成代码
    configurator.generate_stl_code("output.stl")
    configurator.generate_documentation("output.md")
    print("✓ 代码生成完成")
```

### 示例2：加载和修改配置

```python
# 加载配置
configurator.load_config("config/temperature_control.yaml")

# 修改配置
configurator.config.loop_time = 0.05
configurator.config.enable_redundancy = True

# 验证并导出
if configurator.validate():
    configurator.export_config("modified_config.yaml")
```

### 示例3：复杂配置

```python
# 创建PID控制系统配置
config = TIAConfig(
    project_name="PID控制系统",
    control_mode=ControlMode.HYBRID,
    loop_time=0.05
)

# 添加多个参数
for name, desc in [("kp", "比例"), ("ki", "积分"), ("kd", "微分")]:
    config.add_parameter(ControlParameter(
        name=name,
        data_type=DataType.REAL,
        param_type=ParameterType.INPUT,
        description=desc
    ))

# 添加多个告警
for i, (cond, msg) in enumerate([
    ("error > 10", "错误过大"),
    ("sensor_fail", "传感器故障")
]):
    config.add_alarm(AlarmConfig(
        alarm_id=i+1,
        alarm_name=f"Alarm{i+1}",
        condition=cond,
        level=AlarmLevel.ERROR,
        message=msg
    ))
```

## 配置文件格式

### YAML格式示例

```yaml
project_name: "温度控制系统"
version: "1.0.0"
author: "自动化部门"

control_mode: "AUTO"
loop_time: 0.1
mcp_path: "C:/Example/MCP"
mcp_license_key: "EXAMPLE-ONLY"

parameters:
  - name: "setpoint"
    data_type: "REAL"
    param_type: "INPUT"
    min_value: 0.0
    max_value: 100.0
    unit: "°C"
    default_value: 25.0

alarms:
  - alarm_id: 1
    alarm_name: "过温度"
    condition: "feedback > 95"
    level: "ERROR"
    message: "温度过高"

outputs:
  - output_id: 1
    output_name: "heat_output"
    data_type: "REAL"
    value_expr: "kp * (setpoint - feedback)"
```

## 依赖包

- **pydantic**: 数据验证
- **pyyaml**: YAML文件处理
- **jinja2**: 模板引擎
- **pytest**: 测试框架

## 开发指南

### 运行测试

```bash
# 运行所有测试
python -m pytest tests/ -v

# 运行特定测试
python -m pytest tests/test_models.py::TestControlParameter -v

# 运行并生成覆盖率报告
python -m pytest tests/ --cov=src --cov-report=html
```

### 代码风格

项目使用Black进行代码格式化：

```bash
black src/ tests/
```

### 类型检查

使用mypy进行类型检查：

```bash
mypy src/
```

## 输出示例

### 生成的STL代码
```stl
(* 项目: 温度控制系统 *)
(* 版本: 1.0.0 *)

VAR
    setpoint: REAL := 25.0; (* 目标温度 *)
    feedback: REAL; (* 实际温度 *)
    kp: REAL := 1.0; (* 比例增益 *)
END_VAR

PROGRAM TIA_Main
BEGIN
    // 主控制逻辑
    IF gInput.bEnable THEN
        gVar.setpoint := gInput.setpoint;
        gVar.feedback := gInput.feedback;
    END_IF;
END_PROGRAM
```

### 生成的文档
- 项目信息表
- 参数定义表
- 告警配置表
- 输出配置表
- Markdown格式，便于查阅

## 常见问题

**Q: 如何导入生成的STL代码到TIA Portal?**
A: 将生成的.stl文件复制到项目中，然后在TIA Portal中创建新的程序块，使用"导入"功能导入代码。

**Q: 支持哪些数据类型?**
A: 支持BOOL, INT, DINT, REAL, STRING, TIME等基本数据类型。

**Q: 如何添加自定义属性?**
A: 在TIAConfig中使用custom_properties字典添加任意键值对。

**Q: 是否支持中文参数名?**
A: 支持，但建议使用英文参数名以保证TIA Portal的兼容性。

## 路线图

- [ ] 支持更多数据类型
- [ ] 增强表达式验证
- [ ] 支持参数分组
- [ ] 支持多语言
- [ ] Web界面
- [ ] VS Code插件

## 贡献

欢迎提交Issue、建议和Pull Request！

## 许可证

MIT License

## 更新日志

### v1.0.0 (2024)
- 初始版本发布
- 基础功能实现
- 文档和示例完善
