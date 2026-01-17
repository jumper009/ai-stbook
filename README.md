# AI研学旅游课程与线路设计系统

基于《研学旅游课程与线路设计指南》（LB/T 094—2024）规范的AI辅助设计系统。

## 功能特性

### 核心功能
- **课程设计**：根据研学主题、年龄段、时长和地点智能生成课程设计方案
- **线路设计**：整合课程、住宿、交通、餐饮等要素，科学规划研学旅游线路
- **手册生成**：
  - 指导手册（附录A）：供研学旅游指导人员使用
  - 研学手册（附录B）：供参与者学习使用
  - 产品说明书（附录C）：用于产品发布
  - 工作手册（附录D）：供服务团队使用

### 用户系统
- **注册登录**：支持用户注册和登录功能
- **用户管理**：管理员可以管理所有用户，包括编辑角色和状态
- **权限控制**：区分普通用户和管理员权限
- **系统设置**：管理员可以配置系统参数

## 项目结构

```
ai-stbook/
├── models.py              # 数据模型定义
├── user_models.py         # 用户模型定义
├── database.py            # 数据库管理（JSON存储）
├── ai_generator.py        # AI生成器模块
├── app.py                 # Flask应用主文件
├── requirements.txt       # 依赖包列表
├── README.md             # 项目文档
├── update_nav.py         # 导航栏更新脚本
├── data/                 # 数据目录（自动创建）
│   ├── users.json       # 用户数据
│   └── settings.json    # 系统设置
├── templates/             # HTML模板
│   ├── landing.html     # 广告引导页
│   ├── auth.html       # 注册登录页面
│   ├── index.html      # 首页
│   ├── index_simple.html # 简化首页（用于EdgeOne Pages）
│   ├── course_design.html # 课程设计页面
│   ├── line_design.html   # 线路设计页面
│   ├── manuals.html       # 手册生成页面
│   ├── user_management.html # 用户管理页面
│   └── settings.html     # 系统设置页面
├── EDGEONE_DEPLOYMENT.md  # EdgeOne Pages部署指南
└── 规范文件.pdf           # LB/T 094—2024规范文件
```

## 安装与运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
python app.py
```

应用将在 `http://127.0.0.1:5000` 启动。

### 3. 访问应用

在浏览器中打开 `http://127.0.0.1:5000` 即可使用。

## 使用说明

### 首次使用

1. 访问 `http://127.0.0.1:5000`，系统会自动创建默认管理员账号
2. 在注册页面创建第一个账号，该账号将自动成为管理员
3. 使用管理员账号登录，可以在"用户管理"页面管理其他用户

### EdgeOne Pages 部署

如果遇到EdgeOne Pages 401错误，请访问简化版本：
- 简化版本：`https://ai-stbook-dojubnezgo.edgeone.cool/simple`
- 完整版本：`https://ai-stbook-dojubnezgo.edgeone.cool/`

详细部署指南请参考 [EDGEONE_DEPLOYMENT.md](EDGEONE_DEPLOYMENT.md)

### 课程设计
1. 访问"课程设计"页面
2. 填写研学主题、年龄段、课程时长和授课地点
3. 点击"生成课程设计方案"
4. 系统将生成符合规范的课程设计提示词
5. 将提示词复制到AI工具中获取详细内容

### 线路设计
1. 访问"线路设计"页面
2. 填写研学主题、目的地、研学天数和出发地
3. 点击"生成线路设计方案"
4. 系统将生成符合规范的线路设计提示词
5. 将提示词复制到AI工具中获取详细内容

### 手册生成
1. 访问"手册生成"页面
2. 选择要生成的手册类型（指导手册、研学手册、产品说明书、工作手册）
3. 填写相应表单
4. 点击生成按钮
5. 系统将生成符合规范的手册提示词
6. 将提示词复制到AI工具中获取详细内容

### 用户管理（管理员）
1. 访问"用户管理"页面
2. 查看所有用户列表
3. 可以编辑用户角色（普通用户/管理员）和状态（启用/禁用）
4. 可以删除用户（不能删除自己）

### 系统设置（管理员）
1. 访问"系统设置"页面
2. 修改系统配置：
   - 站点名称
   - 站点描述
   - 管理员邮箱
   - 最大用户数
   - 是否允许新用户注册
   - 维护模式
3. 点击"保存设置"

## API接口

### 用户认证
- `POST /api/register` - 用户注册
- `POST /api/login` - 用户登录
- `POST /api/logout` - 用户登出
- `GET /api/current_user` - 获取当前用户信息

### 用户管理（管理员）
- `GET /api/users` - 获取所有用户
- `PUT /api/users/<id>` - 更新用户信息
- `DELETE /api/users/<id>` - 删除用户

### 系统设置
- `GET /api/settings` - 获取系统设置
- `PUT /api/settings` - 更新系统设置（管理员）

### 课程和手册生成
- `POST /api/generate_course` - 生成课程设计
- `POST /api/generate_line` - 生成线路设计
- `POST /api/generate_guide_manual` - 生成指导手册
- `POST /api/generate_study_manual` - 生成研学手册
- `POST /api/generate_product_manual` - 生成产品说明书
- `POST /api/generate_work_manual` - 生成工作手册

## 规范依据

本系统严格遵循《研学旅游课程与线路设计指南》（LB/T 094—2024）规范，包括：

- 课程设计原则（教育性、实践性、安全性）
- 课程设计流程（调研设计、主题设计、目标设计、内容设计、实施设计、资料生成、评价优化）
- 线路设计流程（调研设计、要素选择、行程规划、考察评估、实施设计、资料生成、评价优化）
- 四个规范性附录（指导手册、研学手册、产品说明书、工作手册）

## 技术栈

- **后端**：Flask
- **前端**：HTML5, CSS3, JavaScript
- **数据存储**：JSON文件
- **数据处理**：Python dataclasses

## 注意事项

1. 本系统生成的是AI提示词，需要将提示词复制到AI工具（如ChatGPT、Claude等）中获取详细内容
2. 生成的结果需要根据实际情况进行调整和完善
3. 所有设计都应符合LB/T 094—2024规范要求
4. 实际使用时需要考虑安全、法律、文化等因素
5. 用户数据存储在本地JSON文件中，请定期备份

## 许可证

本项目仅供学习和研究使用。
