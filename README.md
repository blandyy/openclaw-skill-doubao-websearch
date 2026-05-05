# openclaw-skill-doubao-websearch

通过火山引擎（Doubao）提供的 Web Search API 实现的联网搜索技能工具。

## 功能特性

- 🔍 **实时网络搜索**: 获取最新的网络信息、新闻、事件等
- 📝 **结构化输出**: 返回包含标题、内容、发布时间的搜索结果
- ⚡ **快速响应**: 基于火山引擎高性能搜索API
- 🔧 **命令行接口**: 简单易用的CLI工具

## 安装

### 环境要求

- Python 3.7+
- pip 包管理器

### 依赖安装

```bash
pip install -r requirements.txt
```

> **注意**: 如果项目中没有 `requirements.txt`，请手动安装依赖：
> ```bash
> pip install click requests
> ```

## 配置

在使用之前，需要设置火山引擎API密钥环境变量：

### Windows (CMD)
```cmd
set DOUBAO_WEBSEARCH_API_KEY=your_api_key_here
```

### Windows (PowerShell)
```powershell
$env:DOUBAO_WEBSEARCH_API_KEY="your_api_key_here"
```

### Linux / macOS
```bash
export DOUBAO_WEBSEARCH_API_KEY=your_api_key_here
```

### 永久配置

将上述命令添加到你的 shell 配置文件（如 `.bashrc`、`.zshrc`）中，实现永久生效。

## 使用方法

### 命令行使用

```bash
python scripts/search.py --text "<搜索关键词>"
```

### 使用示例

#### 1. 搜索新闻
```bash
python scripts/search.py --text "今天新闻top10列表"
```

#### 2. 搜索技术信息
```bash
python scripts/search.py --text "Python 3.12 新特性"
```

#### 3. 搜索实时事件
```bash
python scripts/search.py --text "2026年人工智能最新进展"
```

### 输出示例

```
============================================================
【1】示例新闻标题
发布时间: 2026-05-06 10:00:00
============================================================
这里是搜索到的正文内容...
```

## API 参数说明

搜索请求默认配置：

| 参数 | 值 | 说明 |
|------|----|------|
| SearchType | web | 搜索类型 |
| Count | 10 | 返回结果数量 |
| NeedContent | True | 是否返回正文内容 |
| NeedUrl | True | 是否返回URL |
| NeedSummary | True | 是否返回摘要 |
| TimeRange | OneYear | 搜索时间范围 |

## 项目结构

```
openclaw-skill-doubao-websearch/
├── LICENSE           # 许可证文件
├── README.md         # 项目说明文档
├── SKILL.md          # 技能配置说明
└── scripts/
    └── search.py     # 搜索脚本主文件
```

## 开发

如需修改搜索参数，可以编辑 `scripts/search.py` 中的 `payload` 字典：

```python
payload = {
    "Query": text,
    "SearchType": "web",
    "Count": 10,  # 修改返回数量
    "Filter": {"NeedContent": True, "NeedUrl": True},
    "NeedSummary": True,
    "TimeRange": "OneYear",  # 修改时间范围
}
```

## 故障排除

### 1. "未设置环境变量 DOUBAO_WEBSEARCH_API_KEY"
- 确保已正确设置环境变量
- 检查环境变量名称拼写是否正确

### 2. 请求失败
- 检查网络连接
- 验证API密钥是否有效
- 确认火山引擎服务是否正常运行

### 3. 未找到搜索结果
- 尝试使用不同的搜索关键词
- 检查关键词是否过于模糊

## 获取 API 密钥

1. [访问火山引擎官方网站](https://www.volcengine.com/docs/87772/2272953?lang=zh)
2. 注册/登录账号
3. 获取 Web Search API 密钥
4. 将密钥设置为环境变量

## 许可证

详见 [LICENSE](LICENSE) 文件。
