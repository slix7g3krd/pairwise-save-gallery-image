# pairwise-save-gallery-image

## 领域

应用开发

## 主题

长按保存图片到相册

## 说明

权限按前置申请、批量按逐项结果、写入按原子提交。

## 目录

- `mobile/__init__.py`
- `mobile/savegallery.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_savegallery.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
