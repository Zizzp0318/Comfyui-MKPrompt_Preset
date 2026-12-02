"""Comfyui-MKPrompt_Preset —— MK-提示词预设图库（MK_PromptPresetGallery）。

从 Comfyui-MKnode 单独拆出来的插件，只装这一个节点所需的东西：
节点本体（nodes/）、前端面板（web/prompt_preset_gallery.js）、内置素材
（web/ppg_data/）、用户数据路由（mk_ppg_store.py，落
<ComfyUI>/user/default/MKPrompt Preset/）。

node id 与显示名沿用原插件，工作流可以直接换过来用。
"""

from .nodes import MKPromptPresetGallery

WEB_DIRECTORY = "./web"

# /mk_ppg/*（分类树、素材、上传、移动、真删除分类），import 即注册
from . import mk_ppg_store  # noqa: E402,F401

NODE_CLASS_MAPPINGS = {
    "MK_PromptPresetGallery": MKPromptPresetGallery,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "MK_PromptPresetGallery": "MK-提示词预设图库",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
