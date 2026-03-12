# PWA 图标生成指南

## 📱 图标尺寸要求

PWA 需要以下尺寸的图标：

- 72x72
- 96x96
- 128x128
- 144x144
- 152x152
- 192x192
- 384x384
- 512x512 (主图标)
- 512x512 (maskable - 可选)

## 🎨 快速生成图标

### 方法 1：在线工具（推荐）

1. 访问 [PWA Asset Generator](https://www.pwabuilder.com/imageGenerator)
2. 上传你的主图标（建议 512x512 或更大的 PNG 图片）
3. 选择生成所有尺寸
4. 下载生成的图标包
5. 将图标文件复制到 `public/icons/` 目录

### 方法 2：使用 ImageMagick

如果你有 ImageMagick，可以批量生成：

```bash
# 安装 ImageMagick
# macOS: brew install imagemagick
# Ubuntu: sudo apt-get install imagemagick
# Windows: 下载安装 https://imagemagick.org

# 生成所有尺寸
convert icon-512x512.png -resize 72x72 icon-72x72.png
convert icon-512x512.png -resize 96x96 icon-96x96.png
convert icon-512x512.png -resize 128x128 icon-128x128.png
convert icon-512x512.png -resize 144x144 icon-144x144.png
convert icon-512x512.png -resize 152x152 icon-152x152.png
convert icon-512x512.png -resize 192x192 icon-192x192.png
convert icon-512x512.png -resize 384x384 icon-384x384.png
```

### 方法 3：使用 Figma 或 Photoshop

1. 设计一个 512x512 的图标
2. 导出为不同尺寸
3. 确保背景是透明的（PNG 格式）

## 🎯 图标设计建议

### 小智图标设计思路
- **颜色**：蓝色系（#4A90E2）作为主色调
- **形状**：圆角正方形或圆形
- **元素**：
  - 一个简单的机器人头像 🤖
  - 或者一个对话气泡 💬
  - 或者首字母"小"或"智"
- **风格**：扁平化、简洁、现代

### 最佳实践
- ✅ 使用简单的形状和颜色
- ✅ 确保在小尺寸下仍然清晰可见
- ✅ 考虑深色背景和浅色背景
- ✅ 避免过多细节
- ✅ 使用透明背景

## 🔄 临时使用（开发阶段）

在开发阶段，你可以使用以下占位符：

1. 使用在线生成工具创建一个简单的图标
2. 或者使用表情符号作为临时图标
3. 部署后再更换为正式图标

## 📦 推荐的图标资源

- [IconScout](https://iconscout.com/) - 免费图标素材
- [Flaticon](https://www.flaticon.com/) - 图标库
- [Icons8](https://icons8.com/) - 免费图标
- [Heroicons](https://heroicons.com/) - SVG 图标

## ⚠️ 注意事项

- 图标文件必须是 PNG 格式
- 建议使用透明背景
- 确保图标在不同尺寸下都能清晰显示
- maskable 图标应该适应任何形状的背景（如 Android 的自适应图标）

## 🚀 下一步

生成图标后，将所有图标文件放入 `public/icons/` 目录，确保文件名与 `manifest.json` 中的配置一致。
