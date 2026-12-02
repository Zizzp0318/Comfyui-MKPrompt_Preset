"""本插件的节点汇总。

新增节点时：
1. 在 nodes/ 下新建模块（如 nodes/my_node.py）
2. 从模块导入节点类
3. 在根 __init__.py 里加进 NODE_CLASS_MAPPINGS / NODE_DISPLAY_NAME_MAPPINGS
"""

from .prompt_preset_gallery import MKPromptPresetGallery

__all__ = ["MKPromptPresetGallery"]
