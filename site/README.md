# SEU-Learning-Materials 静态站点

本目录是 GitHub Pages 的静态站点源文件，直接部署，不需要后端、账号或第三方追踪。

## 内容来源

站点数据由脚本从仓库现有内容生成，不手工虚构课程或条目：

- `manifest.json` / `tool-chains/data/catalog.json`：分类、课程、文件数、体积、更新时间
- 根 `README.md`：工具、脚本与模板、常用网址、未入库课程项目引用
- `Course-Sharing/教务处/来源说明/Release-2024-02-20/README.md`：Release 资产说明

生成命令（在工作区根目录执行）：

```bash
python tool-chains/scripts/build_site.py
```

生成结果写入 `site/data.json`。

## 部署

- 部署分支：`master`
- 部署目录：`site/`
- 部署方式：GitHub Actions workflow `pages`（`.github/workflows/pages.yml`）
- 站点地址：https://himetuki.github.io/SEU-Learning-Materials/

Pages 设置为 **GitHub Actions**，不部署整个仓库根目录；`site/` 不含后端代码与第三方脚本。

## 浏览器支持

使用现代浏览器支持的 `fetch`、CSS Grid、`<dialog>` 与 `prefers-reduced-motion`；无第三方字体、统计脚本或追踪像素。
