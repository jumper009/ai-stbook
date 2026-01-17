"""
研学旅游课程与线路设计系统 - Web应用
基于 LB/T 094—2024 规范
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from functools import wraps
from ai_generator import CourseDesignAssistant
from models import AgeGroup
from database import db
from user_models import User, SystemSettings

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

assistant = CourseDesignAssistant()

AGE_GROUP_MAP = {
    'PRIMARY': '小学',
    'JUNIOR': '初中',
    'SENIOR': '高中',
    'UNIVERSITY': '大学',
    'ADULT': '成人'
}

def get_age_group(value):
    """获取年龄段枚举"""
    if value in AGE_GROUP_MAP:
        return AgeGroup(AGE_GROUP_MAP[value])
    return AgeGroup(value)

def login_required(f):
    """登录验证装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """管理员验证装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth'))
        if session.get('role') != 'admin':
            return jsonify({'success': False, 'message': '需要管理员权限'}), 403
        return f(*args, **kwargs)
    return decorated_function


@app.route('/')
def index():
    """首页"""
    if 'user_id' in session:
        return render_template('index.html')
    return render_template('index_simple.html')


@app.route('/landing')
def landing():
    """广告引导页"""
    return render_template('landing.html')


@app.route('/simple')
def index_simple():
    """简化首页（用于EdgeOne Pages部署）"""
    return render_template('index_simple.html')


@app.route('/auth')
def auth():
    """注册登录页面"""
    return render_template('auth.html')


@app.route('/register')
def register():
    """注册页面"""
    return render_template('auth.html')


@app.route('/login')
def login():
    """登录页面"""
    return render_template('auth.html')


@app.route('/logout')
def logout():
    """登出"""
    session.clear()
    return redirect(url_for('auth'))


@app.route('/course_design')
@login_required
def course_design():
    """课程设计页面"""
    return render_template('course_design.html')


@app.route('/line_design')
@login_required
def line_design():
    """线路设计页面"""
    return render_template('line_design.html')


@app.route('/manuals')
@login_required
def manuals():
    """手册生成页面"""
    return render_template('manuals.html')


@app.route('/user_management')
@admin_required
def user_management():
    """用户管理页面"""
    return render_template('user_management.html')


@app.route('/settings')
@login_required
def settings():
    """系统设置页面"""
    return render_template('settings.html')


@app.route('/api/register', methods=['POST'])
def api_register():
    """注册API"""
    data = request.json
    
    username = data.get('username', '').strip()
    email = data.get('email', '').strip()
    password = data.get('password', '')
    
    if not username or not email or not password:
        return jsonify({'success': False, 'message': '请填写完整信息'})
    
    user = db.create_user(username, email, password)
    
    if user:
        return jsonify({'success': True, 'message': '注册成功'})
    else:
        return jsonify({'success': False, 'message': '用户名或邮箱已存在'})


@app.route('/api/login', methods=['POST'])
def api_login():
    """登录API"""
    data = request.json
    
    username = data.get('username', '').strip()
    password = data.get('password', '')
    
    if not username or not password:
        return jsonify({'success': False, 'message': '请填写用户名和密码'})
    
    user = db.get_user_by_username(username)
    
    if user and db.verify_password(user, password):
        if not user.is_active:
            return jsonify({'success': False, 'message': '账号已被禁用'})
        
        db.update_last_login(user.id)
        session['user_id'] = user.id
        session['username'] = user.username
        session['role'] = user.role
        
        return jsonify({'success': True, 'message': '登录成功'})
    else:
        return jsonify({'success': False, 'message': '用户名或密码错误'})


@app.route('/api/logout', methods=['POST'])
def api_logout():
    """登出API"""
    session.clear()
    return jsonify({'success': True, 'message': '登出成功'})


@app.route('/api/current_user', methods=['GET'])
def api_current_user():
    """获取当前用户信息"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': '未登录'})
    
    return jsonify({
        'success': True,
        'user': {
            'id': session['user_id'],
            'username': session['username'],
            'role': session['role']
        }
    })


@app.route('/api/users', methods=['GET'])
@admin_required
def api_get_users():
    """获取所有用户"""
    users = db.get_all_users()
    users_list = []
    for user in users:
        users_list.append({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'role': user.role,
            'created_at': user.created_at.isoformat(),
            'last_login': user.last_login.isoformat() if user.last_login else None,
            'is_active': user.is_active
        })
    return jsonify({'success': True, 'users': users_list})


@app.route('/api/users/<int:user_id>', methods=['PUT'])
@admin_required
def api_update_user(user_id):
    """更新用户"""
    data = request.json
    
    update_data = {}
    if 'role' in data:
        update_data['role'] = data['role']
    if 'is_active' in data:
        update_data['is_active'] = data['is_active']
    
    db.update_user(user_id, **update_data)
    
    return jsonify({'success': True, 'message': '用户更新成功'})


@app.route('/api/users/<int:user_id>', methods=['DELETE'])
@admin_required
def api_delete_user(user_id):
    """删除用户"""
    if user_id == session.get('user_id'):
        return jsonify({'success': False, 'message': '不能删除自己'})
    
    db.delete_user(user_id)
    
    return jsonify({'success': True, 'message': '用户删除成功'})


@app.route('/api/settings', methods=['GET'])
@login_required
def api_get_settings():
    """获取系统设置"""
    settings = db.get_settings()
    return jsonify({'success': True, 'settings': settings.to_dict()})


@app.route('/api/settings', methods=['PUT'])
@admin_required
def api_update_settings():
    """更新系统设置"""
    data = request.json
    
    settings = SystemSettings(
        site_name=data.get('site_name', 'AI研学旅游课程与线路设计系统'),
        site_description=data.get('site_description', '基于 LB/T 094—2024 规范'),
        admin_email=data.get('admin_email', ''),
        max_users=data.get('max_users', 100),
        allow_registration=data.get('allow_registration', True),
        maintenance_mode=data.get('maintenance_mode', False)
    )
    
    db.save_settings(settings)
    
    return jsonify({'success': True, 'message': '设置更新成功'})


@app.route('/api/generate_course', methods=['POST'])
@login_required
def generate_course():
    """生成课程设计"""
    data = request.json
    
    theme = data.get('theme')
    age_group = get_age_group(data.get('age_group'))
    duration = data.get('duration')
    location = data.get('location')
    
    prompt = assistant.design_course(theme, age_group, duration, location)
    
    return jsonify({
        'success': True,
        'prompt': prompt
    })


@app.route('/api/generate_line', methods=['POST'])
@login_required
def generate_line():
    """生成线路设计"""
    data = request.json
    
    course_theme = data.get('course_theme')
    destination = data.get('destination')
    days = data.get('days')
    origin = data.get('origin')
    
    prompt = assistant.design_line(course_theme, destination, days, origin)
    
    return jsonify({
        'success': True,
        'prompt': prompt
    })


@app.route('/api/generate_guide_manual', methods=['POST'])
@login_required
def generate_guide_manual():
    """生成指导手册"""
    data = request.json
    
    course_design_data = data.get('course_design')
    
    from models import CourseDesign
    course_design = CourseDesign(
        name=course_design_data.get('name'),
        theme=course_design_data.get('theme'),
        age_group=get_age_group(course_design_data.get('age_group')),
        duration=course_design_data.get('duration'),
        location=course_design_data.get('location'),
        season=course_design_data.get('season'),
        targets=[],
        resources=None,
        implementation_steps=[],
        safety_tips=[],
        guide_requirements=course_design_data.get('guide_requirements'),
        participant_ratio=course_design_data.get('participant_ratio')
    )
    
    prompt = assistant.create_guide_manual(course_design)
    
    return jsonify({
        'success': True,
        'prompt': prompt
    })


@app.route('/api/generate_study_manual', methods=['POST'])
@login_required
def generate_study_manual():
    """生成研学手册"""
    data = request.json
    
    line_name = data.get('line_name')
    destination = data.get('destination')
    days = data.get('days')
    
    prompt = assistant.create_study_manual(line_name, destination, days)
    
    return jsonify({
        'success': True,
        'prompt': prompt
    })


@app.route('/api/generate_product_manual', methods=['POST'])
@login_required
def generate_product_manual():
    """生成产品说明书"""
    data = request.json
    
    line_design_data = data.get('line_design')
    unit_name = data.get('unit_name')
    
    from models import LineDesign, LineElement, ScheduleItem
    line_design = LineDesign(
        name=line_design_data.get('name'),
        destination=line_design_data.get('destination'),
        origin=line_design_data.get('origin'),
        end_location=line_design_data.get('end_location'),
        elements=None,
        schedule=[],
        price=line_design_data.get('price'),
        booking_info=line_design_data.get('booking_info'),
        cancellation_policy=line_design_data.get('cancellation_policy'),
        restrictions=line_design_data.get('restrictions', []),
        safety_measures=line_design_data.get('safety_measures', [])
    )
    
    prompt = assistant.create_product_manual(line_design, unit_name)
    
    return jsonify({
        'success': True,
        'prompt': prompt
    })


@app.route('/api/generate_work_manual', methods=['POST'])
@login_required
def generate_work_manual():
    """生成工作手册"""
    data = request.json
    
    line_design_data = data.get('line_design')
    staff_name = data.get('staff_name')
    
    from models import LineDesign
    line_design = LineDesign(
        name=line_design_data.get('name'),
        destination=line_design_data.get('destination'),
        origin=line_design_data.get('origin'),
        end_location=line_design_data.get('end_location'),
        elements=None,
        schedule=[],
        price=line_design_data.get('price'),
        booking_info=line_design_data.get('booking_info'),
        cancellation_policy=line_design_data.get('cancellation_policy'),
        restrictions=line_design_data.get('restrictions', []),
        safety_measures=line_design_data.get('safety_measures', [])
    )
    
    prompt = assistant.create_work_manual(line_design, staff_name)
    
    return jsonify({
        'success': True,
        'prompt': prompt
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
