"""MK-提示词预设图库（MK_PromptPresetGallery）

一个多行提示词文本框，下方两个按钮：
- 「预设图库」：弹出图片化预设库面板，点缩略图把提示词填进文本框；
- 「当前提示词存为预设」：把文本框内容存进某个自建分类。

面板数据分两块：
- 内置素材 web/ppg_data/（只读，由 tools/build_ppg_templates.py 生成）；
- 自建分类与素材走后端路由 /mk_ppg/*（见 mk_ppg_store.py），落在
  <ComfyUI>/user/default/MKPrompt Preset/。
"""

from comfy_api.latest import io


class MKPromptPresetGallery(io.ComfyNode):
    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="MK_PromptPresetGallery",
            display_name="MK-提示词预设图库",
            category="MK节点",
            description="提示词文本框 + 「预设图库」面板：点缩略图把预设提示词填进文本框。",
            search_aliases=["prompt preset", "prompt gallery", "提示词预设", "预设图库"],
            inputs=[
                io.String.Input("text", display_name="提示词", multiline=True, dynamic_prompts=True),
            ],
            outputs=[
                io.String.Output("STRING", display_name="提示词"),
            ],
        )

    @classmethod
    def execute(cls, text) -> io.NodeOutput:
        return io.NodeOutput(text)
