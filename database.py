"""
数据库管理模块
使用JSON文件存储数据
"""

import json
import os
from datetime import datetime
from typing import List, Optional
from user_models import User, SystemSettings
import hashlib


class Database:
    """数据库管理类"""
    
    def __init__(self, data_dir='data'):
        self.data_dir = data_dir
        self.users_file = os.path.join(data_dir, 'users.json')
        self.settings_file = os.path.join(data_dir, 'settings.json')
        
        os.makedirs(data_dir, exist_ok=True)
        self._init_files()
    
    def _init_files(self):
        """初始化数据文件"""
        if not os.path.exists(self.users_file):
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump({'users': [], 'next_id': 1}, f, ensure_ascii=False, indent=2)
        
        if not os.path.exists(self.settings_file):
            settings = SystemSettings()
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(settings.to_dict(), f, ensure_ascii=False, indent=2)
    
    def _load_users(self):
        """加载用户数据"""
        with open(self.users_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _save_users(self, data):
        """保存用户数据"""
        with open(self.users_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def _hash_password(self, password: str) -> str:
        """密码哈希"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def create_user(self, username: str, email: str, password: str, role: str = 'user') -> Optional[User]:
        """创建用户"""
        data = self._load_users()
        
        if any(u['username'] == username for u in data['users']):
            return None
        
        if any(u['email'] == email for u in data['users']):
            return None
        
        user_id = data['next_id']
        data['next_id'] += 1
        
        user_data = {
            'id': user_id,
            'username': username,
            'email': email,
            'password_hash': self._hash_password(password),
            'role': role,
            'created_at': datetime.now().isoformat(),
            'last_login': None,
            'is_active': True
        }
        
        data['users'].append(user_data)
        self._save_users(data)
        
        return User(
            id=user_id,
            username=username,
            email=email,
            password_hash=user_data['password_hash'],
            role=role,
            created_at=datetime.fromisoformat(user_data['created_at'])
        )
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        """根据用户名获取用户"""
        data = self._load_users()
        for user_data in data['users']:
            if user_data['username'] == username:
                return User(
                    id=user_data['id'],
                    username=user_data['username'],
                    email=user_data['email'],
                    password_hash=user_data['password_hash'],
                    role=user_data['role'],
                    created_at=datetime.fromisoformat(user_data['created_at']),
                    last_login=datetime.fromisoformat(user_data['last_login']) if user_data.get('last_login') else None,
                    is_active=user_data.get('is_active', True)
                )
        return None
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """根据邮箱获取用户"""
        data = self._load_users()
        for user_data in data['users']:
            if user_data['email'] == email:
                return User(
                    id=user_data['id'],
                    username=user_data['username'],
                    email=user_data['email'],
                    password_hash=user_data['password_hash'],
                    role=user_data['role'],
                    created_at=datetime.fromisoformat(user_data['created_at']),
                    last_login=datetime.fromisoformat(user_data['last_login']) if user_data.get('last_login') else None,
                    is_active=user_data.get('is_active', True)
                )
        return None
    
    def verify_password(self, user: User, password: str) -> bool:
        """验证密码"""
        return user.password_hash == self._hash_password(password)
    
    def update_last_login(self, user_id: int):
        """更新最后登录时间"""
        data = self._load_users()
        for user_data in data['users']:
            if user_data['id'] == user_id:
                user_data['last_login'] = datetime.now().isoformat()
                break
        self._save_users(data)
    
    def get_all_users(self) -> List[User]:
        """获取所有用户"""
        data = self._load_users()
        users = []
        for user_data in data['users']:
            users.append(User(
                id=user_data['id'],
                username=user_data['username'],
                email=user_data['email'],
                password_hash=user_data['password_hash'],
                role=user_data['role'],
                created_at=datetime.fromisoformat(user_data['created_at']),
                last_login=datetime.fromisoformat(user_data['last_login']) if user_data.get('last_login') else None,
                is_active=user_data.get('is_active', True)
            ))
        return users
    
    def update_user(self, user_id: int, **kwargs):
        """更新用户信息"""
        data = self._load_users()
        for user_data in data['users']:
            if user_data['id'] == user_id:
                for key, value in kwargs.items():
                    if key in user_data:
                        user_data[key] = value
                break
        self._save_users(data)
    
    def delete_user(self, user_id: int):
        """删除用户"""
        data = self._load_users()
        data['users'] = [u for u in data['users'] if u['id'] != user_id]
        self._save_users(data)
    
    def get_settings(self) -> SystemSettings:
        """获取系统设置"""
        with open(self.settings_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return SystemSettings(
                site_name=data.get('site_name', 'AI研学旅游课程与线路设计系统'),
                site_description=data.get('site_description', '基于 LB/T 094—2024 规范'),
                admin_email=data.get('admin_email', ''),
                max_users=data.get('max_users', 100),
                allow_registration=data.get('allow_registration', True),
                maintenance_mode=data.get('maintenance_mode', False)
            )
    
    def save_settings(self, settings: SystemSettings):
        """保存系统设置"""
        with open(self.settings_file, 'w', encoding='utf-8') as f:
            json.dump(settings.to_dict(), f, ensure_ascii=False, indent=2)


db = Database()
