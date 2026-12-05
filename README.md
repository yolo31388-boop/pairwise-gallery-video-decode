# pairwise-gallery-video-decode

## 领域

应用开发

## 主题

相册视频首帧与解码

## 说明

首帧按预解码、解码器按切换释放、方向按元数据应用。

## 目录

- `mobile/__init__.py`
- `mobile/galleryvideo.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_galleryvideo.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
