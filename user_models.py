"""
用户管理模块
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


class UserRole(str):
    """用户角色"""
    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


@dataclass
class User:
    """用户模型"""
    id: int
    username: str
    email: str
    password_hash: str
    role: str
    created_at: datetime
    last_login: Optional[datetime] = None
    is_active: bool = True
    
    def is_authenticated(self):
        return True
    
    def is_anonymous(self):
        return False
    
    def get_id(self):
        return str(self.id)
    
    def is_admin(self):
        return self.role == UserRole.ADMIN


@dataclass
class SystemSettings:
    """系统设置"""
    site_name: str = "AI研学旅游课程与线路设计系统"
    site_description: str = "基于 LB/T 094—2024 规范"
    admin_email: str = ""
    max_users: int = 100
    allow_registration: bool = True
    maintenance_mode: bool = False
    
    def to_dict(self):
        return {
            'site_name': self.site_name,
            'site_description': self.site_description,
            'admin_email': self.admin_email,
            'max_users': self.max_users,
            'allow_registration': self.allow_registration,
            'maintenance_mode': self.maintenance_mode
        }
