# Comfyui-MKPrompt_Preset

MK-提示词预设图库，从 Comfyui-MKnode 插件里单独拆出来的子集。
节点 id 与显示名沿用原插件（`MK_PromptPresetGallery` / `MK-提示词预设图库`），已有工作流可直接换过来。

## 节点

分类「MK节点」，一个多行提示词文本框，两个按钮：

- **预设图库**：开关式悬浮面板（不是模态框）。左栏是「内置预设」「我的预设」两个视图、内置分组
  「写真图片」（11 个场景子分类，只读）、以及自建分类（可嵌套）；右栏是缩略图网格。面板里的最小单位
  统一叫**预设**（图 + 标题 + 提示词）。
  - **分类**：点分类名切换视图并展开 / 收起子分类（最多 4 层），网格里显示该分类及其子孙的预设。
  - **分类操作**：鼠标移到分类行上，行尾出现 `⋯`（右键同一菜单）：新建子分类 / 重命名 /
    上移 / 下移 / 删除分类。同级分类不允许重名，重名会被拒绝并保留输入。
  - **选分类是级联列**：右键卡片的「移动到分类…」和节点按钮「当前提示词存为预设」都用多级列选择器——
    先把一级分类列出来，悬停有子分类的项就在右侧展开下一级，点任意一项即选中并关闭。
  - 面板不挡画布：点画布上的节点、拖线都不会关掉它，可以一边挑一边改；拖标题栏移动，位置记在
    `localStorage`，再点「预设图库」按钮即收起。
  - **单击卡片** = 把提示词填进节点文本框并复制到剪贴板（不排序、不改内容）。
  - **拖卡片左上角的 `≡` 把手** = 调整顺序（拖到同分类另一张卡片上放到它的位置）或拖到左侧分类换分类。
    卡片主体不可拖，避免"想点一下却动了顺序"。
  - **底部操作栏**：选中一张自建预设后显示「第 N / 共 M 条」（汇总视图里带分类名）以及
    编辑 / 上移 / 下移 / 移最前 / 移最后 / 删除。删除预设、删除分类的确认都在这里就地展开
    "删除 / 取消"，不会再跳到左栏底部。
  - **搜索框**（标题栏右侧）：按标题 + 提示词过滤当前视图，Esc 先清空搜索、再按一次才关面板。
  - **内置预设可收藏**：卡片右上角 `＋`（或右键「收藏到我的预设…」）选一个自建分类，后端把
    `web/ppg_data` 里的图拷进你的分类目录并建条目；内置预设本身不会被改动。
  - **右键菜单**只剩内容相关三项：编辑预设 / 移动到分类… / 删除预设（走底部确认）。
  - 自建预设可加标题：编辑弹窗顶部的标题栏（最长 60 字），显示在卡片缩略图下方；顺序按
    `items.json` 的数组顺序持久化。
  - 编辑、排序、删除后网格就地刷新并**保留滚动位置**，不会跳回顶部。
  - 删除预设会把图片文件一起删掉（`/mk_ppg/rmitem`）；删除分类仍是整个目录真删。
- **当前提示词存为预设**：把文本框内容存进选中的自建分类（没有分类时落到「未分类」）。

## 数据位置

| 内容 | 位置 | 说明 |
| --- | --- | --- |
| 内置素材 | `web/ppg_data/` | 只读，8763 条 / 61 MB，`manifest.json` + `cat_*.json` + `img/` |
| 自建分类树 | `<ComfyUI>/user/default/MKPrompt Preset/tree.json` | 可嵌套的分类树 |
| 分类素材条目 | `<ComfyUI>/user/default/MKPrompt Preset/<分类 id>/items.json` | `[{"f": 图, "p": 提示词, "n": 标题, "t": 时间戳}]`，数组顺序即网格顺序 |
| 素材图 | `<ComfyUI>/user/default/MKPrompt Preset/<分类 id>/0001.webp` | 上传后统一转 WebP，长边 320 |

删除分类是真删除：分类目录连同 `items.json` 与全部素材图一起删掉。

## 后端路由

`mk_ppg_store.py` 导入即注册（见 `__init__.py`）：

| 方法与路径 | 作用 |
| --- | --- |
| `GET /mk_ppg/tree` | 分类树，每个节点带 `count` |
| `POST /mk_ppg/tree` | 保存分类树 |
| `GET /mk_ppg/items?cat=<id>` | 该分类素材条目 |
| `POST /mk_ppg/items?cat=<id>` | 保存该分类素材条目（排序也走这里） |
| `POST /mk_ppg/upload?cat=<id>` | multipart 上传（`prompt` + 可选 `title` / `image`） |
| `POST /mk_ppg/setimage?cat=<id>&index=<n>` | multipart 换图：给已有素材换/补图，旧图删掉 |
| `POST /mk_ppg/import` | JSON `{cat, src, prompt, title}`：把内置预设的图从 `web/ppg_data` 拷进该分类 |
| `POST /mk_ppg/rmitem?cat=<id>&index=<n>` | 删掉一条预设，图片文件一起删 |
| `POST /mk_ppg/move` | 素材换分类，图片文件一起搬 |
| `POST /mk_ppg/rmcat?cat=<id>` | 真删除该分类目录 |
| `GET /mk_ppg/asset?cat=<id>&f=<名>` | 素材图 |

`import` 的 `src` 是内置素材相对 `web/ppg_data` 的路径（如 `img/mengmei/v1/0001.webp`），
后端会做 realpath 包含校验，越界或非图片一律拒绝。

### 并发写保护（rev）

每个分类的版本号 = 其 `items.json` 的 `st_mtime_ns`，**作为字符串传递**（纳秒约 1.8×10¹⁸，超过
JS 安全整数 2⁵³，走 JSON 数字会丢精度，前端回传后永远对不上）。`GET/POST /mk_ppg/items` 与
`POST /mk_ppg/rmitem` 都会带上/接受 `rev`：

- 请求里的 `rev` 与当前不一致 → 返回 `409`，响应体带当前 `items` 和 `rev`；
- 前端遇到 409 会提示「这个分类刚在别处被改过，已刷新」并重新拉取，不会用旧数组覆盖另一个标签页的修改；
- 不带 `rev` 的请求（脚本直连）保持原行为，不做校验。

## 重建内置素材

需要 Pillow（ComfyUI 本体自带，本插件无额外依赖）。

```bash
# 整体重建（会先清空 web/ppg_data/img/）
python tools/build_ppg_templates.py "写真提示词汇总.html" [...]
python tools/build_ppg_templates.py --width 180 --quality 72 "写真提示词汇总.html"

# 只往某个分类追加，不动其它分类
python tools/import_gallery_html.py --html "画廊.html" --cat-id mengmei --cat-name 萌妹
```

## 文件结构

```
__init__.py                     注册节点、WEB_DIRECTORY、导入时注册 /mk_ppg/* 路由
mk_ppg_store.py                 用户数据存储与路由（与原插件一致）
nodes/prompt_preset_gallery.py  节点本体（V3 schema）
web/prompt_preset_gallery.js    预设面板、存为预设菜单、上传/移动/删除交互
web/ppg_data/                   内置素材
tools/                          内置素材生成脚本
```
