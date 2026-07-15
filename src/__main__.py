"""主入口点"""

import argparse
import logging
import sys
from pathlib import Path

# 添加src到路径
sys.path.insert(0, str(Path(__file__).parent))

from src.core import TIAConfigurator
from src.utils import setup_logger


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="TIA V21自动组态代码生成工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例：
  # 从YAML加载配置并生成STL代码
  python -m tia_autocode load -c config/temperature_control.yaml -o output.stl
  
  # 生成配置文档
  python -m tia_autocode load -c config/temperature_control.yaml --doc output.md
  
  # 导出为XML
  python -m tia_autocode load -c config/temperature_control.yaml --xml output.xml
        """
    )
    
    parser.add_argument('--version', action='version', version='%(prog)s 1.0.0')
    parser.add_argument('--log', default='INFO', help='日志级别 (DEBUG, INFO, WARNING, ERROR)')
    
    subparsers = parser.add_subparsers(dest='command', help='命令')
    
    # load命令
    load_parser = subparsers.add_parser('load', help='加载配置文件')
    load_parser.add_argument('-c', '--config', required=True, help='配置文件路径')
    load_parser.add_argument('-o', '--output', help='STL输出文件路径')
    load_parser.add_argument('--doc', help='生成文档文件路径')
    load_parser.add_argument('--xml', help='生成XML文件路径')
    load_parser.add_argument('--export', help='导出配置文件路径')
    
    # validate命令
    validate_parser = subparsers.add_parser('validate', help='验证配置文件')
    validate_parser.add_argument('-c', '--config', required=True, help='配置文件路径')
    
    # info命令
    info_parser = subparsers.add_parser('info', help='显示配置信息')
    info_parser.add_argument('-c', '--config', required=True, help='配置文件路径')
    
    # example命令
    subparsers.add_parser('example', help='运行示例程序')
    
    args = parser.parse_args()
    
    # 设置日志
    logger = setup_logger('tia-autocode', level=getattr(logging, args.log))
    
    # 处理命令
    if args.command == 'load':
        handle_load(args, logger)
    elif args.command == 'validate':
        handle_validate(args, logger)
    elif args.command == 'info':
        handle_info(args, logger)
    elif args.command == 'example':
        handle_example(logger)
    else:
        parser.print_help()


def handle_load(args, logger):
    """处理load命令"""
    configurator = TIAConfigurator()
    
    # 加载配置
    if not configurator.load_config(args.config):
        logger.error("加载配置失败")
        return False
    
    # 验证配置
    if not configurator.validate():
        logger.error("配置验证失败")
        return False
    
    # 生成STL代码
    if args.output:
        if configurator.generate_stl_code(args.output):
            logger.info(f"STL代码已生成: {args.output}")
        else:
            logger.error("生成STL代码失败")
    
    # 生成文档
    if args.doc:
        if configurator.generate_documentation(args.doc):
            logger.info(f"文档已生成: {args.doc}")
        else:
            logger.error("生成文档失败")
    
    # 生成XML
    if args.xml:
        if configurator.generate_xml_export(args.xml):
            logger.info(f"XML已生成: {args.xml}")
        else:
            logger.error("生成XML失败")
    
    # 导出配置
    if args.export:
        if configurator.export_config(args.export):
            logger.info(f"配置已导出: {args.export}")
        else:
            logger.error("导出配置失败")


def handle_validate(args, logger):
    """处理validate命令"""
    configurator = TIAConfigurator()
    
    if not configurator.load_config(args.config):
        logger.error("加载配置失败")
        return False
    
    if configurator.validate():
        logger.info("✓ 配置验证成功")
        return True
    else:
        logger.error("✗ 配置验证失败")
        return False


def handle_info(args, logger):
    """处理info命令"""
    configurator = TIAConfigurator()
    
    if not configurator.load_config(args.config):
        logger.error("加载配置失败")
        return False
    
    summary = configurator.get_config_summary()
    
    print("\n配置信息:")
    print("-" * 50)
    for key, value in summary.items():
        print(f"{key:.<30} {value}")
    print("-" * 50)


def handle_example(logger):
    """处理example命令"""
    logger.info("运行示例程序...")
    
    # 导入示例
    sys.path.insert(0, str(Path(__file__).parent / 'examples'))
    from quickstart import example_basic, example_advanced
    
    example_basic()
    example_advanced()


if __name__ == '__main__':
    main()
