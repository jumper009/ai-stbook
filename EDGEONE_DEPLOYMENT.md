# EdgeOne Pages 部署问题诊断与解决方案

## 问题现象

访问 `https://ai-stbook-dojubnezgo.edgeone.cool/` 时出现 401 UNAUTHORIZED 错误。

## 可能原因分析

### 1. EdgeOne Pages 认证问题
EdgeOne Pages 可能需要特定的认证机制才能访问。

### 2. 部署配置问题
EdgeOne Pages 的部署配置可能不正确。

### 3. 文件路径问题
EdgeOne Pages 可能无法正确识别文件路径。

### 4. 服务器权限问题
EdgeOne Pages 的服务器权限设置可能阻止了访问。

## 解决方案

### 方案一：检查 EdgeOne Pages 部署配置

1. 登录 EdgeOne 账号
2. 进入项目设置
3. 检查 Pages 部署配置：
   - 确认部署分支是否正确（通常是 main 或 master）
   - 检查部署目录是否正确（通常是根目录 /）
   - 检查是否需要认证设置

### 方案二：使用标准静态页面部署

EdgeOne Pages 可能对某些静态页面有特殊要求。建议：

1. 确保所有资源文件（CSS、JS）都是相对路径
2. 避免使用绝对路径
3. 检查是否有跨域问题

### 方案三：创建简化的部署版本

创建一个更简单的 index.html 版本，移除可能导致问题的元素：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI研学旅游课程与线路设计系统</title>
    <style>
        body {
            font-family: 'Microsoft YaHei', Arial, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            padding: 40px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        h1 {
            color: #333;
            margin-bottom: 20px;
        }
        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }
        .feature {
            padding: 20px;
            background: #f8f9fa;
            border-radius: 10px;
        }
        .btn {
            display: inline-block;
            padding: 12px 30px;
            background: #667eea;
            color: white;
            text-decoration: none;
            border-radius: 8px;
            margin: 10px 10px 10px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>AI研学旅游课程与线路设计系统</h1>
        <p>基于《研学旅游课程与线路设计指南》（LB/T 094—2024）规范</p>
        
        <div class="features">
            <div class="feature">
                <h3>📚 课程设计</h3>
                <p>智能生成研学课程方案</p>
            </div>
            <div class="feature">
                <h3>🗺️ 线路设计</h3>
                <p>科学规划研学旅游线路</p>
            </div>
            <div class="feature">
                <h3>📖 手册生成</h3>
                <p>自动生成四种规范手册</p>
            </div>
        </div>
        
        <div>
            <a href="/auth" class="btn">开始使用</a>
        </div>
    </div>
</body>
</html>
```

### 方案四：使用其他部署平台

如果 EdgeOne Pages 问题持续存在，建议使用其他部署平台：

#### 1. Vercel
```bash
npm install -g vercel
vercel
```

#### 2. Netlify
```bash
npm install -g netlify-cli
netlify deploy --prod
```

#### 3. GitHub Pages
直接在 GitHub 仓库设置中启用 GitHub Pages。

#### 4. Cloudflare Pages
在 Cloudflare 仪表板中连接 GitHub 仓库并启用 Pages。

### 方案五：联系 EdgeOne 支持

如果以上方案都无法解决问题，建议：

1. 查看 EdgeOne Pages 文档
2. 联系 EdgeOne 技术支持
3. 检查是否有已知的部署问题

## 临时解决方案

在问题解决之前，可以：

1. 使用本地开发服务器访问：`http://127.0.0.1:5000`
2. 使用 GitHub Pages 访问：`https://jumper009.github.io/ai-stbook/`
3. 使用 Gitee Pages 访问：`https://jumper009.gitee.io/ai-stbook/`

## 检查清单

- [ ] EdgeOne Pages 部署配置正确
- [ ] 文件路径正确
- [ ] 没有认证问题
- [ ] 网络连接正常
- [ ] 文件权限正确

## 下一步行动

1. 尝试方案一：检查 EdgeOne Pages 配置
2. 如果无效，尝试方案二：创建简化版本
3. 如果仍然无效，考虑方案四：切换部署平台
4. 记录所有尝试和结果
5. 联系 EdgeOne 支持获取帮助
