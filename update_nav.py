"""
批量更新导航栏脚本
"""

import os
import re

# 导航栏模板
nav_template = '''            <nav>
                <ul>
                    <li><a href="/">首页</a></li>
                    <li><a href="/course_design">课程设计</a></li>
                    <li><a href="/line_design">线路设计</a></li>
                    <li><a href="/manuals">手册生成</a></li>
                    <li id="userManagementLink" style="display: none;"><a href="/user_management">用户管理</a></li>
                    <li><a href="/settings">系统设置</a></li>
                    <li><a href="/logout">登出</a></li>
                </ul>
            </nav>'''

# JavaScript模板
js_template = '''
    <script>
        async function loadCurrentUser() {
            try {
                const response = await fetch('/api/current_user');
                const data = await response.json();

                if (data.success && data.user.role === 'admin') {
                    document.getElementById('userManagementLink').style.display = 'block';
                }
            } catch (error) {
                console.error('获取用户信息失败:', error);
            }
        }

        loadCurrentUser();
    </script>'''

# 需要更新的页面
pages_to_update = [
    'course_design.html',
    'line_design.html',
    'manuals.html'
]

templates_dir = 'templates'

for page in pages_to_update:
    file_path = os.path.join(templates_dir, page)
    
    if not os.path.exists(file_path):
        print(f"跳过 {page}：文件不存在")
        continue
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 查找并替换导航栏
    nav_pattern = r'<nav>\s*<ul>.*?</ul>\s*</nav>'
    if re.search(nav_pattern, content, re.DOTALL):
        content = re.sub(nav_pattern, nav_template, content, flags=re.DOTALL)
        print(f"已更新 {page} 的导航栏")
    else:
        print(f"{page} 未找到导航栏")
    
    # 检查是否已有JavaScript
    if '</script>' not in content or 'loadCurrentUser' not in content:
        # 在</body>前添加JavaScript
        content = content.replace('</body>', js_template + '\n</body>')
        print(f"已添加 {page} 的JavaScript")
    else:
        print(f"{page} 已有JavaScript")
    
    # 保存文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"完成 {page} 的更新\n")

print("所有页面更新完成！")
